# Lexicon (Android)
Offline vocabulary tutor. Lessons live in `www/data/lessons.json` (5 words, passage, 8 questions each).
Saturday = cumulative test drawn from every question in lessons so far (up to 40).

## Get the APK (no Android Studio needed)
1. Create a free GitHub repo and upload this folder's contents (including the hidden `.github` folder).
2. Open the repo's **Actions** tab, choose **Build APK**, press **Run workflow**.
3. When it finishes (~5 min), download `lexicon-apk` from the run page, unzip, copy `app-debug.apk` to your phone and install it (allow "install unknown apps").

## Add words
Append entries to `www/data/words.json` (same fields as the existing ones; optional `q` = a hand-written quiz question).
Every 5 words in order = one daily lesson. Optional reading passage for lesson N: add `"N": {passage, passageAr}` to `www/data/passages.json`.
Check your file with: `python3 tools/check.py`
