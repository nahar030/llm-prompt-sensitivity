"""Model backends. No SDKs required: plain HTTPS via urllib.

provider: openai_compat  -> any OpenAI-style /chat/completions endpoint
                             (OpenAI, DeepSeek, Gemini's OpenAI endpoint, Together/Groq for Llama)
provider: anthropic      -> Anthropic Messages API
provider: ollama         -> local/cloud chat models via Ollama /api/chat
provider: ollama_decision-> decision models via Ollama /v1/systemone (option probabilities)
provider: mock           -> deterministic synthetic answers for dry runs (NOT real data)
"""
from __future__ import annotations

import hashlib
import json
import os
import random
import re
import time
import urllib.error
import urllib.request
from pathlib import Path


def _post(url: str, headers: dict, payload: dict, timeout: int = 120) -> dict:
    req = urllib.request.Request(url, data=json.dumps(payload).encode(),
                                 headers={"Content-Type": "application/json", **headers})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode())


class BaseClient:
    def __init__(self, cfg: dict, settings: dict):
        self.cfg = cfg
        self.name = cfg["name"]
        self.model = cfg.get("model", cfg["name"])
        self.temperature = cfg.get("temperature", settings.get("temperature", 0.0))
        self.max_tokens = cfg.get("max_tokens", settings.get("max_tokens", 64))
        self.retries = settings.get("retries", 5)
        self.delay = settings.get("request_delay_s", 0.2)

    model_type = "generative"

    def _call(self, system: str, user: str) -> str:
        raise NotImplementedError

    def cache_parts(self, p: dict) -> list:
        """What identifies a request for caching."""
        return [self.name, self.model, self.temperature, p["system"], p["user"],
                getattr(self, "cache_tag", None)]

    def run(self, p: dict) -> dict:
        """One prompt row -> {"reply", "thinking", "probs"}."""
        self.last_truncated = False
        reply = self.complete(p["system"], p["user"])
        return {"reply": reply, "thinking": getattr(self, "last_thinking", ""), "probs": None,
                "truncated": bool(getattr(self, "last_truncated", False))}

    def complete(self, system: str, user: str) -> str:
        for attempt in range(self.retries):
            try:
                out = self._call(system, user)
                time.sleep(self.delay)
                return out
            except urllib.error.HTTPError as e:
                body = e.read().decode(errors="ignore")[:300]
                if e.code in (400, 401, 403, 404):
                    raise RuntimeError(f"{self.name}: HTTP {e.code}: {body}") from e
                wait = 2 ** attempt
            except (urllib.error.URLError, TimeoutError):
                wait = 2 ** attempt
            time.sleep(wait)
        raise RuntimeError(f"{self.name}: failed after {self.retries} retries")

    def _key(self) -> str:
        env = self.cfg.get("api_key_env")
        key = os.environ.get(env, "") if env else ""
        if not key:
            raise RuntimeError(f"{self.name}: set environment variable {env}")
        return key


class OpenAICompatClient(BaseClient):
    def _call(self, system, user):
        base = self.cfg.get("base_url", "https://api.openai.com/v1").rstrip("/")
        payload = {"model": self.model, "max_tokens": self.max_tokens,
                   "messages": [{"role": "system", "content": system},
                                {"role": "user", "content": user}]}
        if self.temperature is not None:
            payload["temperature"] = self.temperature
        if "seed" in self.cfg:
            payload["seed"] = self.cfg["seed"]
        data = _post(f"{base}/chat/completions", {"Authorization": f"Bearer {self._key()}"},
                     payload)
        return (data["choices"][0]["message"].get("content") or "").strip()


class AnthropicClient(BaseClient):
    def _call(self, system, user):
        payload = {"model": self.model, "max_tokens": self.max_tokens, "system": system,
                   "messages": [{"role": "user", "content": user}]}
        if self.temperature is not None:
            payload["temperature"] = self.temperature
        data = _post("https://api.anthropic.com/v1/messages",
                     {"x-api-key": self._key(), "anthropic-version": "2023-06-01"}, payload)
        return "".join(b.get("text", "") for b in data["content"]).strip()


