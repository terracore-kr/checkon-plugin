# CheckOn

CheckOn is a free reading exercise from Belcore (GitHub account [terracore-kr](https://github.com/terracore-kr)). Can your assistant follow a change of plan, or does it repeat the old answer? Can it find the day a fact was mentioned?

[Open CheckOn in Claude](https://claude.ai/customize/plugins/id/c081613f-b6f2-429b-aa33-82a8411dd094%40anthropic-plugin-directory) · [Get help](https://github.com/terracore-kr/checkon-plugin/issues) · [Privacy](PRIVACY.md) · [Terms](TERMS.md) · [License scope](LICENSE.md)

## Try one exercise

1. Open the link in a Claude account with plugin access. Install or enable CheckOn if prompted. Workspace settings may restrict installation.
2. Start a new conversation and ask “Run CheckOn set A once. Show my score and explain any missed corrections.”
3. Check the results for four revised facts and two dates. Look for answers that repeat an earlier fact. Choose another letter from A through J for a different exercise.

한국어로는 “체크온 A 세트를 한 번 풀고, 정정된 정보 4개와 날짜 2개를 나눠 채점해 줘. 옛 값으로 답한 문항도 알려 줘.”라고 입력하세요.

## What the score means

Each of the ten sets contains one fictional English conversation and six questions. The answer keys are included. The score describes one attempt at reading a supplied conversation. It cannot establish long-term memory, real-world accuracy or independent certification.

| Edition | How it scores |
|---|---|
| [Claude reading edition](checkon-reading/) | Claude compares first answers with a written key. Grading and totals can vary. |
| [Python edition](checkon/) | A bundled Python 3 script compares short answers with accepted forms. Extra words can cause a mismatch. |

The folders are separate editions. Availability in a host's directory depends on that host. This repository does not require an API key, plugin subscription or private conversation history.

## Support

[Open a GitHub issue](https://github.com/terracore-kr/checkon-plugin/issues) using only the set letter, question number, edition and a description of the issue. Issues are public. Never include account details, personal information, credentials or private chat excerpts.
