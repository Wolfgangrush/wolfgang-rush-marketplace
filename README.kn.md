# Wolfgang Rush — ಕನ್ನಡ

> ⚠️ **ಈ ಅನುವಾದ ಸಮುದಾಯ-ಕೊಡುಗೆಗೆ ತೆರೆದಿದೆ.** ಸುಧಾರಣೆಗಳಿಗಾಗಿ, [issue](https://github.com/Wolfgangrush/wolfgang-rush-marketplace/issues) ತೆರೆಯಿರಿ ಅಥವಾ pull request ಕಳುಹಿಸಿ.

Claude Code ಗಾಗಿ open-source plugin ಕುಟುಂಬ — ಭಾರತೀಯ ನ್ಯಾಯಾಲಯಗಳಿಗೆ litigation drafting ಗಾಗಿ. ಹದಿನಾಲ್ಕು ನ್ಯಾಯಾಲಯ-ನಿರ್ದಿಷ್ಟ drafting plugin, ಪ್ರತಿಯೊಂದೂ ಆರು-agent pipeline (Reader → Formatter → Drafter → Verifier → Refiner → Overseer) ಜೊತೆಗೆ.

MIT ಪರವಾನಗಿ ಅಡಿಯಲ್ಲಿ. telemetry ಇಲ್ಲ. user account ಇಲ್ಲ. ಸಂಪೂರ್ಣವಾಗಿ ನಿಮ್ಮ ಸ್ಥಳೀಯ Claude Code installation ನಲ್ಲಿ ಚಲಿಸುತ್ತದೆ.

---

## ಇನ್‌ಸ್ಟಾಲೇಶನ್ (Installation)

> ⚠️ **Claude Desktop app ನ "Upload local plugin" (drag-drop .zip) ವೈಶಿಷ್ಟ್ಯ ಈ plugins ನೊಂದಿಗೆ ಕೆಲಸ ಮಾಡುವುದಿಲ್ಲ** — schema mismatch ಕಾರಣದಿಂದ. Desktop ಬಳಕೆದಾರರು: ಕೆಳಗಿನ Claude Code (CLI) ಮಾರ್ಗವನ್ನು ಬಳಸಿ, ಅಥವಾ Anthropic propagation ಗಾಗಿ ಕಾಯಿರಿ.

### Claude Code (CLI) — ಏಕೈಕ ಕಾರ್ಯನಿರ್ವಹಿಸುವ direct-install ಮಾರ್ಗ

ನಿಮ್ಮಲ್ಲಿ Claude Code installed ಇದ್ದರೆ, ಒಂದೇ marketplace ನಿಂದ ಸಂಪೂರ್ಣ ಕುಟುಂಬವನ್ನು install ಮಾಡಿ:

```bash
/plugin marketplace add Wolfgangrush/wolfgang-rush-marketplace
/plugin install indian-hc-drafting@wolfgang-rush
```

`indian-hc-drafting` ಸ್ಥಾನದಲ್ಲಿ ಕೋಷ್ಟಕದಿಂದ ಯಾವುದೇ plugin ಹೆಸರನ್ನು ಇರಿಸಿ.

---

## 14 plugins

ಪ್ರತಿ plugin ಗಾಗಿ source repository link ಗಳೊಂದಿಗೆ ಮುಖ್ಯ README ನ **The 14 plugins** ಕೋಷ್ಟಕವನ್ನು ನೋಡಿ.

---

## ಗೌಪ್ಯತೆ

Wolfgang Rush plugin ಕುಟುಂಬವು ಪ್ರಕಾಶಕರಿಗಾಗಿ ನಿಮ್ಮ ಯಾವುದೇ data ಅನ್ನು **ಸಂಗ್ರಹಿಸುವುದಿಲ್ಲ ಅಥವಾ ಸಂಗ್ರಹಿಸಿಡುವುದಿಲ್ಲ**, ಆದರೆ ನೀವು ಲೋಡ್ ಮಾಡುವ case documents ಮತ್ತು prompts ನೀವು ಬಳಸುವ AI model ಗೆ (Anthropic ನ Claude API — Claude ಅಥವಾ Gemini) ಕಳುಹಿಸಲ್ಪಡುತ್ತವೆ, ಮತ್ತು model ನಿಜವಾದ ಹೆಸರುಗಳು, ಸಂಖ್ಯೆಗಳು ಮತ್ತು ಅಂಕಿಅಂಶಗಳನ್ನು ನೋಡುತ್ತದೆ. `case-facts.md` ನಲ್ಲಿರುವ `[Placeholder]` ಲೇಬಲ್‌ಗಳು ಕರಡು-ರಚನೆಯ ಸಹಾಯ ಮಾತ್ರ, **ಗೌಪ್ಯತೆ ನಿಯಂತ್ರಣವಲ್ಲ**. ಗೌಪ್ಯತೆ ಅಗತ್ಯವಿದ್ದರೆ, ದಾಖಲೆಗಳನ್ನು ಲೋಡ್ ಮಾಡುವ ಮೊದಲು ಕಕ್ಷಿದಾರರ ಗುರುತಿನ ವಿವರಗಳನ್ನು ತೆಗೆದುಹಾಕಿ ಅಥವಾ ಮರೆಮಾಡಿ (ಇದಕ್ಕಾಗಿ ಪ್ರತ್ಯೇಕ [pseudonymisation-gateway](https://github.com/Wolfgangrush/pseudonymisation-gateway) repository ಅನ್ನು ಐಚ್ಛಿಕ ಕೈಪಿಡಿ ಹಂತವಾಗಿ ನೀವೇ ಬಳಸಬಹುದು). ಪೂರ್ಣ ವಿವರಗಳು: [PRIVACY.kn.md](PRIVACY.kn.md) (ಕಾನೂನುಬದ್ಧವಾಗಿ ಅಧಿಕೃತ: [PRIVACY.md](PRIVACY.md)).

## ಲೇಖಕ

[Wolfgang Rush](https://github.com/Wolfgangrush) — ಮುಕ್ತವಾಗಿ lawtech ನಿರ್ಮಿಸುತ್ತಿರುವ ಭಾರತೀಯ ವಕೀಲ.

ಸಂಪರ್ಕ: advrushikeshravindramahajan@gmail.com