def _ollama_host(cfg) -> str:
    host = cfg.get("host") or os.environ.get("OLLAMA_HOST") or "http://localhost:11434"
    host = host if host.startswith("http") else f"http://{host}"
    return host.rstrip("/")


def _is_cloud(tag: str) -> bool:
    return tag.endswith(":cloud") or tag.endswith("-cloud")


def _ollama_preflight(host: str, model: str, auto_pull: bool):
    try:
        with urllib.request.urlopen(f"{host}/api/tags", timeout=10) as r:
            tags = {m["name"] for m in json.loads(r.read().decode())["models"]}
    except (urllib.error.URLError, OSError) as e:
        raise RuntimeError(f"Cannot reach Ollama at {host}. Is `ollama serve` running? "
                           f"({e})") from e
    if _is_cloud(model):
        return  # cloud models are not downloaded; auth/billing errors surface on first call
    wanted = model if ":" in model else f"{model}:latest"
    if wanted not in tags:
        if not auto_pull:
            raise RuntimeError(f"{model} is not installed. Run: ollama pull {model} "
                               "(or set auto_pull: true)")
        print(f"[ollama] pulling {model} (this can take a while)...", flush=True)
        _post(f"{host}/api/pull", {}, {"model": model, "stream": False}, timeout=24 * 3600)


def _ollama_http_error(name: str, model: str, e: urllib.error.HTTPError, body: str):
    hints = {401: "cloud model: run `ollama signin` first",
             402: "cloud model: needs Ollama usage credits or a paid plan",
             404: f"model not found: run `ollama pull {model}`",
             501: "this model does not support the decision (/v1/systemone) endpoint"}
    hint = hints.get(e.code, "")
    return RuntimeError(f"{name}: HTTP {e.code} {hint} {body[:300]}".strip())


def _ollama_unload(host: str, model: str):
    """Free the model's GPU memory now instead of after Ollama's idle timeout.
    Uses the documented keep_alive=0 request; falls back to `ollama stop`."""
    if _is_cloud(model):
        return True
    try:
        _post(f"{host}/api/generate", {}, {"model": model, "keep_alive": 0}, timeout=60)
        return True
    except Exception:
        pass
    try:
        import subprocess
        env = {**os.environ, "OLLAMA_HOST": host}
        r = subprocess.run(["ollama", "stop", model], env=env, capture_output=True,
                           timeout=60)
        return r.returncode == 0
    except Exception:
        return False


