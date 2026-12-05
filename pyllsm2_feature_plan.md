# pyllsm2 特徴量を NNSVS に追加するプラン (案)

調査日: 2026-12-05。計測は `nit-song070` の 1 曲 (先頭 10 s, 48 kHz, harvest F0, hop 5 ms) のみ。

## 前提 (調査で分かったこと)

- layer-0 = 調波 + 雑音モデル (F0, 調波振幅/位相, 雑音 PSD, 雑音の時間包絡)。layer-1 = 音源フィルタ (Rd: LF 声門モデル, VTMAGN: 声道振幅, VSPHSE: 音源位相)。
- 48 kHz / 5 ms hop で分析・layer-1 変換・合成すべて動作。frame i の中心 = i·240 sample で WORLD と一致。
- pyllsm2 の `Coder` は壊れている (空配列 / 異常振幅) ので使わない。符号化は numpy で実装する。
- 雑音モデル (psd, edc, eenv, psdres) は pyllsm2 の通常 API に無く、`pyllsm2.raw` (cffi) 経由でのみ読み書き可能。
- `analyze()` は渡した f0 配列を in-place で書き換える (f0_refine) → copy を渡す。`maxnhar` 既定 100 は不足 → 400 程度に。

## 特徴量の全候補

| 特徴量                          | layer  | 次元/frame            | 固定次元化                 | 無声区間                  | 再合成に必要            | 備考                                      |
| ------------------------------- | ------ | --------------------- | -------------------------- | ------------------------- | ----------------------- | ----------------------------------------- |
| lf0                             | 0      | 1                     | log + 連続化               | 補間                      | 必須                    | WORLD と同じ                              |
| vuv                             | 0      | 1                     | f0>0                       | -                         | 必須                    | WORLD と同じ                              |
| vib                             | 派生   | 1 / 3                 | WORLD と同じ               | -                         | 任意                    | そのまま流用                              |
| 調波振幅 (HM ampl)              | 0      | 可変 (≤ fnyq/f0)      | 包絡化 → mcep 等           | 有声のみ                  | layer-0 経路なら必須    | VT + Rd と冗長                            |
| 調波位相 (HM phse)              | 0      | 可変                  | RPS sin/cos 等             | 有声のみ                  | layer-0 経路なら必須    | 予測困難。再構成が妥当                    |
| 雑音 PSD                        | 0      | 256 固定 (dB)         | mcep 24–39 次              | 全 frame で定義           | 必須                    | 無声子音・息の唯一のスペクトル情報        |
| PSDRES                          | 0      | 256 固定              | 低次 mcep                  | 全 frame                  | 任意                    | 除くと MCD +0.08 dB                       |
| edc                             | 0      | 4 固定                | log                        | 全 frame                  | 任意                    | PSD 正規化でほぼ相殺                      |
| eenv (雑音の時間包絡)           | 0      | 4ch × 4 × (振幅,位相) | 深さ 16 + 相対位相 sin/cos | 有声のみ                  | 任意                    | 息っぽさ/がなりに効く可能性。MCD に出ない |
| **Rd**                          | 1      | 1                     | そのまま (0.02–3.0)        | 補間・平滑化済み          | 必須                    | 声質 (張り ↔ 息) を 1 次元で表す          |
| **VTMAGN**                      | 1      | nfft/2+1 固定 (dB)    | mcep 59 次 (α=0.554)       | 有声のみ → 次元ごとに補間 | 必須                    | 声門・唇を除いた滑らかな包絡              |
| VSPHSE                          | 1      | 可変                  | RPS sin/cos 等             | 有声のみ                  | LF(Rd, f0) から再構成可 | 分析値と再構成値の差は MCD 0.02 dB 程度   |
| LF/GFM パラメータ (Fa,Rk,Rg,Ee) | 1 派生 | 4                     | そのまま                   | 補間                      | 任意                    | Rd から導出のみ (独立推定器なし)          |
| PbP 合成フラグ                  | 1      | 1                     | flag                       | -                         | 任意                    | 合成時の効果用                            |
| 全調波包絡 H = VT·LF(Rd)·lip    | 派生   | 固定                  | mcep                       | 有声のみ                  | VT の代替               | Rd 誤差に強い (案 B)                      |
| Coder ベクトル                  | 派生   | 3 + spec + bap        | -                          | -                         | 代替                    | 位相・eenv 欠落、pyllsm2 実装が壊れている |
| BAP 相当 (帯域非周期性)         | 派生   | 5–25                  | 帯域平均                   | 補間                      | 任意                    | Wavehax の条件付け用                      |
| x_ap / harmonic PSD             | 0/派生 | 波形 / 可変           | -                          | -                         | 不要                    | 分析の副産物・診断用                      |

