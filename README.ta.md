# Wolfgang Rush — தமிழ்

> ⚠️ **இந்த மொழிபெயர்ப்பு சமூகப் பங்களிப்புக்குத் திறந்துள்ளது.** திருத்தங்களுக்கு, [issue](https://github.com/Wolfgangrush/wolfgang-rush-marketplace/issues) திறக்கவும் அல்லது pull request அனுப்பவும்.

Claude Code-க்கான திறந்த-மூல plugin குடும்பம் — இந்திய நீதிமன்றங்களுக்கான வழக்கு-வரைவுக்கு (litigation drafting). பதினான்கு நீதிமன்ற-குறிப்பிட்ட drafting plugin, ஒவ்வொன்றும் ஆறு-agent pipeline (Reader → Formatter → Drafter → Verifier → Refiner → Overseer) கொண்டது.

MIT உரிமத்தின் கீழ். telemetry இல்லை. user account இல்லை. முழுவதும் உங்கள் உள்ளூர் Claude Code installation-இல் இயங்குகிறது.

---

## நிறுவல் (Installation)

> ⚠️ **Claude Desktop செயலியின் "Upload local plugin" (drag-drop .zip) வசதி இந்த plugin-களுடன் வேலை செய்யாது** — schema mismatch காரணமாக. Desktop பயனர்கள்: கீழே உள்ள Claude Code (CLI) வழியைப் பயன்படுத்தவும், அல்லது Anthropic propagation-க்காக காத்திருக்கவும்.

### Claude Code (CLI) — ஒரே செயல்படும் direct-install வழி

உங்களிடம் Claude Code installed இருந்தால், ஒரே marketplace-இலிருந்து முழு குடும்பத்தையும் நிறுவவும்:

```bash
/plugin marketplace add Wolfgangrush/wolfgang-rush-marketplace
/plugin install indian-hc-drafting@wolfgang-rush
```

`indian-hc-drafting` இடத்தில் அட்டவணையில் இருந்து எந்தவொரு plugin பெயரையும் வைக்கவும்.

---

## 14 plugin-கள்

ஒவ்வொரு plugin-க்கும் source repository link-களுடன் முதன்மை README-இன் **The 14 plugins** அட்டவணையைப் பார்க்கவும்.

---

## தனியுரிமை

Wolfgang Rush plugin குடும்பம் வெளியீட்டாளருக்காக உங்கள் எந்த data-வையும் **சேகரிக்கவோ சேமிக்கவோ செய்யாது**, ஆனால் நீங்கள் ஏற்றும் case documents மற்றும் prompts நீங்கள் பயன்படுத்தும் AI model-க்கு (Anthropic-ன் Claude API — Claude அல்லது Gemini) அனுப்பப்படுகின்றன, மேலும் அந்த model உண்மையான பெயர்கள், எண்கள் மற்றும் விவரங்களைப் பார்க்கிறது. `case-facts.md`-இல் உள்ள `[Placeholder]` குறியீடுகள் வரைவு உதவி மட்டுமே, **தனியுரிமைக் கட்டுப்பாடு அல்ல**. இரகசியத்தன்மை தேவைப்பட்டால், ஆவணங்களை ஏற்றுவதற்கு முன் வாடிக்கையாளர் அடையாள விவரங்களை நீக்கவும் அல்லது மறைக்கவும் (இதற்குத் தனிப்பட்ட [pseudonymisation-gateway](https://github.com/Wolfgangrush/pseudonymisation-gateway) repository-ஐ விருப்பமான கைமுறைப் படியாகப் பயன்படுத்தலாம்). முழு விவரம்: [PRIVACY.ta.md](PRIVACY.ta.md) (சட்டப்பூர்வமாக அதிகாரபூர்வமானது: [PRIVACY.md](PRIVACY.md)).

## ஆசிரியர்

[Wolfgang Rush](https://github.com/Wolfgangrush) — திறந்தவெளியில் lawtech கட்டும் இந்திய வழக்கறிஞர்.

தொடர்பு: advrushikeshravindramahajan@gmail.com
