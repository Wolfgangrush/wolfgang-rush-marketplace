# Wolfgang Rush — اردو

> ⚠️ **یہ ترجمہ کمیونٹی شراکت کے لیے کھلا ہے۔** بہتری کے لیے، [issue](https://github.com/Wolfgangrush/wolfgang-rush-marketplace/issues) کھولیں یا pull request بھیجیں۔

Claude Code کے لیے open-source plugin خاندان — بھارتی عدالتوں کے لیے litigation drafting کے واسطے۔ چودہ عدالت-مخصوص drafting plugin، ہر ایک چھ-agent pipeline (Reader → Formatter → Drafter → Verifier → Refiner → Overseer) کے ساتھ۔

MIT لائسنس کے تحت۔ کوئی telemetry نہیں۔ کوئی user account نہیں۔ مکمل طور پر آپ کے مقامی Claude Code installation میں چلتا ہے۔

---

## انسٹالیشن (Installation)

> ⚠️ **Claude Desktop app کا "Upload local plugin" (drag-drop .zip) فیچر ان plugins کے ساتھ کام نہیں کرتا** — schema mismatch کی وجہ سے۔ Desktop صارفین: نیچے دیا گیا Claude Code (CLI) راستہ استعمال کریں، یا Anthropic propagation کا انتظار کریں۔

### Claude Code (CLI) — واحد کام کرنے والا direct-install راستہ

اگر آپ کے پاس Claude Code installed ہے، تو ایک ہی marketplace سے پورا خاندان install کریں:

```bash
/plugin marketplace add Wolfgangrush/wolfgang-rush-marketplace
/plugin install indian-hc-drafting@wolfgang-rush
```

`indian-hc-drafting` کی جگہ جدول سے کوئی بھی plugin کا نام رکھیں۔

---

## 14 plugins

ہر plugin کے لیے source repository link کے ساتھ مرکزی README کا **The 14 plugins** جدول دیکھیں۔

---

## رازداری

Wolfgang Rush plugin خاندان ناشر کے لیے آپ کا کوئی بھی data **جمع یا محفوظ نہیں کرتا**، لیکن آپ جو case documents اور prompts لوڈ کرتے ہیں وہ آپ کے استعمال کردہ AI model (Anthropic کے Claude API — Claude یا Gemini) کو بھیجے جاتے ہیں، اور model اصل نام، نمبر اور اعداد و شمار دیکھتا ہے۔ `case-facts.md` میں `[Placeholder]` لیبل محض drafting میں مدد کے لیے ہیں، **رازداری کا کوئی کنٹرول نہیں**۔ اگر رازداری درکار ہو تو دستاویزات لوڈ کرنے سے پہلے مؤکل کی شناختی معلومات ہٹا دیں یا چھپا دیں (اس کے لیے علیحدہ [pseudonymisation-gateway](https://github.com/Wolfgangrush/pseudonymisation-gateway) repository کو اختیاری دستی مرحلے کے طور پر خود استعمال کیا جا سکتا ہے)۔ مکمل تفصیلات: [PRIVACY.ur.md](PRIVACY.ur.md) (قانونی طور پر مستند: [PRIVACY.md](PRIVACY.md))۔

## مصنف

[Wolfgang Rush](https://github.com/Wolfgangrush) — کھلے میں lawtech بناتا ہوا بھارتی وکیل۔

رابطہ: advrushikeshravindramahajan@gmail.com