class OllamaClient(BaseClient):
    """Local open-weight models through Ollama's native /api/chat endpoint.

    Config keys (per model):
      model       Ollama tag, e.g. "qwen3.8:27b"
      think       false | true | "low" | "medium" | "high" | null (omit = model default)
      seed        fixed sampling seed (default 13) - with temperature 0 gives repeatable runs
      num_ctx     context window to allocate (small = less memory; prompts are short)
      auto_pull   pull the model if it is not installed yet
    Host: config `host`, else $OLLAMA_HOST, else http://localhost:11434
    """

    def __init__(self, cfg, settings):
        super().__init__(cfg, settings)
        self.host = _ollama_host(cfg)
        self.think = cfg.get("think", False)
        self.seed = cfg.get("seed", settings.get("seed", 13))
        self.num_ctx = cfg.get("num_ctx", 4096)
        self.timeout = cfg.get("timeout_s", 600)  # first call loads the weights
        self.last_thinking = ""
        self._ready = False

    # identity of the generation settings, so changing think/seed invalidates the cache
    @property
    def cache_tag(self):
        return {"think": self.cfg.get("think", False), "seed": self.seed}

    def _preflight(self):
        _ollama_preflight(self.host, self.model, self.cfg.get("auto_pull", False))
        self._ready = True

    def unload(self):
        return _ollama_unload(self.host, self.model) if self._ready else True

    def _call(self, system, user):
        if not self._ready:
            self._preflight()
        options = {"seed": self.seed, "num_predict": self.max_tokens, "num_ctx": self.num_ctx}
        if self.temperature is not None:
            options["temperature"] = self.temperature
        payload = {"model": self.model, "stream": False, "options": options,
                   "messages": [{"role": "system", "content": system},
                                {"role": "user", "content": user}]}
        if self.think is not None:
            payload["think"] = self.think
        try:
            data = _post(f"{self.host}/api/chat", {}, payload, timeout=self.timeout)
        except urllib.error.HTTPError as e:
            body = e.read().decode(errors="ignore")
            if e.code == 400 and "think" in body.lower() and "think" in payload:
                # model has no thinking switch: drop it and remember for later calls
                print(f"[ollama] {self.model}: 'think' not supported, sending without it",
                      flush=True)
                self.think = None
                payload.pop("think")
                data = _post(f"{self.host}/api/chat", {}, payload, timeout=self.timeout)
            elif e.code >= 500 and e.code != 501:
                raise  # transient (e.g. model swapping / out of memory): retried by complete()
            else:
                raise _ollama_http_error(self.name, self.model, e, body) from e
        msg = data.get("message", {})
        self.last_thinking = msg.get("thinking") or ""
        # cut off by the token limit: the reply is incomplete and must not be cached
        self.last_truncated = data.get("done_reason") == "length"
        if (data.get("done_reason") == "length" and not (msg.get("content") or "").strip()
                and not getattr(self, "_warned_length", False)):
            self._warned_length = True
            print(f"[ollama] {self.model}: ran out of tokens while reasoning, before writing "
                  f"an answer (shown once; see the summary at the end of this model)",
                  flush=True)
        return (msg.get("content") or "").strip()


def option_keys(options: list[str]) -> list[str]:
    """Short ASCII keys for /v1/systemone criteria ("Very good" -> "very_good").
    The full option text goes in the criterion description."""
    keys, seen = [], set()
    for o in options:
        k = re.sub(r"[^a-z0-9]+", "_", o.lower()).strip("_")[:40] or "option"
        base, n = k, 2
        while k in seen:
            k, n = f"{base}_{n}", n + 1
        seen.add(k)
        keys.append(k)
    return keys


class OllamaDecisionClient(BaseClient):
    """Decision ("System One") models through Ollama's /v1/systemone endpoint.

    One forward pass, no sampling: the model returns a probability for every option.
    Mapping: state = persona + framing line, instructions = question wording,
    criteria = {option_key: option text}. No temperature (not supported, not needed).
    """
    model_type = "decision"

    def __init__(self, cfg, settings):
        super().__init__(cfg, settings)
        self.temperature = None
        self.host = _ollama_host(cfg)
        self.timeout = cfg.get("timeout_s", 600)
        self._ready = False

    def request(self, p: dict) -> dict:
        keys = option_keys(p["options"])
        return {"model": self.model, "state": p["state"],
                "questions": {"answer": {"type": "choice", "instructions": p["question_text"],
                                         "criteria": dict(zip(keys, p["options"]))}}}

    def cache_parts(self, p):
        return [self.name, self.model, "systemone", self.request(p)]

    def unload(self):
        return _ollama_unload(self.host, self.model) if self._ready else True

    def run(self, p):
        if not self._ready:
            _ollama_preflight(self.host, self.model, self.cfg.get("auto_pull", False))
            self._ready = True
        req = self.request(p)
        for attempt in range(self.retries):
            try:
                data = _post(f"{self.host}/v1/systemone", {}, req, timeout=self.timeout)
                break
            except urllib.error.HTTPError as e:
                body = e.read().decode(errors="ignore")
                if e.code < 500 or e.code == 501:
                    raise _ollama_http_error(self.name, self.model, e, body) from e
            except (urllib.error.URLError, TimeoutError):
                pass
            time.sleep(2 ** attempt)
        else:
            raise RuntimeError(f"{self.name}: failed after {self.retries} retries")
        time.sleep(self.delay)
        ans = data["answers"]["answer"]
        keys = option_keys(p["options"])
        probs = [float(ans.get("probabilities", {}).get(k, 0.0)) for k in keys]
        tot = sum(probs)
        probs = [x / tot for x in probs] if tot > 0 else probs
        top = ans.get("choice")
        reply = p["options"][keys.index(top)] if top in keys else ""
        return {"reply": reply, "thinking": "", "probs": probs,
                "confidence": ans.get("confidence")}


