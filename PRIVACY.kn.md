# ಗೌಪ್ಯತೆ ನೀತಿ — Wolfgang Rush plugin ಕುಟುಂಬ

> ℹ️ **ಇದು ಸಂಕ್ಷಿಪ್ತ ಅನುವಾದ.** ಕಾನೂನುಬದ್ಧವಾಗಿ ಅಧಿಕೃತ ಆವೃತ್ತಿ ಇಂಗ್ಲಿಷ್‌ನಲ್ಲಿ [PRIVACY.md](PRIVACY.md) ನಲ್ಲಿದೆ.

**Plugin ಕುಟುಂಬ:** Wolfgang Rush — Claude Code ಗಾಗಿ open-source ಭಾರತೀಯ ಕಾನೂನು drafting plugins
**ಪ್ರಕಾಶಕ:** ರುಷಿಕೇಶ್ ಆರ್. ಮಹಾಜನ್, Wolfgang Rush ಎಂಬ ಹೆಸರಿನಲ್ಲಿ ಪ್ರಕಟಿಸಲಾಗಿದೆ
**ಸಂಪರ್ಕ:** advrushikeshravindramahajan@gmail.com
**ಜಾರಿಗೆ ಬಂದ ದಿನಾಂಕ:** ಮೇ 17, 2026

---

## 1. Data ಸಂಗ್ರಹ

Wolfgang Rush plugin ಕುಟುಂಬವು **ನಿಮ್ಮ ಯಾವುದೇ data ಯನ್ನು ಸಂಗ್ರಹಿಸುವುದಿಲ್ಲ, ಸಂಗ್ರಹಿಸಿಡುವುದಿಲ್ಲ, ಅಥವಾ ಪ್ರಸಾರ ಮಾಡುವುದಿಲ್ಲ** — ಪ್ರಕಾಶಕರಿಗೆ ಅಥವಾ ಪ್ರಕಾಶಕರಿಂದ ನಿರ್ವಹಿಸಲ್ಪಡುವ ಯಾವುದೇ ಮೂರನೇ ಪಕ್ಷಕ್ಕೆ.

## 2. Plugins ಹೇಗೆ ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತವೆ

ಪ್ರತಿ plugin **ಸಂಪೂರ್ಣವಾಗಿ ಸ್ಥಳೀಯವಾಗಿ** ನಿಮ್ಮ Claude Code installation ನಲ್ಲಿ ಚಲಿಸುತ್ತದೆ. Plugin ನ agents, skills, ಮತ್ತು templates ನಿಮ್ಮ ಸ್ಥಳೀಯ filesystem ನಿಂದ ಓದಲಾಗುತ್ತದೆ. ನೀವು ಒದಗಿಸಿದ case-folder contents (facts, prior pleadings, statutory anchors, prayer briefs, exhibits) ಸ್ಥಳೀಯವಾಗಿ Claude Code ನಿಂದ process ಆಗುತ್ತದೆ, ಮತ್ತು ಸಾಮಾನ್ಯ Claude Code operation ಮಾರ್ಗದಲ್ಲಿ ಕೇವಲ ನಿಮ್ಮ ಮತ್ತು Anthropic ನ Claude API ನಡುವೆ ಮಾತ್ರ ಪ್ರಸಾರವಾಗುತ್ತದೆ.

ಪ್ರಕಾಶಕರು ಈ plugins ಗೆ ಸಂಬಂಧಿಸಿದ **ಯಾವುದೇ** server, telemetry endpoint, analytics service, error-reporting service, license-verification service, ಅಥವಾ data-collection infrastructure ಚಲಾಯಿಸುವುದಿಲ್ಲ.

## 3. Anthropic ಗೆ ಕಳುಹಿಸಲಾದ Data

