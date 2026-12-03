# ਗੋਪਨੀਯਤਾ ਨੀਤੀ — Wolfgang Rush plugin ਪਰਿਵਾਰ

> ℹ️ **ਇਹ ਸੰਖੇਪ ਅਨੁਵਾਦ ਹੈ।** ਕਾਨੂੰਨੀ ਤੌਰ ਤੇ ਅਧਿਕਾਰਤ ਸੰਸਕਰਨ ਅੰਗਰੇਜ਼ੀ ਵਿੱਚ [PRIVACY.md](PRIVACY.md) ਤੇ ਹੈ।

**Plugin ਪਰਿਵਾਰ:** Wolfgang Rush — Claude Code ਲਈ open-source ਭਾਰਤੀ ਕਾਨੂੰਨੀ drafting plugins
**ਪ੍ਰਕਾਸ਼ਕ:** ਰੁਸ਼ੀਕੇਸ਼ ਆਰ. ਮਹਾਜਨ, Wolfgang Rush ਨਾਮ ਨਾਲ ਪ੍ਰਕਾਸ਼ਿਤ
**ਸੰਪਰਕ:** advrushikeshravindramahajan@gmail.com
**ਪ੍ਰਭਾਵੀ ਮਿਤੀ:** 17 ਮਈ 2026

---

## 1. Data ਇਕੱਠਾ ਕਰਨਾ

Wolfgang Rush plugin ਪਰਿਵਾਰ **ਤੁਹਾਡਾ ਕੋਈ data ਇਕੱਠਾ ਨਹੀਂ ਕਰਦਾ, ਸਟੋਰ ਨਹੀਂ ਕਰਦਾ, ਜਾਂ ਪ੍ਰਸਾਰਿਤ ਨਹੀਂ ਕਰਦਾ** — ਨਾ ਪ੍ਰਕਾਸ਼ਕ ਨੂੰ, ਨਾ ਪ੍ਰਕਾਸ਼ਕ ਵੱਲੋਂ ਚਲਾਈ ਜਾਂਦੀ ਕਿਸੇ ਤੀਜੀ ਧਿਰ ਨੂੰ।

## 2. Plugins ਕਿਵੇਂ ਕੰਮ ਕਰਦੇ ਹਨ

ਹਰ plugin **ਪੂਰੀ ਤਰ੍ਹਾਂ ਸਥਾਨਕ** ਤੁਹਾਡੇ Claude Code installation ਵਿੱਚ ਚੱਲਦਾ ਹੈ। Plugin ਦੇ agents, skills, ਅਤੇ templates ਤੁਹਾਡੇ ਸਥਾਨਕ filesystem ਤੋਂ ਪੜ੍ਹੇ ਜਾਂਦੇ ਹਨ। ਤੁਹਾਡੇ ਵੱਲੋਂ ਦਿੱਤੇ case-folder contents (facts, prior pleadings, statutory anchors, prayer briefs, exhibits) ਸਥਾਨਕ ਤੌਰ ਤੇ Claude Code ਦੁਆਰਾ process ਹੁੰਦੇ ਹਨ, ਅਤੇ ਆਮ Claude Code operation ਦੇ ਰਾਹ ਤੇ ਸਿਰਫ਼ ਤੁਹਾਡੇ ਅਤੇ Anthropic ਦੇ Claude API ਵਿਚਕਾਰ ਪ੍ਰਸਾਰਿਤ ਹੁੰਦੇ ਹਨ।

ਪ੍ਰਕਾਸ਼ਕ ਇਨ੍ਹਾਂ plugins ਨਾਲ ਸੰਬੰਧਿਤ **ਕੋਈ ਵੀ** server, telemetry endpoint, analytics service, error-reporting service, license-verification service, ਜਾਂ data-collection infrastructure ਨਹੀਂ ਚਲਾਉਂਦੇ।

## 3. Anthropic ਨੂੰ ਭੇਜਿਆ Data

