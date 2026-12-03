# গোপনীয়তা নীতি — Wolfgang Rush plugin পরিবার

> ℹ️ **এটি সংক্ষিপ্ত অনুবাদ।** আইনগতভাবে প্রামাণিক সংস্করণ ইংরেজিতে [PRIVACY.md](PRIVACY.md)-এ রয়েছে।

**Plugin পরিবার:** Wolfgang Rush — Claude Code-এর জন্য open-source ভারতীয় আইনি drafting plugins
**প্রকাশক:** রুষিকেশ আর. মাহাজন, Wolfgang Rush নামে প্রকাশিত
**যোগাযোগ:** advrushikeshravindramahajan@gmail.com
**কার্যকর তারিখ:** ১৭ মে ২০২৬

---

## ১. Data সংগ্রহ

Wolfgang Rush plugin পরিবার **আপনার কোনো data সংগ্রহ করে না, সংরক্ষণ করে না, বা প্রেরণ করে না** — প্রকাশকের কাছে বা প্রকাশক কর্তৃক পরিচালিত কোনো তৃতীয় পক্ষের কাছে।

## ২. Plugins কীভাবে কাজ করে

প্রতিটি plugin **সম্পূর্ণরূপে স্থানীয়ভাবে** আপনার Claude Code installation-এর মধ্যে চলে। Plugin-এর agents, skills, এবং templates আপনার স্থানীয় filesystem থেকে পড়া হয়। আপনার সরবরাহ করা case-folder contents (facts, prior pleadings, statutory anchors, prayer briefs, exhibits) স্থানীয়ভাবে Claude Code দ্বারা process করা হয়, এবং স্বাভাবিক Claude Code operation-এর পথে শুধুমাত্র আপনার এবং Anthropic-এর Claude API-এর মধ্যে প্রেরিত হয়।

প্রকাশক এই plugins সম্পর্কিত **কোনো** server, telemetry endpoint, analytics service, error-reporting service, license-verification service, বা data-collection infrastructure পরিচালনা করেন না।

## ৩. Anthropic-এ পাঠানো Data

Plugins-এর ব্যবহারে user prompts এবং case-folder contents আপনার নিজস্ব Claude Code installation দ্বারা Anthropic-এর Claude API-এ পাঠানো হয়। সেই data flow https://www.anthropic.com/legal/privacy-এ পাওয়া **Anthropic-এর Privacy Policy** এবং ব্যবহারকারীর Claude Code subscription-এর ক্ষেত্রে প্রযোজ্য Anthropic-এর বাণিজ্যিক শর্তাবলি দ্বারা পরিচালিত হয়।

প্রকাশক সেই data flow-এর একটি পক্ষ নন, user prompts বা case-folder contents-এর কোনো অ্যাক্সেস নেই, এবং কোনো generated output-এর কপি পান না।

## ৪. কোনো user account নেই

Plugins-এর জন্য কোনো user account, login, বা পরিচয় ধাপ প্রয়োজন নেই। কোনো registration, email signup, বা licence-key activation নেই।

## ৫. Source code স্বচ্ছতা

সম্পূর্ণ plugin source code MIT License-এর অধীনে https://github.com/Wolfgangrush-এ প্রকাশিত। ব্যবহারকারী, system administrators, এবং security reviewers যেকোনো সময় plugin code-এর প্রতিটি লাইন পরিদর্শন করতে পারেন। এতে কোনো বদ্ধ উপাদান, কোনো অস্পষ্ট (obfuscated) binary, এবং কোনো remote-loaded code path নেই।

## ৬. শিশু

এই plugins যোগ্য আইনজীবী, law-firm staff, in-house counsel, এবং প্রশিক্ষিত paralegal কর্মীদের ব্যবহারের জন্য পেশাদার আইনি drafting সরঞ্জাম। এগুলি ১৩ বছরের কম বয়সী শিশুদের জন্য নির্দেশিত, বিপণিত, বা ব্যবহারের উদ্দেশ্যে নয়।

## ৭. পেশাগত গোপনীয়তা

ব্যবহারকারীদের — বিশেষত আইনজীবী এবং law-firm staff — লক্ষ্য রাখা উচিত যে Claude Code-এ দেওয়া case-folder contents-এ Bharatiya Sakshya Adhiniyam ২০২৩-এর ধারা ১৩২ / Indian Evidence Act ১৮৭২-এর ধারা ১২৬-এর অধীনে advocate-client confidentiality বা অন্যান্য পেশাগত-গোপনীয়তা বাধ্যবাধকতা আকর্ষণ করতে পারে এমন উপাদান থাকতে পারে। Plugin-কে কী উপাদান সরবরাহ করতে হবে তা সিদ্ধান্ত আপনার পেশাগত দায়িত্ব এবং প্রযোজ্য বার-কাউন্সিল বিধি ও মক্কেল চুক্তির শর্তাবলির সাথে সঙ্গতিপূর্ণ হওয়া উচিত।

## ৮. এই নীতিতে পরিবর্তন

এই গোপনীয়তা নীতিতে যেকোনো পরিবর্তন https://github.com/Wolfgangrush/wolfgang-rush-marketplace-এর সর্বজনীন Git ইতিহাসে commit করা হবে এবং marketplace README-তে ঘোষণা করা হবে। প্রতিটি গুরুত্বপূর্ণ পরিবর্তনে এই নথির শীর্ষে থাকা কার্যকর তারিখ হালনাগাদ করা হবে।

## ৯. যোগাযোগ

গোপনীয়তা সংক্রান্ত প্রশ্ন, নিরাপত্তা প্রকাশ, এবং plugin data আচরণ সম্পর্কে প্রশ্ন:
advrushikeshravindramahajan@gmail.com

## ১০. দাবিত্যাগ

এই গোপনীয়তা নীতি কেবল Wolfgang Rush plugin পরিবারের data-ব্যবহারের অবস্থান বর্ণনা করে। এটি Anthropic Privacy Policy, Anthropic Acceptable Use Policy, বা Claude Code কিংবা ব্যবহারকারীর Anthropic API ব্যবহারের ক্ষেত্রে প্রযোজ্য অন্য কোনো শর্তাবলি পরিবর্তন, প্রতিস্থাপন, বা সম্প্রসারণ করে না।

---

সম্পূর্ণ আইনি পাঠের জন্য: [PRIVACY.md](PRIVACY.md)
