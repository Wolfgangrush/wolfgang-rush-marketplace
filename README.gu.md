# Wolfgang Rush — ગુજરાતી

> ⚠️ **આ અનુવાદ સમુદાય-યોગદાન માટે ખુલ્લો છે.** સુધારણા માટે, [issue](https://github.com/Wolfgangrush/wolfgang-rush-marketplace/issues) ખોલો અથવા pull request મોકલો.

Claude Code માટે open-source plugin કુટુંબ — ભારતીય અદાલતો માટે litigation drafting માટે. ચૌદ અદાલત-વિશિષ્ટ drafting plugin, દરેક છ-agent pipeline (Reader → Formatter → Drafter → Verifier → Refiner → Overseer) સાથે.

MIT લાયસન્સ હેઠળ. કોઈ telemetry નથી. કોઈ user account નથી. સંપૂર્ણ રીતે તમારા સ્થાનિક Claude Code installation માં ચાલે છે.

---

## ઇન્સ્ટોલેશન (Installation)

> ⚠️ **Claude Desktop app નું "Upload local plugin" (drag-drop .zip) ફીચર આ plugins સાથે કામ કરતું નથી** — schema mismatch ને કારણે. Desktop વપરાશકર્તાઓ: નીચેનો Claude Code (CLI) માર્ગ વાપરો, અથવા Anthropic propagation ની રાહ જુઓ.

### Claude Code (CLI) — એકમાત્ર કાર્યરત direct-install માર્ગ

જો તમારી પાસે Claude Code installed હોય, તો એક જ marketplace માંથી સંપૂર્ણ કુટુંબ ઇન્સ્ટોલ કરો:

```bash
/plugin marketplace add Wolfgangrush/wolfgang-rush-marketplace
/plugin install indian-hc-drafting@wolfgang-rush
```

`indian-hc-drafting` ની જગ્યાએ કોષ્ટકમાંથી કોઈપણ plugin નામ મૂકો.

---

## 14 plugins

દરેક plugin માટે source repository link સાથે મુખ્ય README ના **The 14 plugins** કોષ્ટકને જુઓ.

---

## ગોપનીયતા

Wolfgang Rush plugin કુટુંબ પ્રકાશક માટે તમારો કોઈ પણ data **એકત્ર કે સંગ્રહિત કરતું નથી**, પરંતુ તમે લોડ કરો છો તે case documents અને prompts તમે ઉપયોગ કરો છો તે AI model (Anthropic ના Claude API — Claude અથવા Gemini) ને મોકલવામાં આવે છે, અને model અસલી નામો, સંખ્યાઓ અને આંકડા જુએ છે. `case-facts.md` માં `[Placeholder]` લેબલ્સ માત્ર drafting સહાય છે, **ગોપનીયતા નિયંત્રણ નથી**. જો ગોપનીયતા જરૂરી હોય, તો દસ્તાવેજો લોડ કરતા પહેલા અસીલની ઓળખ કરતી વિગતો દૂર કરો અથવા છુપાવો (આ માટે અલગ [pseudonymisation-gateway](https://github.com/Wolfgangrush/pseudonymisation-gateway) repository વૈકલ્પિક મેન્યુઅલ પગલા તરીકે જાતે વાપરી શકાય છે). પૂર્ણ વિગતો: [PRIVACY.gu.md](PRIVACY.gu.md) (કાનૂની રીતે અધિકૃત: [PRIVACY.md](PRIVACY.md)).

## લેખક

[Wolfgang Rush](https://github.com/Wolfgangrush) — ખુલ્લા રીતે lawtech બનાવનાર ભારતીય વકીલ.

સંપર્ક: advrushikeshravindramahajan@gmail.com