Plugin ਦੀ ਵਰਤੋਂ ਨਾਲ user prompts ਅਤੇ case-folder contents ਤੁਹਾਡੇ ਆਪਣੇ Claude Code installation ਰਾਹੀਂ Anthropic ਦੇ Claude API ਨੂੰ ਭੇਜੇ ਜਾਂਦੇ ਹਨ। ਉਹ data flow https://www.anthropic.com/legal/privacy ਤੇ ਉਪਲਬਧ **Anthropic ਦੀ Privacy Policy** ਅਤੇ ਉਪਯੋਗਕਰਤਾ ਦੀ Claude Code subscription ਤੇ ਲਾਗੂ ਹੋਣ ਵਾਲੀਆਂ Anthropic ਦੀਆਂ ਵਪਾਰਕ ਸ਼ਰਤਾਂ ਅਧੀਨ ਪ੍ਰਬੰਧਿਤ ਹੈ।

ਪ੍ਰਕਾਸ਼ਕ ਉਸ data flow ਵਿੱਚ ਇੱਕ ਧਿਰ ਨਹੀਂ ਹਨ, user prompts ਜਾਂ case-folder contents ਤੱਕ ਕੋਈ ਪਹੁੰਚ ਨਹੀਂ ਹੈ, ਅਤੇ ਕਿਸੇ ਵੀ generated output ਦੀ ਕਾਪੀ ਪ੍ਰਾਪਤ ਨਹੀਂ ਕਰਦੇ।

## 4. ਕੋਈ user account ਨਹੀਂ

Plugins ਲਈ ਕੋਈ user account, login, ਜਾਂ ਪਛਾਣ ਕਦਮ ਦੀ ਲੋੜ ਨਹੀਂ। ਕੋਈ registration, email signup, ਜਾਂ licence-key activation ਨਹੀਂ।

## 5. Source code ਪਾਰਦਰਸ਼ਤਾ

ਪੂਰਾ plugin source code MIT License ਅਧੀਨ https://github.com/Wolfgangrush ਤੇ ਪ੍ਰਕਾਸ਼ਿਤ ਹੈ। ਉਪਯੋਗਕਰਤਾ, system administrators, ਅਤੇ security reviewers ਕਿਸੇ ਵੀ ਸਮੇਂ plugin code ਦੀ ਹਰ ਲਾਈਨ ਜਾਂਚ ਸਕਦੇ ਹਨ। ਇਸ ਵਿੱਚ ਕੋਈ ਬੰਦ ਹਿੱਸਾ, ਕੋਈ obfuscated binary, ਅਤੇ ਕੋਈ remote-loaded code path ਨਹੀਂ ਹੈ।

## 6. ਬੱਚੇ

ਇਹ plugins ਯੋਗ ਵਕੀਲਾਂ, law-firm staff, in-house counsel, ਅਤੇ ਸਿਖਲਾਈ ਪ੍ਰਾਪਤ paralegal ਕਰਮਚਾਰੀਆਂ ਦੀ ਵਰਤੋਂ ਲਈ ਪੇਸ਼ੇਵਰ ਕਾਨੂੰਨੀ drafting ਟੂਲ ਹਨ। ਇਹ 13 ਸਾਲ ਤੋਂ ਘੱਟ ਉਮਰ ਦੇ ਬੱਚਿਆਂ ਲਈ ਨਿਰਦੇਸ਼ਿਤ, ਮਾਰਕੀਟ ਕੀਤੇ, ਜਾਂ ਵਰਤੋਂ ਲਈ ਨਹੀਂ ਹਨ।

## 7. ਪੇਸ਼ੇਵਰ ਗੋਪਨੀਯਤਾ