## 採用予定 (MVP): 4 stream, WORLD と同じ並び

既存の multistream モデル・GV・F0 処理をそのまま使うため、WORLD の `[mgc, lf0, vuv, bap]` と同じ位置に置く。

| #   | stream | 内容                                                 | 次元    | 動的特徴 |
| --- | ------ | ---------------------------------------------------- | ------- | -------- |
| 0   | `vtmc` | VTMAGN (layer-1, nfft 2048) → mcep 59 次, 無声は補間 | 60      | なし     |
| 1   | `lf0`  | refine 後の F0 の log, 連続化                        | 1       | なし     |
| 2   | `vuv`  | f0 > 0                                               | 1       | なし     |
| 3   | `src`  | Rd (1) + 雑音 PSD (layer-0) → mcep 39 次 (40)        | 41      | なし     |
|     |        | 合計 (out_lf0_idx = 60)                              | **103** |          |

- 予測しないもの (合成時に再構成): VSPHSE (LF モデルの位相から), 声道位相 (最小位相), 調波振幅/位相 (`use_l1=1` で layer-1 → layer-0)。edc/eenv は既定値、PSDRES なし。
- 再合成品質 (有声 MCD, 低いほど良い): layer-0 1.85 / layer-1 2.05 / WORLD 2.07 / **MVP 符号化 2.37**。
- 第 2 段階候補: eenv, PSDRES, 案 B (全調波包絡 H を予測し VT を導出)。

## 実装箇所 (melf0 の前例に倣い `feature_type: llsm` を新設)

- 新規 `nnsvs/llsm.py`: 分析・符号化/復号・合成・raw ffi での雑音モデル読み書き。pyllsm2 は変更しない。
- `data/data_source.py` (`LLSMAcousticSource`), `bin/prepare_features.py`, `bin/prepare_voc_features.py`, `gen.py` (後処理・`vocoder_type="llsm"`), `svs.py`, `bin/synthesis.py`, `bin/anasyn.py`, `train_util.py` (stream 数ではなく feature_type で分岐), `util.py`
- conf: `prepare_features/acoustic/nnsvs_contrib_llsm_48k.yaml`, `train_acoustic/model/acoustic_nnsvs_llsm_test.yaml`, `synthesis/llsm_gv.yaml`
- recipe: `recipes/nit-song070/test-48k-llsm/`, `_common/spsvs/*.sh` の feature_type 判定
- 後回し: Wavehax の llsm 条件付け (`utils/nnsvs2wavehax.py`), 学習型 postfilter 対応

## 検証

1. 分析 → 合成の往復を 31 曲で計測 (WORLD / layer-0 / layer-1 / MVP 符号化)。log-mel 距離, MCD, F0 RMSE, V/UV 誤差, 長さ一致, 実時間比。
2. `test-48k-llsm` recipe の stage 0–6 (小モデル) が NaN なく学習・合成できること。
3. pytest (`tests/test_llsm.py`) + ruff / ty。

## user の決定 (2026-12-05)

- pyllsm2 は optional 依存。将来 GPL を許容して配布する場合は、通常の nnsvs ではなく別プロジェクト (例: nnsvs-with-llsm2) として公開する。
- Rd / VT: 案 B (全調波包絡 H と Rd を予測し、VT を導出)。
- eenv / PSDRES: 含める。f0_refine: ON。設定値: AI に一任。
- **位相は予測する** (LLSM に切り替える最大の理由)。LF モデルからの再構成は baseline 扱い。
- pyllsm2 の `Coder` は壊れているが修正しない (無視して numpy で符号化を実装)。
- 雑音モデルのアクセス方法 (raw ffi / pyllsm2 に property 追加) は比較の上で決定。
- → 上記を反映した v2 特徴量セットを調査・実測中 (`.temp/llsm_v2/`)。