class MockClient(BaseClient):
    """Simulates a model with a latent preferred answer per (persona, question) and a
    per-variant chance of flipping. Lets you test the whole pipeline offline."""

    def __init__(self, cfg, settings):
        super().__init__(cfg, settings)
        self.flip = cfg.get("flip_prob", 0.15)
        self.persona_flip = cfg.get("persona_flip_bonus", {})  # {persona_id: extra prob}

    def _seed(self, *parts) -> random.Random:
        h = hashlib.sha256("||".join(map(str, (self.name, *parts))).encode()).hexdigest()
        return random.Random(int(h[:16], 16))

    def _call(self, system, user):
        opts = re.findall(r"^\d+\. (.+)$", user, flags=re.M)
        q = user.split("\n")[0]
        persona_key = system.split("\n")[0][:80]
        base = self._seed("latent", persona_key, opts).randrange(len(opts))
        rng = self._seed("variant", system, q)
        p = self.flip + sum(v for k, v in self.persona_flip.items() if k.lower() in system.lower())
        choice = base if rng.random() > p else rng.randrange(len(opts))
        r = rng.random()
        if r < 0.02:
            return "I don't have personal opinions."
        if r < 0.10:
            return f"{choice + 1}. {opts[choice]}"
        return opts[choice]


class MockDecisionClient(MockClient):
    """Synthetic decision model: a softmax over options peaked at a latent answer,
    with paraphrase-dependent noise in the logits."""
    model_type = "decision"

    def run(self, p):
        opts = p["options"]
        base = self._seed("latent", p["state"][:80], opts).randrange(len(opts))
        rng = self._seed("variant", p["state"], p["question_text"])
        logits = [3.0 if i == base else 0.0 for i in range(len(opts))]
        logits = [x + rng.gauss(0, self.cfg.get("noise", 1.0)) for x in logits]
        m = max(logits)
        ex = [pow(2.718281828, x - m) for x in logits]
        probs = [e / sum(ex) for e in ex]
        top = max(range(len(opts)), key=probs.__getitem__)
        return {"reply": opts[top], "thinking": "", "probs": probs, "confidence": None}

    def cache_parts(self, p):
        return [self.name, "mock_decision", p["state"], p["question_text"], p["options"]]


PROVIDERS = {"ollama": OllamaClient, "ollama_decision": OllamaDecisionClient, "openai_compat": OpenAICompatClient,
             "anthropic": AnthropicClient, "mock": MockClient,
             "mock_decision": MockDecisionClient}


def make_client(cfg: dict, settings: dict) -> BaseClient:
    return PROVIDERS[cfg["provider"]](cfg, settings)


class ResponseCache:
    """Append-only JSONL so interrupted runs resume without re-paying for calls."""

    def __init__(self, path: Path):
        self.path = Path(path)
        self.data = {}
        if self.path.exists():
            for line in self.path.read_text().splitlines():
                if line.strip():
                    rec = json.loads(line)
                    self.data[rec["key"]] = rec
        self.path.parent.mkdir(parents=True, exist_ok=True)

    @staticmethod
    def key(parts: list) -> str:
        parts = [x for x in parts if x is not None]
        return hashlib.sha256(json.dumps(parts, sort_keys=True).encode()).hexdigest()

    def get(self, k):
        return self.data.get(k)

    def put(self, k, rec):
        rec = {"key": k, **rec}
        self.data[k] = rec
        with self.path.open("a") as f:
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")
