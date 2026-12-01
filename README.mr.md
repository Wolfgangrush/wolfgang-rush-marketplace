# Wolfgang Rush — मराठी

> ⚠️ **हे भाषांतर समुदाय-योगदानास खुले आहे.** सुधारणा सुचवण्यासाठी कृपया [issue](https://github.com/Wolfgangrush/wolfgang-rush-marketplace/issues) उघडा किंवा pull request पाठवा.

Claude Code साठी ओपन-सोर्स प्लगइन कुटुंब — भारतीय न्यायालयांसमोरील खटला-मसुदा (litigation drafting) तयार करण्यासाठी. चौदा न्यायालय-विशिष्ट drafting प्लगइन, प्रत्येक सहा-एजंट pipeline (Reader → Formatter → Drafter → Verifier → Refiner → Overseer) सोबत.

MIT परवान्याअंतर्गत. कोणतीही telemetry नाही. कोणतेही user account नाही. संपूर्णपणे आपल्या स्थानिक Claude Code installation मध्ये चालते.

---

## स्थापना (Installation)

> ⚠️ **Claude Desktop अ‍ॅपचे "Upload local plugin" (drag-drop .zip) वैशिष्ट्य या प्लगइन्ससोबत काम करत नाही** — schema mismatch मुळे. Desktop वापरकर्ते: खालील Claude Code (CLI) मार्ग वापरा, किंवा Anthropic द्वारा propagation ची प्रतीक्षा करा.

### Claude Code (CLI) — एकमेव कार्यरत direct-install मार्ग

जर आपल्याकडे Claude Code installed असेल, तर एकाच marketplace मधून संपूर्ण कुटुंब install करा:

```bash
/plugin marketplace add Wolfgangrush/wolfgang-rush-marketplace
/plugin install indian-hc-drafting@wolfgang-rush
```

`indian-hc-drafting` ऐवजी तक्त्यातील कोणतेही प्लगइन नाव टाका.

---

## 14 प्लगइन

मुख्य README ची **The 14 plugins** तक्त्यात प्रत्येक प्लगइनसाठी source repository link दिले आहेत.

---

## गोपनीयता

Wolfgang Rush प्लगइन कुटुंब प्रकाशकासाठी आपला कोणताही data **गोळा किंवा साठवत नाही**, परंतु आपण लोड केलेले case documents आणि prompts आपण वापरत असलेल्या AI model ला (Anthropic चे Claude API — Claude किंवा Gemini) पाठवले जातात आणि model ला खरी नावे, क्रमांक आणि आकडे दिसतात. `case-facts.md` मधील `[Placeholder]` लेबले हे केवळ मसुदा-लेखनाचे साधन आहेत, **गोपनीयता नियंत्रण नाहीत**. गोपनीयतेची आवश्यकता असल्यास, दस्तऐवज लोड करण्यापूर्वी अशिलाची ओळख पटवणारी माहिती काढून टाका किंवा लपवा (यासाठी स्वतंत्र [pseudonymisation-gateway](https://github.com/Wolfgangrush/pseudonymisation-gateway) repository ऐच्छिक मॅन्युअल पायरी म्हणून हाताने वापरता येते). संपूर्ण तपशील: [PRIVACY.mr.md](PRIVACY.mr.md) (कायदेशीरदृष्ट्या प्रामाणिक: [PRIVACY.md](PRIVACY.md)).

## लेखक

[Wolfgang Rush](https://github.com/Wolfgangrush) — मुक्तपणे lawtech बांधणारा भारतीय अधिवक्ता.

संपर्क: advrushikeshravindramahajan@gmail.com