Plugin ಬಳಕೆಯಿಂದ user prompts ಮತ್ತು case-folder contents ನಿಮ್ಮ ಸ್ವಂತ Claude Code installation ಮೂಲಕ Anthropic ನ Claude API ಗೆ ಕಳುಹಿಸಲಾಗುತ್ತದೆ. ಆ data flow https://www.anthropic.com/legal/privacy ನಲ್ಲಿ ಲಭ್ಯವಿರುವ **Anthropic ನ Privacy Policy** ಮತ್ತು ಬಳಕೆದಾರರ Claude Code subscription ಗೆ ಅನ್ವಯವಾಗುವ Anthropic ನ ವಾಣಿಜ್ಯ ನಿಯಮಗಳ ಅಡಿಯಲ್ಲಿ ನಿರ್ವಹಿಸಲಾಗುತ್ತದೆ.

ಪ್ರಕಾಶಕರು ಆ data flow ನಲ್ಲಿ ಒಂದು ಪಕ್ಷದವರಲ್ಲ, user prompts ಅಥವಾ case-folder contents ಗೆ ಯಾವುದೇ ಪ್ರವೇಶವಿಲ್ಲ, ಮತ್ತು ಯಾವುದೇ generated output ನ ಪ್ರತಿಯನ್ನು ಪಡೆಯುವುದಿಲ್ಲ.

## 4. ಯಾವುದೇ user account ಇಲ್ಲ

Plugins ಗೆ ಯಾವುದೇ user account, login, ಅಥವಾ ಗುರುತಿನ ಹಂತದ ಅಗತ್ಯವಿಲ್ಲ. ಯಾವುದೇ registration, email signup, ಅಥವಾ licence-key activation ಇಲ್ಲ.

## 5. Source code ಪಾರದರ್ಶಕತೆ

ಸಂಪೂರ್ಣ plugin source code MIT License ಅಡಿಯಲ್ಲಿ https://github.com/Wolfgangrush ನಲ್ಲಿ ಪ್ರಕಟಿಸಲಾಗಿದೆ. ಬಳಕೆದಾರರು, system administrators, ಮತ್ತು security reviewers ಯಾವುದೇ ಸಮಯದಲ್ಲಿ plugin code ನ ಪ್ರತಿ ಸಾಲನ್ನು ಪರಿಶೀಲಿಸಬಹುದು. ಇದರಲ್ಲಿ ಯಾವುದೇ ಮುಚ್ಚಿದ ಘಟಕ, ಅಸ್ಪಷ್ಟ (obfuscated) binary, ಅಥವಾ remote-loaded code path ಇಲ್ಲ.

## 6. ಮಕ್ಕಳು

ಈ plugins ಅರ್ಹ ವಕೀಲರು, law-firm staff, in-house counsel, ಮತ್ತು ತರಬೇತಿ ಪಡೆದ paralegal ಸಿಬ್ಬಂದಿಯ ಬಳಕೆಗಾಗಿ ಉದ್ದೇಶಿಸಿರುವ ವೃತ್ತಿಪರ ಕಾನೂನು drafting ಸಾಧನಗಳಾಗಿವೆ. ಇವು 13 ವರ್ಷದೊಳಗಿನ ಮಕ್ಕಳಿಗೆ ನಿರ್ದೇಶಿಸಲ್ಪಟ್ಟಿಲ್ಲ, ಮಾರಾಟ ಮಾಡಲ್ಪಟ್ಟಿಲ್ಲ, ಅಥವಾ ಬಳಕೆಗೆ ಉದ್ದೇಶಿಸಲ್ಪಟ್ಟಿಲ್ಲ.

## 7. ವೃತ್ತಿಪರ ಗೌಪ್ಯತೆ

