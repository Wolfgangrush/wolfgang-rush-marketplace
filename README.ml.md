# Wolfgang Rush — മലയാളം

> ⚠️ **ഈ വിവർത്തനം കമ്മ്യൂണിറ്റി-സംഭാവനയ്ക്കായി തുറന്നിരിക്കുന്നു.** മെച്ചപ്പെടുത്തലുകൾക്കായി, [issue](https://github.com/Wolfgangrush/wolfgang-rush-marketplace/issues) തുറക്കുക അല്ലെങ്കിൽ pull request അയയ്ക്കുക.

Claude Code-നായുള്ള open-source plugin കുടുംബം — ഇന്ത്യൻ കോടതികൾക്കായുള്ള litigation drafting-നായി. പതിനാല് കോടതി-നിർദ്ദിഷ്ട drafting plugin, ഓരോന്നും ആറ്-agent pipeline (Reader → Formatter → Drafter → Verifier → Refiner → Overseer) സഹിതം.

MIT ലൈസൻസിന് കീഴിൽ. telemetry ഇല്ല. user account ഇല്ല. പൂർണ്ണമായും നിങ്ങളുടെ പ്രാദേശിക Claude Code installation-ൽ പ്രവർത്തിക്കുന്നു.

---

## ഇൻസ്റ്റാളേഷൻ (Installation)

> ⚠️ **Claude Desktop app-ന്റെ "Upload local plugin" (drag-drop .zip) സവിശേഷത ഈ plugins-മായി പ്രവർത്തിക്കില്ല** — schema mismatch കാരണം. Desktop ഉപയോക്താക്കൾ: താഴെയുള്ള Claude Code (CLI) വഴി ഉപയോഗിക്കുക, അല്ലെങ്കിൽ Anthropic propagation-നായി കാത്തിരിക്കുക.

### Claude Code (CLI) — ഒറ്റ പ്രവർത്തിക്കുന്ന direct-install വഴി

നിങ്ങളുടെ പക്കൽ Claude Code installed ഉണ്ടെങ്കിൽ, ഒരൊറ്റ marketplace-ൽ നിന്ന് മുഴുവൻ കുടുംബവും install ചെയ്യുക:

```bash
/plugin marketplace add Wolfgangrush/wolfgang-rush-marketplace
/plugin install indian-hc-drafting@wolfgang-rush
```

`indian-hc-drafting`-ന്റെ സ്ഥാനത്ത് പട്ടികയിൽ നിന്നുള്ള ഏതെങ്കിലും plugin-ന്റെ പേര് വയ്ക്കുക.

---

## 14 plugins

ഓരോ plugin-നായുള്ള source repository link-കളോടു കൂടി പ്രധാന README-ന്റെ **The 14 plugins** പട്ടിക കാണുക.

---

## സ്വകാര്യത

Wolfgang Rush plugin കുടുംബം പ്രസാധകനുവേണ്ടി നിങ്ങളുടെ ഒരു data-യും **ശേഖരിക്കുകയോ സംഭരിക്കുകയോ ചെയ്യുന്നില്ല**, എന്നാൽ നിങ്ങൾ ലോഡ് ചെയ്യുന്ന case documents-ഉം prompts-ഉം നിങ്ങൾ ഉപയോഗിക്കുന്ന AI model-ലേക്ക് (Anthropic-ന്റെ Claude API — Claude അല്ലെങ്കിൽ Gemini) അയക്കപ്പെടുന്നു, കൂടാതെ model യഥാർത്ഥ പേരുകൾ, നമ്പറുകൾ, കണക്കുകൾ എന്നിവ കാണുന്നു. `case-facts.md`-ലെ `[Placeholder]` ലേബലുകൾ ഒരു drafting സഹായം മാത്രമാണ്, **സ്വകാര്യതാനിയന്ത്രണമല്ല**. രഹസ്യാത്മകത ആവശ്യമാണെങ്കിൽ, രേഖകൾ ലോഡ് ചെയ്യുന്നതിന് മുമ്പ് കക്ഷിയുടെ തിരിച്ചറിയൽ വിവരങ്ങൾ നീക്കം ചെയ്യുകയോ മറയ്ക്കുകയോ ചെയ്യുക (ഇതിനായി പ്രത്യേകമായ [pseudonymisation-gateway](https://github.com/Wolfgangrush/pseudonymisation-gateway) repository ഐച്ഛിക മാനുവൽ ഘട്ടമായി സ്വയം ഉപയോഗിക്കാവുന്നതാണ്). പൂർണ്ണ വിശദാംശങ്ങൾ: [PRIVACY.ml.md](PRIVACY.ml.md) (നിയമപരമായി ആധികാരികം: [PRIVACY.md](PRIVACY.md)).

## ഗ്രന്ഥകർത്താവ്

[Wolfgang Rush](https://github.com/Wolfgangrush) — തുറന്ന് lawtech നിർമ്മിക്കുന്ന ഇന്ത്യൻ അഭിഭാഷകൻ.

ബന്ധപ്പെടാൻ: advrushikeshravindramahajan@gmail.com
