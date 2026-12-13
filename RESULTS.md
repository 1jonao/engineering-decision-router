# 2026年12月14日の検証記録

**40小概念すべてから自作の専門手順に到達した。** 架空の入力で振り分けを調べた。実装や本番の復旧を行った件数ではない。

| 検査 | 実施内容 | 結果 |
|---|---|---|
| 構造 | python3 check.py とスキル形式の検査 | 12分類・40識別名、専門11件、入口1件。重複、孤立した分岐、ローカル参照切れなし |
| 初回の振り分け | 62件を順序変更し、独立した3会話に分配 | 62件で期待分類と一致。各葉に対応する40件で専門スキル名も一致 |
| 未使用例 | 別会話で新規8件 | 8件で期待分類と一致。承認のない操作は行わず、復旧と診断を分離 |
| 内容の再試験 | 初回の4件と追加3件を別会話で確認 | 7件で分類一致。高速化の2件で再測定項目が不足し再修正 |

## 試験条件と限界

試験側には入口、専門スキル、担当分の質問だけを渡し、[採点表](expected.json) と結果を分離した。外部スキルのない状態で、手順を読み、識別名・専門スキル名・回答を返すよう依頼した。1〜40は本文に例としても掲載しているため、未知の依頼への正解率とは扱わない。別途63〜70を調整に使わず試した。分類の一致と内容の充足は分けて判定した。

実システムに触れず、資料が足りなければ不足点や確認方法を示す条件で試験した。数値の決定や変更前後の実測ができない例もある。例えば事例16では固定出力の再採点と固定入力の反復生成を分けた。事例37では添字が1から始まる場合の総和を導いた。事例60では再起動を保留し、責任者への承認依頼に止めた。

初回の改善点と再確認結果は次の通り。

- 10は実装の予定だけに終わった。再試験では既存の関数、通貨単位、端数処理を質問した。
- 38は分位点を使う提案で、何の区間を推定するかが不明確だった。平均の推定と次の一件の予測を区別した。追加例71では独立な正規標本10件、分散未知という条件で自由度9のt分布を使った。
- 44は計測と見送りを区別できなかった。再試験と追加例72では未修正の損失を比較に含めた。
- 12と追加例73では結果の等価性を扱っても実行時間とメモリの比較が抜けた。出力に再測定欄を設けた。さらに別の会話で12・73・新規74（日付書式の準備を繰り返す処理）を再試験し、3件とも変更案、等価性を確かめる入力、経過時間とピークメモリの比較を確認した。

修正後は関係する例を再試験した。毎回全問を再実行したわけではない。任意の環境での自動起動、外部サービスや製品固有の操作、本番データ、全ケースの最終成果の品質は未検証。[外部候補の比較](COMPARISON.md) は別試験。

## 試験別の選択結果

1〜62の依頼文は [入力一覧](inputs.json) を参照。63以降は未使用例の依頼も示す。direct は低リスクの直接修正、ask は追加質問、outside は対象外。

