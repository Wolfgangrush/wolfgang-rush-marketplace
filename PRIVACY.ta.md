# தனியுரிமைக் கொள்கை — Wolfgang Rush plugin குடும்பம்

> ℹ️ **இது சுருக்க மொழிபெயர்ப்பு.** சட்டப்பூர்வமாக அதிகாரபூர்வமான பதிப்பு ஆங்கிலத்தில் [PRIVACY.md](PRIVACY.md) இல் உள்ளது.

**Plugin குடும்பம்:** Wolfgang Rush — Claude Code-க்கான திறந்த-மூல இந்திய சட்ட drafting plugin-கள்
**வெளியீட்டாளர்:** ருஷிகேஷ் ஆர். மகாஜன், Wolfgang Rush என்ற பெயரில் வெளியிடப்படுகிறது
**தொடர்பு:** advrushikeshravindramahajan@gmail.com
**நடைமுறை நாள்:** மே 17, 2026

---

## 1. Data சேகரிப்பு

Wolfgang Rush plugin குடும்பம் **உங்கள் எந்த data-வையும் சேகரிக்காது, சேமிக்காது, அல்லது அனுப்பாது** — வெளியீட்டாளருக்கோ, வெளியீட்டாளரால் இயக்கப்படும் எந்த மூன்றாம் தரப்பினருக்கோ.

## 2. Plugin-கள் எவ்வாறு இயங்குகின்றன

ஒவ்வொரு plugin-ம் **முற்றிலும் உள்ளூரில்** உங்கள் Claude Code installation-க்குள் இயங்குகிறது. Plugin-ன் agents, skills, மற்றும் templates உங்கள் உள்ளூர் filesystem-இலிருந்து படிக்கப்படுகின்றன. நீங்கள் வழங்கிய case-folder contents (facts, prior pleadings, statutory anchors, prayer briefs, exhibits) Claude Code-ஆல் உள்ளூரில் process செய்யப்படுகின்றன, மற்றும் சாதாரண Claude Code operation-ன் வழியில் உங்களுக்கும் Anthropic-ன் Claude API-க்கும் இடையே மட்டுமே அனுப்பப்படுகின்றன.

வெளியீட்டாளர் இந்த plugin-களுடன் தொடர்புடைய **எந்த** server, telemetry endpoint, analytics service, error-reporting service, license-verification service, அல்லது data-collection infrastructure-ஐயும் இயக்கவில்லை.

## 3. Anthropic-க்கு அனுப்பப்படும் Data

Plugin-ன் பயன்பாட்டிற்கான user prompts மற்றும் case-folder contents உங்கள் சொந்த Claude Code installation வழியாக Anthropic-ன் Claude API-க்கு அனுப்பப்படுகின்றன. அந்த data flow https://www.anthropic.com/legal/privacy-இல் கிடைக்கும் **Anthropic-ன் Privacy Policy** மற்றும் பயனரின் Claude Code subscription-க்குப் பொருந்தும் Anthropic-ன் வணிக விதிமுறைகள் மூலம் நிர்வகிக்கப்படுகிறது.

வெளியீட்டாளர் அந்த data flow-ல் ஒரு தரப்பினர் அல்ல, user prompts அல்லது case-folder contents-க்கு எந்த அணுகலும் இல்லை, மற்றும் எந்த generated output-ன் நகலும் பெறவில்லை.

## 4. User account இல்லை

Plugin-களுக்கு எந்த user account, login, அல்லது அடையாள படிநிலையும் தேவையில்லை. எந்த registration, email signup, அல்லது licence-key activation-ம் இல்லை.

## 5. Source code வெளிப்படைத்தன்மை

முழுவதும் plugin source code MIT License-இன் கீழ் https://github.com/Wolfgangrush-இல் வெளியிடப்பட்டுள்ளது. பயனர்கள், system administrators, மற்றும் security reviewers எந்த நேரத்திலும் plugin code-ன் ஒவ்வொரு வரியையும் ஆய்வு செய்யலாம். இதில் மூடிய கூறு, மறைக்கப்பட்ட (obfuscated) binary, அல்லது remote-loaded code path எதுவும் இல்லை.

## 6. குழந்தைகள்

இந்த plugin-கள் தகுதிவாய்ந்த வழக்கறிஞர்கள், law-firm staff, in-house counsel, மற்றும் பயிற்சி பெற்ற paralegal பணியாளர்கள் பயன்படுத்துவதற்கான தொழில்முறை சட்ட drafting கருவிகளாகும். இவை 13 வயதுக்குட்பட்ட குழந்தைகளை நோக்கியவையோ, அவர்களுக்கு சந்தைப்படுத்தப்படுபவையோ, அல்லது அவர்களின் பயன்பாட்டிற்கானவையோ அல்ல.

## 7. தொழில்முறை இரகசியம்

பயனர்கள் — குறிப்பாக வழக்கறிஞர்கள் மற்றும் law-firm staff — Claude Code-க்கு வழங்கப்படும் case-folder contents-ல் Bharatiya Sakshya Adhiniyam 2023-ன் பிரிவு 132 / Indian Evidence Act 1872-ன் பிரிவு 126-ன் கீழ் advocate-client confidentiality அல்லது பிற தொழில்முறை-இரகசிய கடமைகளை ஈர்க்கும் பொருள் இருக்கலாம் என்பதைக் கவனிக்க வேண்டும். Plugin-க்கு என்ன பொருள் வழங்க வேண்டும் என்ற முடிவு உங்கள் தொழில்முறை பொறுப்பு, மேலும் இது பொருந்தக்கூடிய bar-council விதிகள் மற்றும் வாடிக்கையாளர் ஒப்பந்த விதிமுறைகளுக்கு ஏற்ப எடுக்கப்பட வேண்டும்.

## 8. இந்தக் கொள்கையில் மாற்றங்கள்

இந்தத் தனியுரிமைக் கொள்கையில் செய்யப்படும் எந்த மாற்றமும் https://github.com/Wolfgangrush/wolfgang-rush-marketplace-ன் பொது Git வரலாற்றில் commit செய்யப்பட்டு marketplace README-இல் அறிவிக்கப்படும். ஒவ்வொரு முக்கிய மாற்றத்தின்போதும் இந்த ஆவணத்தின் மேலே உள்ள நடைமுறை நாள் புதுப்பிக்கப்படும்.

## 9. தொடர்பு

தனியுரிமை கேள்விகள், பாதுகாப்பு வெளிப்படுத்தல்கள், மற்றும் plugin data நடத்தை குறித்த கேள்விகள்:
advrushikeshravindramahajan@gmail.com

## 10. பொறுப்புத் துறப்பு

இந்தத் தனியுரிமைக் கொள்கை Wolfgang Rush plugin குடும்பத்தின் data-நடைமுறை நிலையை மட்டுமே விவரிக்கிறது. இது Anthropic Privacy Policy, Anthropic Acceptable Use Policy, அல்லது Claude Code-க்கோ பயனரின் Anthropic API பயன்பாட்டிற்கோ பொருந்தும் வேறு எந்த விதிமுறைகளையும் மாற்றவோ, மேலெழுதவோ, விரிவுபடுத்தவோ செய்யாது.

---

முழு சட்ட உரைக்கு: [PRIVACY.md](PRIVACY.md)
