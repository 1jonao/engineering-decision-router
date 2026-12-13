# 出典と採用範囲

ここで紹介する外部スキルは同梱していません。利用する場合は各公開元の条件を確認してください。個人の公開物は、アカウントと活動を公開情報から突き合わせられるものだけを候補にします。知名度や自己紹介だけでは採用しません。

| 公開元と資料 | 参考にした点 | 適用範囲・制約 |
| --- | --- | --- |
| OpenAI：[maintainer-review](https://github.com/openai/openai-agents-python/blob/main/.agents/skills/maintainer-review/SKILL.md)、[判断基準](https://github.com/openai/openai-agents-python/blob/main/.agents/skills/maintainer-review/references/evaluation-framework.md)、[利用条件](https://github.com/openai/openai-agents-python/blob/main/LICENSE) | 問題の実在、実際に起こる範囲、影響、修正の採否を別々に判断 | OpenAIのエージェント開発キット向け。別製品では判断基準の参考 |
| Matt Pocock：[diagnosing-bugs](https://github.com/mattpocock/skills/blob/main/skills/engineering/diagnosing-bugs/SKILL.md)、[利用条件](https://github.com/mattpocock/skills/blob/main/LICENSE) | 失敗を再現できる試験を作り、候補となる原因を観測で絞る | 不具合の診断向け。どの修正に投資するかの判断はこのリポジトリ側 |
| Microsoft：[eval-triage-and-improvement](https://github.com/microsoft/eval-guide/blob/main/skills/eval-triage-and-improvement/SKILL.md)、[利用条件](https://github.com/microsoft/eval-guide/blob/main/LICENSE) | AIの失敗を、評価方法・指示・資料・ツールなどに切り分ける | MicrosoftのCopilot Studio向け。他製品に固有の操作手順を持ち込まない |

Matt Pocockの確認資料：[公開元のGitHubプロフィール](https://github.com/mattpocock)、[本人の教育事業 Total TypeScript](https://www.totaltypescript.com/)、[出版社の著者紹介](https://nostarch.com/total-typescript)。公開名と活動の確認であり、公的な本人認証ではありません。

別の候補を加えるときは、出所、利用条件、対象範囲、付属する実行用コード、見直しが必要になる条件を記録します。公開ページの指示をそのまま実行することや、自動導入はしません。