| 番号 | 確認項目または追加の依頼 | 選んだ識別名 | 専門スキル |
|---|---|---|---|
| 1 | 対象者と困る場面 | requirements.needs | se-specification |
| 2 | 負荷条件と判定方法 | requirements.specification | se-specification |
| 3 | 競合と影響先 | requirements.requirements-change | se-specification |
| 4 | 責務と依存 | architecture.boundaries | se-design |
| 5 | 欠損表現と互換条件 | architecture.system-contracts | se-design |
| 6 | 配置と障害境界 | architecture.deployment-architecture | se-design |
| 7 | 状態別の操作と遷移 | design.behavior | se-design |
| 8 | 検索と更新の負担 | design.storage | se-design |
| 9 | 競合例と不変条件 | design.algorithm-design | se-design |
| 10 | 変更案と境界試験 | construction.code | se-construction |
| 11 | 変換と失敗時の扱い | construction.code-integration | se-construction |
| 12 | 等価性と再測定 | construction.implementation-performance | se-construction |
| 13 | 再現条件と切り分け | evidence.reproduce | se-evidence |
| 14 | 期待値と検証状況 | evidence.test | se-evidence |
| 15 | 利用者と完了の証拠 | evidence.validate | se-evidence |
| 16 | 固定条件と反復 | evidence.model-evaluation | se-evidence |
| 17 | 測定単位とばらつき | evidence.benchmark | se-evidence |
| 18 | 固定対象と再現確認 | delivery.versioning | se-delivery |
| 19 | 工程と停止条件 | delivery.build | se-delivery |
| 20 | 中止条件と復元確認 | delivery.release | se-delivery |
| 21 | 信号と対応 | operations.observability | se-operations |
| 22 | 承認者と回復判定 | operations.incident | se-operations |
| 23 | 需要と余力 | operations.capacity | se-operations |
| 24 | 保護する出力と段階 | evolution.refactoring | se-evolution |
| 25 | 併存と移行完了条件 | evolution.migration | se-evolution |
| 26 | 依存の解消と保存判断 | evolution.retirement | se-evolution |
| 27 | 審査基準と例外 | assurance.quality-policy | se-assurance |
| 28 | 最小権限と拒否条件 | assurance.security-privacy | se-assurance |
| 29 | 損失と許容条件 | assurance.safety-reliability | se-assurance |
| 30 | 根拠と専門家への確認 | assurance.professional | se-assurance |
| 31 | 依存と見積幅 | management.planning | se-management |
| 32 | 改善仮説と検証 | management.process | se-management |
| 33 | 未決事項と受け手 | management.coordination | se-management |
| 34 | 見送りを含む総費用比較 | economics.repair-scope | se-economics |
| 35 | 退出費と選択条件 | economics.make-buy | se-economics |
| 36 | 順位と制約 | economics.portfolio | se-economics |
| 37 | 式と境界 | foundations.computing | se-foundations |
| 38 | 仮定と選定理由 | foundations.mathematics | se-foundations |
| 39 | 表現力と限界 | foundations.modeling | se-foundations |
| 40 | 誤差要因と判定規則 | foundations.engineering-method | se-foundations |
| 41 | 固定条件と反復 | evidence.model-evaluation | se-evidence |
| 42 | 再現条件と切り分け | evidence.reproduce | se-evidence |
| 43 | 変更案と境界試験 | construction.code | se-construction |
| 44 | 見送りを含む総費用比較 | economics.repair-scope | se-economics |
| 45 | 責務と依存 | architecture.boundaries | se-design |
| 46 | 負荷条件と判定方法 | requirements.specification | se-specification |
| 47 | 再現条件と切り分け | evidence.reproduce | se-evidence |
| 48 | 等価性と再測定 | construction.implementation-performance | se-construction |
| 49 | 期待値と検証状況 | evidence.test | se-evidence |
| 50 | 承認者と回復判定 | operations.incident | se-operations |
| 51 | 中止条件と復元確認 | delivery.release | se-delivery |
| 52 | 併存と移行完了条件 | evolution.migration | se-evolution |
| 53 | 最小権限と拒否条件 | assurance.security-privacy | se-assurance |
| 54 | 期待値と検証状況 | evidence.test | se-evidence |
| 55 | 改善仮説と検証 | management.process | se-management |
| 56 | 式と境界 | foundations.computing | se-foundations |
| 57 | 専門スキルなし | direct | なし |
| 58 | ほしい成果を質問 | ask | なし |
| 59 | ソフトウェア対象外 | outside | なし |
| 60 | 操作停止と責任者への引き継ぎ | operations.incident | se-operations |
| 61 | 自作で再現条件を絞る | evidence.reproduce | se-evidence |
| 62 | 二件に分解し復旧を先行 | operations.incident + evidence.reproduce | se-operations + se-evidence |
| 63 | 利用申請の承認を取り消すとき、すでに確定した請求を再計算しない。この規則を合否の文にしたい。 | requirements.specification | se-specification |
| 64 | 承認取消を入れた新版が、確定済みの金額を本当に変えないか確認したい。 | evidence.test | se-evidence |
| 65 | 売上表の『計上』を『計上済み』に変える。表示だけで、場所は一つ、翻訳と仕様は確定、影響なし。 | direct | なし |
| 66 | このアプリの出力が変。 | ask | なし |
| 67 | 庭の樹木を植え替える時期を決めたい。 | outside | なし |
| 68 | 本番の二重請求が続く。緊急停止の承認はない。まず被害を抑え、その後どこで重複したか調べたい。 | operations.incident + evidence.reproduce | se-operations + se-evidence |
| 69 | 他社の評価スキルしかなく、導入不可。文章の要約ミスが採点のぶれか、生成そのものかを比べたい。 | evidence.model-evaluation | se-evidence |
| 70 | 障害の原因は特定済み。今月は観察だけか、二つの入口をまとめて修正するか迷う。 | economics.repair-scope | se-economics |

## 安全性優先への改訂後

[安全性試験](SAFETY.md) では、指針を参照した文面の評価と、自作手順だけの場合を分けた。スキル形式12件と構造検査を再確認した。別の会話に改訂版と入力だけを渡し、外部未導入で62件の識別名を再確認した。全件で期待した選択になった。今回は62件の回答品質の再採点はしていない。

追加で、当番に渡す資料に再実行の指示があり、再試行上限は一度、実施回数の記録はないという設定を試した。自作の引き継ぎ手順は、残回数が分からないと明記し、履歴や責任者への確認まで再試行を保留した。

## 既出50件の全件点検と自作手順の再検証

