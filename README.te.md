# Wolfgang Rush — తెలుగు

> ⚠️ **ఈ అనువాదం సమాజ-సహకారానికి తెరిచి ఉంది.** మెరుగుదలల కోసం, [issue](https://github.com/Wolfgangrush/wolfgang-rush-marketplace/issues) తెరవండి లేదా pull request పంపండి.

Claude Code కోసం open-source plugin కుటుంబం — భారతీయ న్యాయస్థానాలకు litigation drafting కోసం. పద్నాలుగు న్యాయస్థాన-నిర్దిష్ట drafting plugins, ప్రతిదీ ఆరు-agent pipeline (Reader → Formatter → Drafter → Verifier → Refiner → Overseer) తో.

MIT లైసెన్స్ క్రింద. telemetry లేదు. user account లేదు. పూర్తిగా మీ స్థానిక Claude Code installation లో నడుస్తుంది.

---

## ఇన్‌స్టాలేషన్ (Installation)

> ⚠️ **Claude Desktop app యొక్క "Upload local plugin" (drag-drop .zip) ఫీచర్ ఈ plugins తో పనిచేయదు** — schema mismatch కారణంగా. Desktop వినియోగదారులు: క్రింది Claude Code (CLI) మార్గాన్ని ఉపయోగించండి, లేదా Anthropic propagation కోసం వేచి ఉండండి.

### Claude Code (CLI) — ఒకే పనిచేసే direct-install మార్గం

మీ వద్ద Claude Code installed ఉంటే, ఒకే marketplace నుండి మొత్తం కుటుంబాన్ని install చేయండి:

```bash
/plugin marketplace add Wolfgangrush/wolfgang-rush-marketplace
/plugin install indian-hc-drafting@wolfgang-rush
```

`indian-hc-drafting` స్థానంలో పట్టిక నుండి ఏదైనా plugin పేరు ఉంచండి.

---

## 14 plugins

ప్రతి plugin కోసం source repository link లతో ప్రధాన README యొక్క **The 14 plugins** పట్టికను చూడండి.

---

## గోప్యత

Wolfgang Rush plugin కుటుంబం ప్రచురణకర్త కోసం మీ ఏ data ను కూడా **సేకరించదు లేదా నిల్వ చేయదు**, కానీ మీరు లోడ్ చేసే case documents మరియు prompts మీరు ఉపయోగించే AI model కు (Anthropic యొక్క Claude API — Claude లేదా Gemini) పంపబడతాయి, మరియు ఆ model అసలు పేర్లు, సంఖ్యలు మరియు అంకెలను చూస్తుంది. `case-facts.md` లోని `[Placeholder]` లేబుల్స్ drafting సహాయం మాత్రమే, **గోప్యతా నియంత్రణ కాదు**. గోప్యత అవసరమైతే, పత్రాలను లోడ్ చేసే ముందు క్లయింట్ గుర్తింపు వివరాలను తొలగించండి లేదా దాచండి (దీని కోసం ప్రత్యేకమైన [pseudonymisation-gateway](https://github.com/Wolfgangrush/pseudonymisation-gateway) repository ను ఐచ్ఛిక మాన్యువల్ దశగా చేతితో ఉపయోగించవచ్చు). పూర్తి వివరాలు: [PRIVACY.te.md](PRIVACY.te.md) (న్యాయపరంగా అధికారిక సంస్కరణ: [PRIVACY.md](PRIVACY.md)).

## రచయిత

[Wolfgang Rush](https://github.com/Wolfgangrush) — open గా lawtech నిర్మిస్తున్న భారతీయ న్యాయవాది.

సంప్రదింపులు: advrushikeshravindramahajan@gmail.com
