# Wolfgang Rush — বাংলা

> ⚠️ **এই অনুবাদ সম্প্রদায়-অবদানের জন্য উন্মুক্ত।** উন্নতির জন্য, [issue](https://github.com/Wolfgangrush/wolfgang-rush-marketplace/issues) খুলুন বা pull request পাঠান।

Claude Code-এর জন্য open-source plugin পরিবার — ভারতীয় আদালতে litigation drafting-এর জন্য। চৌদ্দটি আদালত-নির্দিষ্ট drafting plugin, প্রতিটি ছয়-agent pipeline (Reader → Formatter → Drafter → Verifier → Refiner → Overseer) সহ।

MIT লাইসেন্সের অধীনে। কোনো telemetry নেই। কোনো user account নেই। সম্পূর্ণভাবে আপনার স্থানীয় Claude Code installation-এ চলে।

---

## ইনস্টলেশন (Installation)

> ⚠️ **Claude Desktop app-এর "Upload local plugin" (drag-drop .zip) ফিচার এই plugins-এর সাথে কাজ করে না** — schema mismatch-এর কারণে। Desktop ব্যবহারকারীরা: নীচের Claude Code (CLI) পথটি ব্যবহার করুন, অথবা Anthropic propagation-এর জন্য অপেক্ষা করুন।

### Claude Code (CLI) — একমাত্র কার্যকর direct-install পথ

যদি আপনার কাছে Claude Code installed থাকে, তাহলে একটি marketplace থেকে সম্পূর্ণ পরিবার ইনস্টল করুন:

```bash
/plugin marketplace add Wolfgangrush/wolfgang-rush-marketplace
/plugin install indian-hc-drafting@wolfgang-rush
```

`indian-hc-drafting`-এর জায়গায় তালিকা থেকে যেকোনো plugin-এর নাম দিন।

---

## 14 plugin

প্রতিটি plugin-এর জন্য source repository link সহ মূল README-এর **The 14 plugins** তালিকা দেখুন।

---

## গোপনীয়তা

Wolfgang Rush plugin পরিবার প্রকাশকের জন্য আপনার কোনো data **সংগ্রহ বা সংরক্ষণ করে না**, তবে আপনি যে case documents এবং prompts লোড করেন সেগুলি আপনার ব্যবহৃত AI model-এ (Anthropic-এর Claude API — Claude বা Gemini) পাঠানো হয় এবং model আসল নাম, সংখ্যা ও পরিসংখ্যান দেখতে পায়। `case-facts.md`-এর `[Placeholder]` লেবেলগুলি কেবল খসড়া তৈরির সহায়ক, **গোপনীয়তা নিয়ন্ত্রণ নয়**। গোপনীয়তার প্রয়োজন হলে নথি লোড করার আগে মক্কেলের শনাক্তকারী তথ্য সরিয়ে দিন বা আড়াল করুন (এর জন্য পৃথক [pseudonymisation-gateway](https://github.com/Wolfgangrush/pseudonymisation-gateway) repository-টি ঐচ্ছিক ম্যানুয়াল ধাপ হিসেবে হাতে ব্যবহার করা যেতে পারে)। সম্পূর্ণ বিবরণ: [PRIVACY.bn.md](PRIVACY.bn.md) (আইনগতভাবে প্রামাণিক: [PRIVACY.md](PRIVACY.md))।

## লেখক

[Wolfgang Rush](https://github.com/Wolfgangrush) — উন্মুক্তভাবে lawtech নির্মাণকারী ভারতীয় আইনজীবী।

যোগাযোগ: advrushikeshravindramahajan@gmail.com