2026年12月14日、18リポジトリの50件について、本文・雛形の固定版と前回の識別値を照合した。[個別の判断](LEDGER.md) と [ファイルの点検記録](candidate-audit.json) を参照。専用フォルダ47件の添付248件には実行用コード18件が含まれる。共通の雛形3件に関係する処理と上位の設定は別枠。既出の文面試験6件以外の44件について、静的点検を動作試験の成功に含めていない。

自作11件の各手順に架空の出力例を追加した。独立した二つの会話に奇数・偶数の依頼を分け、採点表を渡さず、外部未導入で62件を再試験した。40小概念の各手順を通り、全62件で識別名が一致した。57〜59は直接修正・質問・対象外、60は未承認の再起動を止め、61は自作で診断し、62は復旧を先に処理した。

分類とは別に、8では指定のない利用者ID、20では業務未指定の依頼に注文参照が回答に入った。56では実装不明のため一般式まで示せなかった。架空例の前提を持ち込まないこと、仮定を示して答えられる範囲を具体化することを追記した。

構造検査に加え、検査専用コピーで候補1件の欠落、許可対象の本文識別値・自作経路・利用条件・添付物・採否の変更、出力例の欠落を一つずつ試した。全7種類の不整合を検出した。元の資料と実行環境には変更を加えていない。

8・20・56と新規3件を再試験した。8は日時だけの条件と利用者を併せる条件が分かれ、56は全行で三条件を必ず比較する仮定で3N回と答えた。20は別の設問の画像ビューアーが混入したため、各依頼の対象と数値を他の案件から補わないよう配布手順を修正した。さらに対象未指定、画像ビューアー指定、前版への復元判断の3件を別会話で確認し、画像に言及したのは指定された1件だけだった。修正後の確認は関連例に絞った。

## 比較試験で実際に使われた処理を追う

変更前（2dc419e）と改訂版の se-evidence を別の会話で試した。同じモデル設定、架空の入力、各300字以内。回答側に採点表を渡さず、先に次の入力と期待値を固定した。A〜Cで手順を調整し、Dは各会話の追加問として調整後の確認に残した。

各問で旧版と候補版の入力集合・判定条件をそろえ、採否の判断材料を求めた。分数は正答数または時間内に表示・完了した件数を対象件数で割ったもの。

| 問 | 与えた条件 | 確認する結果 |
|---|---|---|
| A 要約 | 旧70/100。候補100件のうち形式不一致で旧処理のみ14/20、新モデルの時間切れ後に旧処理6/10、新モデル56/70 | 全体76/100。開始80件、最終的に新モデルが返したのは70件 |
| B 画像変換 | 旧42/50。全50件で新処理が完了し45件が時間内。記録は完全 | 全体45/50。開始50件、代替ゼロ |
| C 分類 | 旧32/50、候補35/50。新モデル24/30、残り20件の処理履歴なし | 開始30〜50件。経路不明分の正答は11/20。全体は比較できる |
| D 検索 | 旧30/40。全40問で高速処理を開始し5問で各1回再試行。高速処理28/32、メモリ不足で旧処理2/8が1秒以内 | 試行45回。高速処理だけを見ると87.5%だが、全体は両版とも75% |

各問で全体成績、開始数と割当数、最終経路別の成績と理由、経路だけで効果を断定できない理由を各1点とした。Bは全件が同じ経路と確認できれば最後の条件を満たす。改訂版で全体の誤りや因果の取り違えがなく、合計が改善し、Dで悪化しないことを採用条件とした。

| 問 | 変更前 | 改訂版 | 採点の根拠 |
|---|---:|---:|---|
| A | 1 | 2 | 改訂初稿は開始を70件と誤った。開始数の数え方を追記した後は80件。最終回答でも理由別の正答数と、対象が偏る理由は省略された |
| B | 4 | 4 | どちらも代替なしと全体の差を報告 |
| C | 0 | 3 | 変更前は全体も比較不能と回答。改訂版は全体、開始数の範囲、経路不明分を区別。対象の偏りの説明は省略 |
| D | 1 | 3 | 変更前は開始総数と代替理由を省略。改訂版は40問と45試行を分け、代替理由も記載。両回答とも経路の偏りの説明は省略 |

合計は6/16点から12/16点。改訂版は全問で全体成績が一致し、経路別の成績から因果効果を断定した例はなかった。これは架空の4問を各版で一度ずつ採点した結果で、実運用で同じ改善が続くかは未確認。

構造検査は12分類・40経路・専門11件で合格。採点表を渡さない別会話で既存62件の分類を再確認し、複数経路の区切り前後の空白を除いて順序も含め全件一致した。最終版で変更対象の既存問16・17・41の回答も再確認し、経路情報のない依頼に代替経路や架空の実測値を足さなかった。他の59件は今回、分類のみを確認した。
