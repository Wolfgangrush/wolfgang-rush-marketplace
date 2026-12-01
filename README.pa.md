# Wolfgang Rush — ਪੰਜਾਬੀ

> ⚠️ **ਇਹ ਅਨੁਵਾਦ ਕਮਿਊਨਿਟੀ-ਯੋਗਦਾਨ ਲਈ ਖੁੱਲ੍ਹਾ ਹੈ।** ਸੁਧਾਰਾਂ ਲਈ, [issue](https://github.com/Wolfgangrush/wolfgang-rush-marketplace/issues) ਖੋਲ੍ਹੋ ਜਾਂ pull request ਭੇਜੋ।

Claude Code ਲਈ open-source plugin ਪਰਿਵਾਰ — ਭਾਰਤੀ ਅਦਾਲਤਾਂ ਲਈ litigation drafting ਵਾਸਤੇ। ਚੌਦਾਂ ਅਦਾਲਤ-ਵਿਸ਼ੇਸ਼ drafting plugin, ਹਰ ਇੱਕ ਛੇ-agent pipeline (Reader → Formatter → Drafter → Verifier → Refiner → Overseer) ਨਾਲ।

MIT ਲਾਇਸੰਸ ਅਧੀਨ। ਕੋਈ telemetry ਨਹੀਂ। ਕੋਈ user account ਨਹੀਂ। ਪੂਰੀ ਤਰ੍ਹਾਂ ਤੁਹਾਡੇ ਸਥਾਨਕ Claude Code installation ਵਿੱਚ ਚੱਲਦਾ ਹੈ।

---

## ਇੰਸਟਾਲੇਸ਼ਨ (Installation)

> ⚠️ **Claude Desktop app ਦਾ "Upload local plugin" (drag-drop .zip) ਫੀਚਰ ਇਹਨਾਂ plugins ਨਾਲ ਕੰਮ ਨਹੀਂ ਕਰਦਾ** — schema mismatch ਕਾਰਨ। Desktop ਉਪਯੋਗਕਰਤਾ: ਹੇਠਾਂ ਦਿੱਤਾ Claude Code (CLI) ਰਾਹ ਵਰਤੋ, ਜਾਂ Anthropic propagation ਦੀ ਉਡੀਕ ਕਰੋ।

### Claude Code (CLI) — ਇੱਕਮਾਤਰ ਕੰਮ ਕਰਨ ਵਾਲਾ direct-install ਰਾਹ

ਜੇ ਤੁਹਾਡੇ ਕੋਲ Claude Code installed ਹੈ, ਤਾਂ ਇੱਕੋ marketplace ਤੋਂ ਪੂਰਾ ਪਰਿਵਾਰ install ਕਰੋ:

```bash
/plugin marketplace add Wolfgangrush/wolfgang-rush-marketplace
/plugin install indian-hc-drafting@wolfgang-rush
```

`indian-hc-drafting` ਦੀ ਥਾਂ ਸਾਰਣੀ ਤੋਂ ਕੋਈ ਵੀ plugin ਦਾ ਨਾਮ ਪਾਓ।

---

## 14 plugin

ਹਰ plugin ਲਈ source repository link ਨਾਲ ਮੁੱਖ README ਦੀ **The 14 plugins** ਸਾਰਣੀ ਦੇਖੋ।

---

## ਗੋਪਨੀਯਤਾ

Wolfgang Rush plugin ਪਰਿਵਾਰ ਪ੍ਰਕਾਸ਼ਕ ਲਈ ਤੁਹਾਡਾ ਕੋਈ ਵੀ data **ਇਕੱਠਾ ਜਾਂ ਸਟੋਰ ਨਹੀਂ ਕਰਦਾ**, ਪਰ ਤੁਹਾਡੇ ਵੱਲੋਂ ਲੋਡ ਕੀਤੇ case documents ਅਤੇ prompts ਤੁਹਾਡੇ ਵੱਲੋਂ ਵਰਤੇ ਜਾਂਦੇ AI model (Anthropic ਦੇ Claude API — Claude ਜਾਂ Gemini) ਨੂੰ ਭੇਜੇ ਜਾਂਦੇ ਹਨ, ਅਤੇ model ਅਸਲ ਨਾਮ, ਨੰਬਰ ਅਤੇ ਅੰਕੜੇ ਦੇਖਦਾ ਹੈ। `case-facts.md` ਵਿੱਚ `[Placeholder]` ਲੇਬਲ ਸਿਰਫ਼ drafting ਸਹਾਇਤਾ ਹਨ, **ਕੋਈ ਗੋਪਨੀਯਤਾ ਨਿਯੰਤਰਣ ਨਹੀਂ**। ਜੇ ਗੋਪਨੀਯਤਾ ਦੀ ਲੋੜ ਹੋਵੇ, ਤਾਂ ਦਸਤਾਵੇਜ਼ ਲੋਡ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ ਮੁਵੱਕਿਲ ਦੀ ਪਛਾਣ ਵਾਲੇ ਵੇਰਵੇ ਹਟਾਓ ਜਾਂ ਲੁਕਾਓ (ਇਸ ਲਈ ਵੱਖਰੀ [pseudonymisation-gateway](https://github.com/Wolfgangrush/pseudonymisation-gateway) repository ਨੂੰ ਵਿਕਲਪਿਕ ਮੈਨੂਅਲ ਕਦਮ ਵਜੋਂ ਹੱਥੀਂ ਵਰਤਿਆ ਜਾ ਸਕਦਾ ਹੈ)। ਪੂਰੀ ਜਾਣਕਾਰੀ: [PRIVACY.pa.md](PRIVACY.pa.md) (ਕਾਨੂੰਨੀ ਤੌਰ ਤੇ ਅਧਿਕਾਰਤ: [PRIVACY.md](PRIVACY.md))।

## ਲੇਖਕ

[Wolfgang Rush](https://github.com/Wolfgangrush) — ਖੁੱਲ੍ਹੇ ਵਿੱਚ lawtech ਬਣਾ ਰਿਹਾ ਭਾਰਤੀ ਵਕੀਲ।

ਸੰਪਰਕ: advrushikeshravindramahajan@gmail.com
