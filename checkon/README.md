# CheckOn

Check whether an assistant uses a corrected fact and can identify the date a statement was made. Each exercise contains a fictional English conversation with four questions about current facts and two about dates. Pick one of ten fixed sets, A through J. The scorer distinguishes an older answer from an unrelated error or an unknown answer.

## Try it

- “Run CheckOn set A once. Explain any missed corrections.”
- “체크온 B 세트로 날짜와 정정을 점검하고 예전 답을 따로 알려줘.”

For a fresh comparison, open a new conversation, select a set and keep the first six answers. Responses are graded with a fixed list of accepted spellings. Additional commentary in a short answer may be marked wrong. A previous value counts as one miss.

## Requirements and data use

The built-in scorer needs a Python 3 execution environment with access to the plugin files. It uses the standard library. It makes no network requests, stores no responses and needs no API key. The host platform processes chat content under its own policies. Use the fictional exercises only. Do not send personal details, private conversations or customer records.

## Scope

The exercise checks reading a supplied transcript in one turn. It cannot establish long-term memory or performance in a real deployment. The questions are fixed and the answer key ships with the plugin, so results are for practice. The date test materials include their original MIT license.
