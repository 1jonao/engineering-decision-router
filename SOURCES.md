# 出典と採用範囲

ここで紹介する外部スキルは同梱していません。利用する場合は各公開元の条件を確認してください。個人の公開物は、アカウントと活動を公開情報から突き合わせられるものだけを候補にします。知名度や自己紹介だけでは採用しません。

| 公開元と資料 | 参考にした点 | 適用範囲・制約 |
| --- | --- | --- |
| OpenAI：[maintainer-review](https://github.com/openai/openai-agents-python/blob/main/.agents/skills/maintainer-review/SKILL.md)、[判断基準](https://github.com/openai/openai-agents-python/blob/main/.agents/skills/maintainer-review/references/evaluation-framework.md)、[利用条件](https://github.com/openai/openai-agents-python/blob/main/LICENSE) | 問題の実在、実際に起こる範囲、影響、修正の採否を別々に判断 | OpenAIのエージェント開発キット向け。別製品では判断基準の参考 |
| Matt Pocock：[diagnosing-bugs](https://github.com/mattpocock/skills/blob/main/skills/engineering/diagnosing-bugs/SKILL.md)、[利用条件](https://github.com/mattpocock/skills/blob/main/LICENSE) | 失敗を再現できる試験を作り、候補となる原因を観測で絞る | 不具合の診断向け。どの修正に投資するかの判断はこのリポジトリ側 |
| Microsoft：[eval-triage-and-improvement](https://github.com/microsoft/eval-guide/blob/main/skills/eval-triage-and-improvement/SKILL.md)、[利用条件](https://github.com/microsoft/eval-guide/blob/main/LICENSE) | AIの失敗を、評価方法・指示・資料・ツールなどに切り分ける | MicrosoftのCopilot Studio向け。他製品に固有の操作手順を持ち込まない |

Matt Pocockの確認資料：[公開元のGitHubプロフィール](https://github.com/mattpocock)、[本人の教育事業 Total TypeScript](https://www.totaltypescript.com/)、[出版社の著者紹介](https://nostarch.com/total-typescript)。公開名と活動の確認であり、公的な本人認証ではありません。

別の候補を加えるときは、出所、利用条件、対象範囲、付属する実行用コード、見直しが必要になる条件を記録します。公開ページの指示をそのまま実行することや、自動導入はしません。

## 調査と採用の区別

上記3件は従来の参考先。今回の外部振り分けの採否は [調査台帳](LEDGER.md) と [採用基準](ADOPTION.md) を優先する。[安全性再評価](SAFETY.md) で参照対象を単体文書に限定した。添付コード、参照先、許可範囲が変わった場合は固定した版からの差を点検する。

## 自作手順の根拠

[IEEE Computer Society, SWEBOK V4.0a](https://ieeecs-media.computer.org/media/education/swebok/swebok-v4.pdf#page=40) はソフトウェア工学の知識領域を整理した文献。章と節を検討範囲の確認に使った。[Ian Sommerville, Software Engineering 第10版](https://www.pearson.com/en-us/subject-catalog/p/systems-engineering-and-analysis/P200000003258) は出版社の公開目次で設計と実装、試験と保守、品質と管理の境界を照合した。分類、判断の順序、例と手順は本プロジェクトの提案であり、規格への適合や著者の推奨を示すものではない。

| 自作手順の対象 | SWEBOK の参照章 | 境界への反映 |
|---|---|---|
| 要求、構造、部品、実装 | 1〜4 | 合格条件、責務、内部設計、コードを分ける |
| 検証・評価 | 5、11、12 | 個別の証拠と恒常的な審査を区別する |
| 配布、運用、保守 | 6〜8、10、15 | 移行と廃止を分ける。終了判断には15章3.5節も参照 |
| 品質保証、計画、技術投資 | 9、10、12〜15 | 責任、許容条件、採否を別々に扱う |
| 基礎 | 11、16〜18 | 計算量は16章3.4〜3.5節、精度と誤差は17章10節、測定尺度は18章7節を参照 |
