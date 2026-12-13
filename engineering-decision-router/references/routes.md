# 振り分け先と出典

まず利用可能な専門スキルの名前と説明、対象プロジェクトの手順を確認する。次の公開先は、適用範囲と出典を確認するための一覧。既に導入済みで、対象と権限が一致するものにだけ渡す。用途が合わない手順を、別プロジェクトにそのまま適用しない。

| 仕事 | 専門スキルまたは参照先 | 返してほしい結果 |
| --- | --- | --- |
| 不具合・速度低下の診断 | Matt Pocock の [diagnosing-bugs](https://github.com/mattpocock/skills/blob/main/skills/engineering/diagnosing-bugs/SKILL.md)。導入済みなら通常の不具合調査の候補 | 最小の再現条件、仮説ごとの観測、原因が分かった範囲 |
| AI出力の評価 | Microsoft の [eval-triage-and-improvement](https://github.com/microsoft/eval-guide/blob/main/skills/eval-triage-and-improvement/SKILL.md)。Microsoft の Copilot Studio 向け。他の製品ではその操作を実行せず、手元で使える評価スキルを選ぶ | 失敗の分類、条件をそろえた変更前後の比較、守るべき挙動への副作用 |
| 変更案の審査 | OpenAI の [maintainer-review](https://github.com/openai/openai-agents-python/blob/main/.agents/skills/maintainer-review/SKILL.md) は同社のエージェント開発キット用。別の製品では、リポジトリで使える変更審査スキルを選び、必要なら [判断基準](https://github.com/openai/openai-agents-python/blob/main/.agents/skills/maintainer-review/references/evaluation-framework.md) を資料として参照 | 実利用での影響、壊れる可能性がある既存動作、採否の根拠 |
| 設計案の比較 | リポジトリで使える設計・意思決定スキル。適切なものがなければ新しい依存を足さず、このスキルの比較項目で判断 | 見送り・限定修正・共通修正の違い、導入後の費用、見直す条件 |

## 公開スキルを候補に入れる条件

- 組織が公開するものは、公式サイトや公式の公開アカウントから出所を確かめる。
- 個人が公開するものは、**公開名と当該アカウントのつながり、本人の活動や職歴を裏づける公開情報**の両方を確認する。本人の公式サイトと著書の出版社などを突き合わせる。表示名、人気、自己紹介だけでは採用しない。確認できない個人のスキルは渡し先にしない。身分証明書や私生活の情報は不要。
- 配布元と使ってよい条件を確認し、指示本文、参照ファイル、実行用コードを点検する。導入する場合は確認した版を固定し、権限の追加や外部送信、実行用コードの起動を自動で行わない。
- Matt Pocock は [GitHubプロフィール](https://github.com/mattpocock) と [本人が運営する Total TypeScript](https://www.totaltypescript.com/) の活動が一致し、[出版社 No Starch Press の著者紹介](https://nostarch.com/total-typescript) でも著者名と活動を裏づけられる。これは公開名と活動の確認であって、公的な本人認証ではない。
- ライセンス（利用・再配布の条件）：[Matt Pocock](https://github.com/mattpocock/skills/blob/main/LICENSE)、[Microsoft](https://github.com/microsoft/eval-guide/blob/main/LICENSE)、[OpenAI](https://github.com/openai/openai-agents-python/blob/main/LICENSE)。本文や実行用コードはこのスキルに同梱していない。

## 振り分け例

- AIの回答に見慣れない単語が一度だけ出た：まずAI出力の評価へ。同じモデルと資料で、指示の違いだけを変えて比較する。出典名や日付を変えないことも見る。単語置換や推論ソフトの変更を最初から決めない。
- 表示の誤字で修正箇所が明らか：このスキルを使わず直接直す。複数画面の失敗でも共通原因か不明なら、まず診断へ。
- 同じ原因の失敗が複数経路で再現し、狭い案と共通の案がある：設計案の比較へ。共通修正案の取り込み前に、必要なら変更案の審査へ。
