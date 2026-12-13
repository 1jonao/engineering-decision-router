# 成果と専門スキルの対応

見出しの問いで範囲を絞り、行を一つ選ぶ。専門スキル内では同じ識別名の手順を使う。表の順序は優先順位を意味しない。

- 合格条件を定めるなら要求、その条件を満たした証拠は検証。個別変更の審査は検証、チームで審査基準を設けるなら品質保証。
- 複数の責務を割り振るなら全体構造。境界が決まった部品の中なら部品設計。方式が確定してコードを変えるなら実装。
- 次版の切り戻しは配布。現に起きている被害の抑制は復旧。旧版との併存は移行。
- 見送り・限定修正・共通修正の採否は技術投資。修正範囲が決まってから責務の配置を検討する。
- 一般的な手法自体が成果なら基礎。具体的な設計や比較実験が成果なら応用先を選ぶ。

## 要求・仕様　何を満たすべきかを決める

| 識別名 | 次に必要な成果 | 専門スキル |
|---|---|---|
| requirements.needs | 誰の何を改善するか、利用場面を決める | [se-specification](../../se-specification/SKILL.md) |
| requirements.specification | 通常、例外、性能目標、受入条件を測れる形にする | [se-specification](../../se-specification/SKILL.md) |
| requirements.requirements-change | 要求の優先度、変更の理由、仕様への影響を決める | [se-specification](../../se-specification/SKILL.md) |

## 全体構造　複数の部分にまたがる構造や境界を決める

| 識別名 | 次に必要な成果 | 専門スキル |
|---|---|---|
| architecture.boundaries | 機能をどの部分が担当し、何に依存するか | [se-design](../../se-design/SKILL.md) |
| architecture.system-contracts | サービス間の通信、共有データ、互換性の約束 | [se-design](../../se-design/SKILL.md) |
| architecture.deployment-architecture | 実行する場所、分散、障害を隔離する境界の設計 | [se-design](../../se-design/SKILL.md) |

## 部品の設計　境界を所与として内部の振る舞いを決める

| 識別名 | 次に必要な成果 | 専門スキル |
|---|---|---|
| design.behavior | 部品内の状態遷移、例外、画面の操作手順を設計する | [se-design](../../se-design/SKILL.md) |
| design.storage | データの構造、索引、一貫性の保ち方を決める | [se-design](../../se-design/SKILL.md) |
| design.algorithm-design | アルゴリズムや同時実行時の制御を選ぶ | [se-design](../../se-design/SKILL.md) |

## 実装　既知の仕様・設計を動くコードにする

| 識別名 | 次に必要な成果 | 専門スキル |
|---|---|---|
| construction.code | 新機能、既知原因の小修正、入力や例外の処理 | [se-construction](../../se-construction/SKILL.md) |
| construction.code-integration | 既に決めた約束に従い、連携や依存ライブラリを実装する | [se-construction](../../se-construction/SKILL.md) |
| construction.implementation-performance | 測定で特定した遅い処理を、振る舞いを維持して直す | [se-construction](../../se-construction/SKILL.md) |

## 検証・評価　期待との差、または原因を明らかにする証拠を取る

| 識別名 | 次に必要な成果 | 専門スキル |
|---|---|---|
| evidence.reproduce | 失敗条件を固定し、どの段階で変わったか判別する | [se-evidence](../../se-evidence/SKILL.md) |
| evidence.test | 単体・結合・画面などで仕様どおりか、正常動作が壊れていないかを確かめる | [se-evidence](../../se-evidence/SKILL.md) |
| evidence.validate | 仕様どおりでも、実際の利用目的を満たすかを確かめる | [se-evidence](../../se-evidence/SKILL.md) |
| evidence.model-evaluation | AIなどの誤りを、データ・モデル・指示・評価方法に分けて測る | [se-evidence](../../se-evidence/SKILL.md) |
| evidence.benchmark | 性能や費用の測定条件をそろえ、比較の偏りを減らす | [se-evidence](../../se-evidence/SKILL.md) |

## 版管理・ビルド・配布　どの構成をどう再現し、利用者へ届けるかを決める

