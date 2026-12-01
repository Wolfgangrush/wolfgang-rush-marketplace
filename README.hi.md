# Wolfgang Rush — हिन्दी

> ⚠️ **यह अनुवाद समुदाय-योगदान-योग्य है।** यदि कोई वाक्यांश सुधार चाहता है, कृपया [issue](https://github.com/Wolfgangrush/wolfgang-rush-marketplace/issues) खोलें या pull request भेजें।

Claude Code के लिए ओपन-सोर्स प्लगइन परिवार — भारतीय न्यायालयों के लिए मुक़दमेबाज़ी से जुड़े मसौदे (drafting) तैयार करने हेतु। चौदह न्यायालय-विशिष्ट drafting प्लगइन, हर एक छह-एजेंट pipeline (Reader → Formatter → Drafter → Verifier → Refiner → Overseer) के साथ।

MIT लाइसेंस के तहत। कोई telemetry नहीं। कोई user account नहीं। पूरी तरह से आपके स्थानीय Claude Code installation में चलता है।

---

## स्थापना (Installation)

> ⚠️ **Claude Desktop ऐप का "Upload local plugin" (drag-drop .zip) feature इन प्लगइन्स के साथ काम नहीं करता** — schema mismatch के कारण। Desktop उपयोगकर्ता: नीचे दिया गया Claude Code (CLI) रास्ता उपयोग करें, या Anthropic द्वारा propagation का इंतज़ार करें।

### Claude Code (CLI) — एकमात्र काम करने वाला direct-install रास्ता

यदि आपके पास Claude Code installed है, तो एक ही marketplace से पूरा परिवार install करें:

```bash
/plugin marketplace add Wolfgangrush/wolfgang-rush-marketplace
/plugin install indian-hc-drafting@wolfgang-rush
```

`indian-hc-drafting` के स्थान पर तालिका से कोई भी प्लगइन नाम लगाएँ।

---

## 14 प्लगइन

देखें मुख्य README की **The 14 plugins** तालिका जिसमें हर प्लगइन के लिए source repository link दिए गए हैं।

---

## गोपनीयता

Wolfgang Rush प्लगइन परिवार प्रकाशक के लिए आपका कोई data **एकत्र या संग्रहीत नहीं करता**, लेकिन आपके द्वारा लोड किए गए case documents और prompts आपके उपयोग किए जाने वाले AI model (Anthropic के Claude API — Claude या Gemini) को भेजे जाते हैं, और model वास्तविक नाम, संख्याएँ और आँकड़े देखता है। `case-facts.md` में `[Placeholder]` लेबल केवल drafting की सुविधा के लिए हैं, **कोई privacy नियंत्रण नहीं**। यदि गोपनीयता आवश्यक हो, तो दस्तावेज़ लोड करने से पहले मुवक्किल की पहचान वाली जानकारी हटाएँ या छिपाएँ (इसके लिए अलग [pseudonymisation-gateway](https://github.com/Wolfgangrush/pseudonymisation-gateway) repository का उपयोग वैकल्पिक मैनुअल चरण के रूप में स्वयं किया जा सकता है)। पूरा विवरण: [PRIVACY.hi.md](PRIVACY.hi.md) (कानूनी रूप से प्रामाणिक: [PRIVACY.md](PRIVACY.md))।

## लेखक

[Wolfgang Rush](https://github.com/Wolfgangrush) — मुक्त रूप से lawtech बनाते हुए एक भारतीय अधिवक्ता।

संपर्क: advrushikeshravindramahajan@gmail.com