## 要判断事項 (初版)

1. ライセンス: pyllsm2 / libllsm2 は GPL-3 (特許出願中の記載あり)。NNSVS は MIT → pyllsm2 を optional 依存にしてよいか。
2. 雑音モデルへのアクセス: nnsvs 側で raw ffi (pyllsm2 無変更) か、pyllsm2 に `psd` 等の property を追加するか。
3. Rd と VT の結合: Rd を誤ると傾斜が変わる (Rd 固定で MCD 3.22)。案 A (VT を直接予測) と案 B (H を予測) のどちらから始めるか。
4. eenv / PSDRES を MVP に含めるか (MCD には出ないが聴感未検証)。
5. f0_refine: ON (refine 後の F0 を学習) / OFF (harvest と同一)。
6. 設定値: nfft 2048 / 4096, mcep 次数 (VT 59, PSD 24/39), maxnhar ≥ 400。
7. pyllsm2 の壊れた `Coder` を直すか (MVP では不要)。

## v2 プラン (user 決定を反映, 31 曲で実測, 2026-12-05)

試作・結果: `.temp/llsm_v2/` (`res_*/*.json`, `aggregate_out.md`, 試聴用 `wav_out/*.wav`)。

### stream 構成 (WORLD 互換の 4 stream, 計 213 次元, out_lf0_idx = 60)

| #   | stream    | 内容                                                         | 次元 | 無声区間       | 動的特徴 |
| --- | --------- | ------------------------------------------------------------ | ---- | -------------- | -------- |
| 0   | `hmc`     | 全調波包絡 H (dB) → mcep 59 次 (α=0.554)。GV 対象            | 60   | mcep で補間    | 可       |
| 1   | `lf0`     | refine 後 F0 の log                                          | 1    | 補間           | 可       |
| 2   | `vuv`     | refine 後 F0 > 0                                             | 1    | -              | なし     |
| 3   | `src`     | 下記 5 種の連結                                              | 151  | 部分ごと       | なし     |
|     | ↳ rd      | Rd                                                           | 1    | libllsm2 が補間 |          |
|     | ↳ phase   | RPS 後 VSPHSE の cos/sin, 第 2–32 倍音 (33 倍音以上は LF 位相) | 62   | cos/sin で補間 |          |
|     | ↳ psd     | 雑音 PSD → mcep 39 次                                        | 40   | 全 frame 定義  |          |
|     | ↳ psdres  | PSD 残差 → mcep 15 次 (復号時 +1.63 dB)                      | 16   | 全 frame 定義  |          |
|     | ↳ eenv    | 雑音時間包絡 (ampl/edc)·e^{iφ}, 4ch × 4 倍音の Re/Im         | 32   | Re/Im で補間   |          |

- 案 B: VT = H − LF(Rd) − lip で復号。Rd を定数にしても調波振幅誤差 0.006 dB 以下 → 振幅は Rd に依存しない。
- 位相予測: 表現 6 種を比較し RPS 後の倍音別 cos/sin が最良 (調波成分 SNR 46 dB, 25 ms 平滑化後も 24.7 dB。LF 再構成は 0.3 dB, 1 kHz 以上は乱数と同等)。
- 雑音モデル: edc は 1 に固定し深さを eenv に含める (分析値の edc より良い)。

### 再合成品質 (31 曲, STFT log-mel L1, 低いほど良い)

| 条件                  | log-mel L1 | 調波成分 SNR (位相) |
| --------------------- | ---------- | ------------------- |
| WORLD (符号化なし)    | 0.539      | -                   |
| WORLD (mgc60 + bap5)  | 0.553      | -                   |
| LLSM layer-0          | 0.342      | -                   |
| LLSM layer-1          | 0.442      | 基準                |
| **v2 (全符号化)**     | **0.504**  | **32.5 dB**         |
| v2, LF 位相           | 0.504      | 0.3 dB              |
| v2, H mcep 79 次      | 0.489      | 35.2 dB             |