| 識別名 | 次に必要な成果 | 専門スキル |
|---|---|---|
| delivery.versioning | 変更履歴、版の固定、再現に必要な設定を管理する | [se-delivery](../../se-delivery/SKILL.md) |
| delivery.build | ソースから配布物を作り、変更時の検査を自動化する | [se-delivery](../../se-delivery/SKILL.md) |
| delivery.release | 段階的な提供、導入判定、切り戻しの手順を決める | [se-delivery](../../se-delivery/SKILL.md) |

## 運用・復旧　利用中のサービスを観測し、維持または回復する

| 識別名 | 次に必要な成果 | 専門スキル |
|---|---|---|
| operations.observability | ログや計測値を使い、異常を検知できるようにする | [se-operations](../../se-operations/SKILL.md) |
| operations.incident | 進行中の障害で機能を回復し、被害と影響範囲を抑える | [se-operations](../../se-operations/SKILL.md) |
| operations.capacity | 処理能力、定常の運用手順、利用者向けの運用目標を決める | [se-operations](../../se-operations/SKILL.md) |

## 保守・移行・廃止　既存システムの変更を安全な順番で進める

| 識別名 | 次に必要な成果 | 専門スキル |
|---|---|---|
| evolution.refactoring | 将来の変更を難しくしている構造を、仕様を変えずに直す | [se-evolution](../../se-evolution/SKILL.md) |
| evolution.migration | 旧版との共存、データ移行、更新の順序を決める | [se-evolution](../../se-evolution/SKILL.md) |
| evolution.retirement | 旧環境の停止、データの移管・保存・削除を計画する | [se-evolution](../../se-evolution/SKILL.md) |

## 品質保証・安全・防御　守る条件と、守れていると判断する仕組みを整える

| 識別名 | 次に必要な成果 | 専門スキル |
|---|---|---|
| assurance.quality-policy | 審査方法、品質の指標、継続的な監査を整える | [se-assurance](../../se-assurance/SKILL.md) |
| assurance.security-privacy | 認証・権限・依存関係の防御や、情報の最小化を設計する | [se-assurance](../../se-assurance/SKILL.md) |
| assurance.safety-reliability | 故障や危害を想定し、防止策と許容条件を定める | [se-assurance](../../se-assurance/SKILL.md) |
| assurance.professional | 倫理、説明責任、ライセンス、規制への対応を確認する | [se-assurance](../../se-assurance/SKILL.md) |

## 計画・進め方・協働　誰がいつ何をするか、どの進め方を使うかを決める

| 識別名 | 次に必要な成果 | 専門スキル |
|---|---|---|
| management.planning | 順序、所要時間、担当、進捗を管理する | [se-management](../../se-management/SKILL.md) |
| management.process | レビューや開発手順を運用し、チームの進め方を改善する | [se-management](../../se-management/SKILL.md) |
| management.coordination | 関係者の合意、設計や運用の記録、責任の引き継ぎを整える | [se-management](../../se-management/SKILL.md) |

## 技術投資・調達判断　選択肢の効果と総費用から、やる価値を判断する

| 識別名 | 次に必要な成果 | 専門スキル |
|---|---|---|
| economics.repair-scope | 同じ原因の広がり、品質影響、総費用から修正範囲を選ぶ | [se-economics](../../se-economics/SKILL.md) |
| economics.make-buy | 継続費、依存、移行費も含めて作るか採用するか決める | [se-economics](../../se-economics/SKILL.md) |
| economics.portfolio | 限られた時間や予算をどの改善に振り向けるか比較する | [se-economics](../../se-economics/SKILL.md) |

## 基礎理論・共通手法　他の作業を進める前提となる理論や方法を選ぶ

| 識別名 | 次に必要な成果 | 専門スキル |
|---|---|---|
| foundations.computing | 実行環境、ネットワーク、計算量などの原理を説明・導出する | [se-foundations](../../se-foundations/SKILL.md) |
| foundations.mathematics | 仮定、数式、推定や最適化の方法を選び妥当性を確かめる | [se-foundations](../../se-foundations/SKILL.md) |
| foundations.modeling | 複数用途で使う表現や分析法、厳密な記述法を選ぶ | [se-foundations](../../se-foundations/SKILL.md) |
| foundations.engineering-method | 測定尺度、誤差、比較の一般的な手法を準備する | [se-foundations](../../se-foundations/SKILL.md) |