ಬಳಕೆದಾರರು — ವಿಶೇಷವಾಗಿ ವಕೀಲರು ಮತ್ತು law-firm staff — Claude Code ಗೆ ನೀಡಲಾದ case-folder contents ನಲ್ಲಿ Bharatiya Sakshya Adhiniyam 2023 ರ ಕಲಂ 132 / Indian Evidence Act 1872 ರ ಕಲಂ 126 ಅಡಿಯಲ್ಲಿ advocate-client confidentiality ಅಥವಾ ಇತರ ವೃತ್ತಿಪರ-ಗೌಪ್ಯತೆ ಕರ್ತವ್ಯಗಳನ್ನು ಆಕರ್ಷಿಸುವ ವಸ್ತುಗಳಿರಬಹುದು ಎಂಬುದನ್ನು ಗಮನಿಸಬೇಕು. Plugin ಗೆ ಯಾವ ವಸ್ತುಗಳನ್ನು ಒದಗಿಸಬೇಕು ಎಂಬ ನಿರ್ಧಾರ ನಿಮ್ಮ ವೃತ್ತಿಪರ ಜವಾಬ್ದಾರಿಯಾಗಿದೆ ಮತ್ತು ಅನ್ವಯವಾಗುವ ಬಾರ್-ಕೌನ್ಸಿಲ್ ನಿಯಮಗಳು ಹಾಗೂ ಕಕ್ಷಿದಾರರ ಒಪ್ಪಂದದ ನಿಯಮಗಳಿಗೆ ಅನುಗುಣವಾಗಿ ತೆಗೆದುಕೊಳ್ಳಬೇಕು.

## 8. ಈ ನೀತಿಯಲ್ಲಿನ ಬದಲಾವಣೆಗಳು

ಈ ಗೌಪ್ಯತೆ ನೀತಿಯಲ್ಲಿನ ಯಾವುದೇ ಬದಲಾವಣೆಯನ್ನು https://github.com/Wolfgangrush/wolfgang-rush-marketplace ನ ಸಾರ್ವಜನಿಕ Git ಇತಿಹಾಸದಲ್ಲಿ commit ಮಾಡಲಾಗುತ್ತದೆ ಮತ್ತು marketplace README ನಲ್ಲಿ ಪ್ರಕಟಿಸಲಾಗುತ್ತದೆ. ಪ್ರತಿ ಮಹತ್ವದ ಬದಲಾವಣೆಯಲ್ಲೂ ಈ ದಾಖಲೆಯ ಮೇಲ್ಭಾಗದಲ್ಲಿರುವ ಜಾರಿಗೆ ಬಂದ ದಿನಾಂಕವನ್ನು ನವೀಕರಿಸಲಾಗುತ್ತದೆ.

## 9. ಸಂಪರ್ಕ

ಗೌಪ್ಯತೆ ಪ್ರಶ್ನೆಗಳು, ಭದ್ರತಾ ಬಹಿರಂಗಪಡಿಸುವಿಕೆಗಳು, ಮತ್ತು plugin data ವರ್ತನೆಯ ಕುರಿತ ಪ್ರಶ್ನೆಗಳು:
advrushikeshravindramahajan@gmail.com

## 10. ಹಕ್ಕು ನಿರಾಕರಣೆ

ಈ ಗೌಪ್ಯತೆ ನೀತಿಯು Wolfgang Rush plugin ಕುಟುಂಬದ data-ಪದ್ಧತಿಗಳ ಸ್ಥಿತಿಯನ್ನು ಮಾತ್ರ ವಿವರಿಸುತ್ತದೆ. ಇದು Anthropic Privacy Policy, Anthropic Acceptable Use Policy, ಅಥವಾ Claude Code ಗೆ ಅಥವಾ ಬಳಕೆದಾರರ Anthropic API ಬಳಕೆಗೆ ಅನ್ವಯವಾಗುವ ಯಾವುದೇ ಇತರ ನಿಯಮಗಳನ್ನು ಮಾರ್ಪಡಿಸುವುದಿಲ್ಲ, ರದ್ದುಗೊಳಿಸುವುದಿಲ್ಲ, ಅಥವಾ ವಿಸ್ತರಿಸುವುದಿಲ್ಲ.

---

ಸಂಪೂರ್ಣ ಕಾನೂನು ಪಠ್ಯಕ್ಕಾಗಿ: [PRIVACY.md](PRIVACY.md)