ਉਪਯੋਗਕਰਤਾਵਾਂ ਨੂੰ — ਖਾਸ ਕਰਕੇ ਵਕੀਲਾਂ ਅਤੇ law-firm staff ਨੂੰ — ਨੋਟ ਕਰਨਾ ਚਾਹੀਦਾ ਹੈ ਕਿ Claude Code ਨੂੰ ਦਿੱਤੇ ਗਏ case-folder contents ਵਿੱਚ Bharatiya Sakshya Adhiniyam 2023 ਦੀ ਧਾਰਾ 132 / Indian Evidence Act 1872 ਦੀ ਧਾਰਾ 126 ਅਧੀਨ advocate-client confidentiality ਜਾਂ ਹੋਰ ਪੇਸ਼ੇਵਰ-ਗੋਪਨੀਯਤਾ ਜ਼ਿੰਮੇਵਾਰੀਆਂ ਨੂੰ ਆਕਰਸ਼ਿਤ ਕਰਨ ਵਾਲੀ ਸਮੱਗਰੀ ਹੋ ਸਕਦੀ ਹੈ। Plugin ਨੂੰ ਕਿਹੜੀ ਸਮੱਗਰੀ ਦੇਣੀ ਹੈ ਦਾ ਫੈਸਲਾ ਤੁਹਾਡੀ ਪੇਸ਼ੇਵਰ ਜ਼ਿੰਮੇਵਾਰੀ ਹੈ ਅਤੇ ਲਾਗੂ ਬਾਰ-ਕਾਊਂਸਿਲ ਨਿਯਮਾਂ ਅਤੇ ਮੁਵੱਕਿਲ ਸਮਝੌਤੇ ਦੀਆਂ ਸ਼ਰਤਾਂ ਅਨੁਸਾਰ ਲਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ।

## 8. ਇਸ ਨੀਤੀ ਵਿੱਚ ਤਬਦੀਲੀਆਂ

ਇਸ ਗੋਪਨੀਯਤਾ ਨੀਤੀ ਵਿੱਚ ਕੋਈ ਵੀ ਤਬਦੀਲੀ https://github.com/Wolfgangrush/wolfgang-rush-marketplace ਦੇ ਜਨਤਕ Git ਇਤਿਹਾਸ ਵਿੱਚ commit ਕੀਤੀ ਜਾਵੇਗੀ ਅਤੇ marketplace README ਵਿੱਚ ਐਲਾਨੀ ਜਾਵੇਗੀ। ਹਰ ਮਹੱਤਵਪੂਰਨ ਤਬਦੀਲੀ ਤੇ ਇਸ ਦਸਤਾਵੇਜ਼ ਦੇ ਸਿਖਰ ਤੇ ਪ੍ਰਭਾਵੀ ਮਿਤੀ ਅੱਪਡੇਟ ਕੀਤੀ ਜਾਵੇਗੀ।

## 9. ਸੰਪਰਕ

ਗੋਪਨੀਯਤਾ ਸੰਬੰਧੀ ਸਵਾਲ, ਸੁਰੱਖਿਆ ਖੁਲਾਸੇ, ਅਤੇ plugin data ਵਿਹਾਰ ਬਾਰੇ ਸਵਾਲ:
advrushikeshravindramahajan@gmail.com

## 10. ਬੇਦਾਅਵਾ

ਇਹ ਗੋਪਨੀਯਤਾ ਨੀਤੀ ਸਿਰਫ਼ Wolfgang Rush plugin ਪਰਿਵਾਰ ਦੀਆਂ data-ਪ੍ਰਥਾਵਾਂ ਦੀ ਸਥਿਤੀ ਦਾ ਵਰਣਨ ਕਰਦੀ ਹੈ। ਇਹ Anthropic Privacy Policy, Anthropic Acceptable Use Policy, ਜਾਂ Claude Code ਜਾਂ ਉਪਯੋਗਕਰਤਾ ਦੀ Anthropic API ਵਰਤੋਂ ਤੇ ਲਾਗੂ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਹੋਰ ਸ਼ਰਤਾਂ ਨੂੰ ਬਦਲਦੀ, ਰੱਦ ਕਰਦੀ, ਜਾਂ ਵਧਾਉਂਦੀ ਨਹੀਂ ਹੈ।

---

ਪੂਰੇ ਕਾਨੂੰਨੀ ਪਾਠ ਲਈ: [PRIVACY.md](PRIVACY.md)