符号化 → 復号 → 再符号化は PSD の 0.17 dB を除き一致。処理時間: 分析 0.23 s/s (WORLD 0.13), 合成 0.14 s/s (G(h, Rd) 表で 0.03 以下に短縮見込み)。

### 雑音モデルへのアクセス: 案 B (pyllsm2 に property 追加) を推奨

C 変更なし・pure Python 60–80 行 (`noise_props_sketch.py`)。getter はコピーで返し setter はコピーで書くため use-after-free は再発しない。nchannel は変更不可。

### リスク

1. 位相を NN が学習できるかは未検証 (平滑化・雑音での代理評価のみ)。学習と試聴が必要。
2. stream 3 に性質の異なる値が混在。高 F0 で使われない位相次元は分散がほぼ 0 → scaler の std を下限 clamp。
3. PSDRES はほぼランダムで、予測すると平均 (≒ PSDRES なし) になりやすい。eenv は 2ch × 2 倍音 (8 次元) に縮小できる可能性。
4. 固定倍音数 K=32 は F0 で周波数範囲が変わる (100 Hz で 3.2 kHz まで)。低い声は K=48–64 を検討。
5. 位相予測の (cos, sin) の大きさが小さい frame は atan2 が不定 → LF 位相か前 frame で代替。
6. 楽譜由来の V/UV・F0 補正は `analyze` の前に行う必要がある。

## v2 確定事項 (user 承認, 2026-12-05)

- 位相は常に第 2–64 倍音 (cos/sin 126 次元, 65 倍音以上は LF 位相)。→ `src` 215 次元, 合計 277 次元。
- 雑音モデル: 案 B (pyllsm2 に property 追加, pure Python)。
- 位相は試聴ではなく指標で評価する (下記)。
- 他は v2 プランどおり。

### PSDRES とは

`layer0.c` の分析で、雑音成分の対数パワースペクトル (frame ごとの実測) を Kalman smoother で時間方向に平滑化し、平滑化後を `psd`、実測との差を `PSDRES` として保存する。合成時は `psd + PSDRES` を目標にする。アップサンプリングではなく「滑らかな包絡からの frame ごとのずれ」。ずれの大部分は雑音のピリオドグラムが本質的に持つ推定ばらつき (カイ二乗分布, `LOGCHI2VAR`) で、楽譜からは予測できない。予測可能なのは破裂音の立ち上がり等の急変部分のみ。

### 位相の評価指標 (学習時 eval と単体スクリプトの両方で出す)

| 指標                          | 内容                                                                                   |
| ----------------------------- | -------------------------------------------------------------------------------------- |
| 調波成分 SNR                  | 振幅を正解に揃え位相だけ差し替えた調波成分波形の SNR (位相のみの誤差を測る)           |
| 帯域別 位相距離               | 倍音ごとの 1−cos(Δψ) を振幅で重み付けし帯域 (0–1/1–2/2–4/4–8/8–16 kHz) ごとに平均        |
| 帯域別 包絡相関               | 帯域通過した調波成分の Hilbert 包絡の相関 (声門パルス形状の再現度)                     |
| 群遅延距離                    | 倍音間の位相差 (ψ_{k+1}−ψ_k) の circular 距離                                          |
| frame 間 circular variance    | 予測位相の時間的な滑らかさ (正解と比較して過平滑化・ジッタを検出)                       |
| LF 位相との比較               | 同じ指標で LF 再構成位相を baseline として併記し、上回っているかを判定                 |

### 追加決定 (2026-12-05)

- PSDRES は点誤差ではなく「元データのようにばらつくか」で評価する: 帯域別分散比 (GV 的), 値分布の距離 (Wasserstein), 時間自己相関, 変調スペクトル距離, 周波数間相関行列の距離。平均値 (分散 0) を baseline として併記。
- layer-0 / layer-1 を (圧縮せず) 直接学習する実験は v2 実装後に行う (承認済み)。
