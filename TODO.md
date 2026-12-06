# NNSVS TODOs

Claude Code でやりたいこと

---

Written by human ↓ (Not allowed to edit)

---

## Todo (事前準備): hooks/skills の整備 (完了次第この行は消します)

- [x] ubuntu に cuda をセットアップして下さい。
- [x] hook: Python 作成・編集時は ruff での lint & format (fixall) を自動実行
- [x] hook: Markdown 作成・編集時は Prettier での format を自動実行
- [x] skill: `python-check` Python のタスク完了時は `ruff check` `ty <project>` `pytest` を実行しして、警告とエラーをすべて解決する。

## Todo: Wavehax の整備

- [Wavehax](https://github.com/chomeyama/wavehax) とは、高品質なニューラルボコーダーです。
- [x] Wavehax を Python 3.15 で動作させてください。
- [x] Ruff, ty, pytest を使ってソースコードをチェックして、警告とエラーをすべて解決してください。
- [ ] その後、Windows でも動作するようにしてください。(テストは Windows で pass。vocoder recipe は未実施)

## Todo: pyllsm2 の整備

- [pyllsm2](https://github.com/yjzxkxdn/Python-Wrapper-for-Llsm2-Vocoder) とは、[libllsm2](https://github.com/Sleepwalking/libllsm2) という音声分析・合成ライブラリの Python wrapper です。
- [x] pyllsm2 を Python 3.15 で動作させてください。
- [x] Ruff, ty, pytest を使ってソースコードをチェックして、警告とエラーをすべて解決してください。
- [x] Windows でも動作するようにしてください。(MSVC で build、テスト 57 件 pass)

## Todo: NNSVS の整備

- [NNSVS](https://github.com/nnsvs/nnsvs) とは、ニューラルネットワーク音声合成のライブラリです。
- [x] Wavehax Vocoder 対応済みのフォーク (https://github.com/taroushirani/nnsvs/tree/wavehax-support) から作業を始めます。
- [x] NNSVS を Python 3.15 で動作させてください。ただし、機能は変えず、変更は最小限にすること。
- [x] Ruff, ty, pytest を使ってソースコードをチェックして、警告とエラーをすべて解決してください。
- [x] その後、少量のデータで訓練と合成のテストを行ってください。
- [x] その後、Windows 環境でも環境でも訓練と推論を行えるようにしてください。(test-48k-world を Windows の GPU で stage 0-6 完走)

## Todo: NNSVS の機能追加

- [x] acoustic モデルにおいて、[PyWorld](https://github.com/JeremyCCHsu/Python-Wrapper-for-World-Vocoder) 特徴量の代わりに [pyllsm2](https://github.com/yjzxkxdn/Python-Wrapper-for-Llsm2-Vocoder) の特徴量を使用して、訓練と合成を行えるようにしてください。
  - [ ] その際、高品質な合成を行うために、libllsm2 の長所である layer-0, layer-1 の機能を有効活用してください。(layer-1 の特徴量での学習を実装済みで本格学習中。layer-0/1 の直接学習は後日実験)
- [x] Ruff, ty, pytest を使ってソースコードをチェックして、警告とエラーをすべて解決してください。
- [x] その後、少量のデータで訓練と合成のテストを行ってください。(test-48k-llsm stage 0-6 完走)
- [ ] その後、Windows 環境でも環境でも訓練と推論を行えるようにしてください。(テストは Windows で pass。llsm recipe は未実施)

## Todo: ParallelWaveGAN の整備

- [ ] PR#1 のコンフリクトを解消してマージして、behind しているのを追いつかせてください。
- [ ] ParallelWaveGAN を Python 3.15 で動作させてください。
- [ ] Ruff, ty, pytest を使ってソースコードをチェックして、警告とエラーをすべて解決してください。
- [ ] Windows でも動作するようにしてください。(MSVC で build、テスト 57 件 pass)

## Todo: enunu_training_kit の整備

- Note: NNSVS やニューラルボコーダーのライブラリは、同じプロジェクト内のローカルファイルを使うこと。
- Info: native nnsvs と異なり、曲名を指定しないので任意の singing database でレシピ実行できます。ただし、model 構造 (layer数等) や optimizer が異なっていて適切でない部分があります。
- [ ] enunu_training_kit を Python 3.15 で動作させてください。ただし、機能は変えず、変更は最小限にすること。
- [ ] Ruff, ty, pytest を使ってソースコードをチェックして、警告とエラーをすべて解決してください。

## Todo: kuresampler の整備

- Note: NNSVS やニューラルボコーダーのライブラリは、同じプロジェクト内のローカルファイルを使うこと。
- [ ] kuresampler を Python 3.15 で動作させてください。ただし、機能は変えず、変更は最小限にすること。
- [ ] Ruff, ty, pytest を使ってソースコードをチェックして、警告とエラーをすべて解決してください。

## AdamCScheduleFreePlusPaper

- [ScheduleFree+](https://github.com/facebookresearch/schedule_free/blob/main/schedulefree/adamc_schedulefree_plus_paper.py) (AdamCScheduleFreePlusPaper) を NNSVS / Wavehax で使えるようにしてください。
- nnsvs の nucleus_timing モデルを通常の Adam と、AdamWScheduleFreeと、RAdamScheduleFree と、Schedulefree+ (AdamCScheduleFreePlusPaper) で学習してみて、効率や精度を比較してください。namine_ritsu Normal データセットを用いてください。

## PyUtauCli, PyRwu

- kuresampler が依存しているライブラリです。
- [ ] Python 3.15 で動作させてください。ただし、機能は変えず、変更は最小限にすること。
- [ ] Ruff, ty, pytest を使ってソースコードをチェックして、警告とエラーをすべて解決してください。

---

Written by AI agents ↓ (Allowed to edit if you need): TODO の進捗状況を、完了/未完了をチェックリスト形式で箇条書きで簡潔に記載してください。

---

## ユーザー判断依頼事項

1. **PSDRES の生成方式** (dev-48k-llsm の PSDRES は分散比 0.08–0.13 で平らすぎる)
   - (a) GV/MS postfilter で予測後に変動を足す
   - (b) 帯域ごとの std と AR 係数を予測してサンプリング (推奨)
   - (c) MDN にしてサンプリング
2. **kuresampler の依存**: utaupy / send2trash / colored-traceback / PyRwu / PyWavTool / PyUtauCli / usfgan をルート環境に入れるか (usfgan は setup.py が distutils/pip を使い要修正。utaupy / PyRwu / PyUtauCli は導入済み)
3. **enunu_training_kit**
   - 既定 vocoder config `etk_hn_usfgan_sr48k_schedulefree.yaml` の `resume: 143471` を消すか (新規ユーザーの stage 11 が学習せず終了する)
   - 依存 (natsort, pydub, audioop-lts, HN-UnifiedSourceFilterGAN) をルート環境に入れるか
   - requirements.txt の参照先 `@enunu-python312` fork をどうするか (push / 参照先変更)
   - fork の float32 出力 (1e826e1) を local nnsvs に移植するか
4. **ParallelWaveGAN**: kan-bayashi master の 37 commit (black 適用等) を取り込むか
5. **PyRwu / PyUtauCli**: 各 `CHANGES.md` の要確認 7 件ずつ
6. **namine_ritsu で nucleus_timing を本採用するか** (optimizer 比較で CV 母音 MAE 22.5 → 17.6–17.9 ms。母音始まりノートは悪化)
7. **次の実験の着手指示** (承認済み・順番待ち): 前後関係の調整モデル、layer-0/1 直接学習、K=64 vs 128、neural vocoder の llsm 対応

8. **PWG の HiFiGAN-D norm**: upstream #409 の修正で、これまで効いていなかった weight/spectral norm が discriminator に掛かるようになった (hifiganD / diffsinger_compat config、出力差 最大 3e-3)。merge 前に学習した D の checkpoint を `--resume` すると optimizer state で ValueError。(a) upstream どおり (推奨) (b) 旧挙動に戻す (c) nnsvs の config で norm を false → **user 決定: (a)** (2026-12-06、対応不要)
   - 補足: PWG 内の symlink が実体化した .py 2 件を ruff/ty から除外。root から ty を流す場合は `--exclude` が必要

- PR#1 (oatsu-gh/nnsvs enunu-python312 → wavehax-dev) 取り込み済み (nnsvs af525ab..479139f、一覧 `.temp/pr1_port.md`)。a8cbe33 (num_vocab +1) は不採用 (end は排他的で現コードが正しい、誤りは etk config)。float32 出力は `synthesis.float_on_clip` (既定 false)
  - user 作業: `git push -u oatsu dev` → PR#1 の base を dev に変更 → `git push oatsu --delete wavehax-dev`

- Early Stopping (nnsvs 73d5b82): `train.early_stopping` (patience 150 / restore_best)。`myconfig_earlystop.yaml` (myconfig を継承) を timing 3 モデルに追加、dev-48k-llsm と run_nucleus_timing.sh を切替。ritsu で latest = best_loss を確認。DDP は未検証
  - user 判断: test-48k-llsm (`*_train: test`) も earlystop にするか

- wavehax の llsm2 対応 (nnsvs 71bfbc9): nnsvs2wavehax / prepare_voc_features / gen / svs を llsm 対応、config `nnsvs_llsm_sr48k` 等、合成 `llsm_gv_wavehax`。推論 f0 の無声区間を 0 に (既存 wavehax の出力が変わる)。test-48k-llsm で stage 9/14/6/99 通過 (CPU)
  - [ ] dev-48k-llsm で llsm wavehax の本学習 (PSDRES 再学習と一緒に夜間)
  - kuresampler / llsm2 (pyllsm2 vendor cherry-pick、L2R 移植) は user と方針議論中

**user 回答 (2026-12-06):** 1 → (b) 実装中。2 → utaupy / PyRwu / PyWavTool / PyUtauCli / HN-uSFGAN は local editable、他は通常 install (作業中)。3 → resume 削除・依存追加 (作業中)、requirements と float32 は保留 (当面 local ライブラリ使用)。4 → 取り込み (作業中)。5 → 保留 (kuresampler のエンジンベース変更を検討中)。6 → 結果を説明済み。7 → 前後関係調整モデルのみ着手 (作業中、V-only 悪化の調査も)。追加: nucleus_timing は Adam で進める。MDN の代わりに Laplace 回帰 / L1 回帰を同条件で比較 (承認済み、前後関係モデルの後)

---

## TODOs

- [x] ルートに `pyproject.toml` (Python 3.15, dev: ruff / ty / pytest) を作成し `uv sync` 済み (2026-12-05)
- [ ] 各ライブラリ (wavehax, pyllsm2, nnsvs) を Python 3.15 対応後、ルートに editable 依存として追加する
- [x] hook: `.claude/settings.json` + `.claude/hooks/format_file.sh` (_.py → ruff fix/format, _.md → prettier) (2026-12-05)
- [x] skill: `.claude/skills/python-check/SKILL.md` (2026-12-05)
- [x] CUDA: WSL ドライバ (CUDA 13.5) + torch 2.15.0+cu134 (cuDNN 9.26) で GPU 動作確認済み。toolkit (nvcc) は未導入 (sudo 不可, 現状不要) (2026-12-05)
- [x] `nnsvs/pyproject.toml` に `[tool.ruff]` (global を extend, line-length 88, double quote) を追加 (2026-12-05)

### Wavehax (branch: dev)

- [x] ルート環境に editable 追加。pyworld (git), h5py (nightly), setuptools<81 を `pyproject.toml` で解決。C 拡張は `. tools/env.sh` (zig cc) で build
- [x] `tests/wavehax/` (generator/discriminator forward, CLI pipeline e2e) が Python 3.15 + GPU で pass
- [x] ruff / ty の警告解消 (c22bc2b)。既知の既存バグ: `modules/stft.py` の `griffin_lim` は呼ぶと失敗 (未使用), `train.py` は空 DataLoader で NameError
- [ ] Windows 対応 (user 指示で skip)

### pyllsm2 (branch: dev)

- [x] ルート環境に editable 追加。C 側プロトタイプ欠如 (clang/GCC14+ で build 失敗) と setter の use-after-free を修正 (8112d26)
- [x] tests: 53 passed (praat-parselmouth も zig で build して dev 依存に追加)
- [x] ruff / ty: 0 件 (168e78e)。requires-python を >=3.12 に変更 (type 文を使用)
- [ ] Windows 対応 (user 指示で skip)

### 再開時の共通メモ

- 一時ファイル (ログ、作業用スクリプト) は `.temp/` に置く (user 指示)。commit helper: `.temp/gcommit.sh <repo> <msg>`
- 各ライブラリは `dev` branch で作業し commit する (git user 未設定のため `GIT_AUTHOR_*`/`GIT_COMMITTER_*` 環境変数で oatsu を指定)
- C 拡張の build 前に `. tools/env.sh` (zig cc wrapper: `tools/zig_cc/`)。system に gcc なし、sudo 不可
- uv はルートで実行 (サブフォルダで `uv run` すると別 project 扱い)。`uv add` は `--no-workspace --editable`
- sandbox: `~/.cache` は書き込み可。CUDA は sandbox 内から見えない。GPU / multiprocessing が必要なものは `excludedCommands` (`uv run pytest tests/wavehax/test_pipeline.py`, `uv run wavehax-*`, `uv run nnsvs-*`) と完全一致させて実行
- 3.15 wheel なし: h5py (nightly index), pyworld (git), pysptk (sdist build), praat-parselmouth / nnmnkwii / pysinsy (未検証, nnsvs で必要)
- pyllsm2 の setup.py 等を変更すると `uv run` が再 build する → 常に `. tools/env.sh` してから uv を使う
- nnsvs: ルート環境に `nnsvs[dev]` + ParallelWaveGAN (nnsvs fork, git) を追加済み。nnmnkwii / pysinsy は zig で build (cc wrapper で C への -std=c++ を除去)
- nnsvs の小規模学習データ: `recipes/nit-song070/test-48k-world/downloads/` に HTS-demo_NIT-SONG070-F001 展開済み (https で取得)
- nnsvs: tests 441 件中 pass (test_mdn は CPU でのみ seed 依存で失敗、GPU では pass。test_svs は network 要)
- nnsvs: nit-song070 test recipe の stage 0-6 (WORLD 合成) 完走。config の `acoustic_test` は存在しないため `--acoustic-model acoustic_nnsvs_world_test` を指定
- nnsvs: schedulefree 対応を oatsu-gh/nnsvs@enunu-python312 から移植 (59f494d)。RAdamScheduleFree で学習確認済み
- [x] nnsvs: wavehax vocoder の学習・合成・pack・SPSVS API を確認。`RUNNING_TEST_RECIPES=1 --vocoder-model nnsvs_world_wavehax_sr48k`、合成は `--synthesis world_gv_wavehax`。upstream wavehax の `checkpoints/` 配置に対応 (2adeefe)
- [x] nnsvs lint: D 系は無視 (1f523ba, user 指示「ANN は実施、D は任意」)。ruff / ty 0 件 (2adeefe)。抑制は理由付きで約 190 箇所 (pyworld 型なし等)
- [x] ty: ルート `pyproject.toml` の `[tool.ty.environment] root` で各 project を source root に指定 (`./wavehax` dir による shadowing 回避)
- [x] tests: GPU で 448 passed (nnsvs/tests + tests/, neutrino 2 件は除外)
- nnsvs 既知の既存バグ (未修正, lint 中に発見): `MultistreamPostFilter.forward` の 5 stream 分岐で `vib` 未定義 / usfgan HnUSFGAN generator の既定 `conv_blocks` (正: `conv_layers`) / usfgan `ResidualBlocks.forward` が skips を捨てる / `MultistreamConv2dPostFilter` に `inference` なし / diffsinger `PitchExtractorWrapper.forward` が存在しない `self.pitch_extractor` を参照 / pe.py `ConvBlock` の `norm="ln"` 分岐に到達不能 / `bin/gen_static_features.py` が `mdn_get_most_probable_sigma_and_mu` を引数 1 個で呼ぶ / FFConvLSTM 系が `bidirectional=True` 固定 / `pad_inference` が割り切れる長さでも余分に pad / `bin/generate.py` が存在しない `NpyFileSource` を import / `bin/prepare_static_features.py` が `get_world_stream_info` の戻り値を 2 つに unpack / `bin/train_postfilter.py` の `load_vocoder` 呼び出し引数不足 (pretrained vocoder 指定時に失敗)・adversarial loss mask が `D_real_` を参照 / `gen.force_clip_input_features` が nnsvs の MinMaxScaler を判定できず SPSVS で clip されない / `svs.py` の `assert model_dir / "config.yaml"` が常に真 / DDP 時に `has_residual_lf0_prediction` 等が AttributeError / `check_resf0_config` の logger 書式誤り / `utils/sv56_inplace.py` の librosa.resample 位置引数 (修正済み)
- [x] 既知の既存バグ修正 (cd038ae)。GPU で全テスト pass、recipe 再実行 OK。SPSVS の入力 clip は有効化 (user 指示: 正常動作優先)。uSFGAN ResidualBlocks / pe.py ConvBlock は原典と同一のため未変更。他の recipe の欠落 config は配布者の個人ファイルとして無視
- [ ] pyllsm2 特徴量: user 決定を `pyllsm2_feature_plan.md` に記録 (案 B, eenv/PSDRES あり, f0_refine ON, 位相予測, Coder は壊れているが無視)。v2 実装完了: pyllsm2 雑音モデル property (92f3e90), nnsvs `feature_type: llsm` (8d13021)。GPU テスト 579 passed、test-48k-llsm recipe stage 0-6 完走、`utils/eval_llsm_phase.py` で位相・PSDRES 指標を出力。test 用小モデルでは位相は LF baseline 未満・PSDRES 分散比 0.001 (想定どおり平均に寄る) → 次: 本格学習で評価、PSDRES の生成方式 (a/b/c) 決定、layer-0/1 直接学習・K=128 比較実験
- [x] nnsvs-generate を削除 (32c5d24)。代替は nnsvs-synthesis / nnsvs-gen-static-features
- [x] ルートを git 化 (branch dev, 534fffa)。既存 .gitignore により CLAUDE.md / TODO.md 等は追跡外
- [ ] **Windows 対応 (2026-12-05 中断中: WSL の学習で GPU/CPU 負荷が高いため user 指示で一時停止)**
  - 環境: clone `E:\ClaudeCode\nnsvs_related` (各 repo の remote `wsl` = WSL 側)。WSL 側からは Windows clone を remote 追加して fetch (例: `git remote add win /mnt/e/ClaudeCode/nnsvs_related/<repo>`)
  - build: Git Bash で `. tools/env_msvc.sh` → `uv sync`。env_msvc.sh は vcvars64 取り込み + `DISTUTILS_USE_SDK` (setuptools<81 は VS 18 を自動検出不可) + `CMAKE_GENERATOR_TOOLSET=v143` (praat-parselmouth 同梱 pybind11 2.6.2 が MSVC 14.52 で C2440)。venv は `UV_PROJECT_ENVIRONMENT=.venv-win` (user 環境変数)。libllsm2/pyllsm2 含め全 C 拡張が MSVC で build 可。torch 2.15.0+cu134 で CUDA 可 (RTX 4070 Ti SUPER)
  - ruff global 設定: Windows の ruff は `~/ruff.toml` を読まない → `~/.config/ruff/ruff.toml` (nnsvs の extend 先) と `%APPDATA%\ruff\ruff.toml` (前者を extend) を作成
  - hook: `uv run --no-sync --project "$CLAUDE_PROJECT_DIR" ruff|npx ...` で venv を解決 (root `7736c8b`, WSL でも確認済み)。prettier は .gitignore 対象を無視
  - 現在の Windows 側 HEAD: root `8e6c745`, nnsvs `e3ad6b0`, wavehax `996f75b`, pyllsm2 `92f3e90` (すべて dev, 未 commit 変更なし)。nnsvs は履歴書き換え後の `6c2e186` に reset 済み、旧 dev は Windows 側 branch `backup/dev-before-rewrite` (不要なら削除可)
  - Windows 側 commit (WSL 取り込み済み): wavehax `996f75b` (extract_features の list パスが Windows 区切りで置換できない), nnsvs `test_io_hts.py` 追加 + `segment_labels` 末尾無音バグ修正 (user 指示; 使用箇所は svs.py の segmented synthesis のみ。`recipes/_common/no2/utils/util.py` の別実装は未変更)
  - symlink 除去は WSL で完了 (全 50 件を実体コピー化, `tests/test_no_symlinks.py`)。`_common/conf/*` を編集したら各 recipe の conf にも反映すること
  - 確認済み (Windows, GPU): pytest nnsvs/tests 577 passed (test_svs / test_no_symlinks / test_llsm 含む), tests/ 9 passed, pyllsm2 57 passed (`tests` package 名が衝突するため suite ごとに実行)。recipe nit-song070 test-48k-world stage 0-6 完走 (`RUNNING_TEST_RECIPES=1 ./run.sh --stage 0 --stop-stage 6 --timelag-model timelag_test --duration-model duration_test --acoustic-model acoustic_nnsvs_world_test`, 事前に `source .venv-win/Scripts/activate`。データは WSL の downloads をコピー)
  - [ ] **WSL 側で取り込み**: nnsvs `e3ad6b0` (`llsm.srand` が Windows で `find_library("c")` = None → TypeError。None を skip、ucrtbase で seed 再現性も確認)
  - [ ] 残件 (Windows, WSL の学習終了後に再開): wavehax vocoder recipe (`--vocoder-model nnsvs_world_wavehax_sr48k`, `--synthesis world_gv_wavehax`)、test-48k-llsm recipe、必要なら dev 系 recipe の本格学習
  - [ ] 再開時の注意: WSL 側の nnsvs / pyllsm2 / root の更新を fetch してから作業 (WSL が履歴を書き換えた場合は reset 指示に従う)。pyllsm2 の C 側に変更があれば `. tools/env_msvc.sh` 後に `uv sync` で再 build

### 本格学習 dev-48k-llsm (2026-12-05 開始, 2026-12-06 05:22 完了 exit=0)

- eval (1 曲) の位相・PSDRES 指標: `.temp/eval_llsm_phase_dev.txt`。best_loss と latest はほぼ同等
  - 位相: harmonic SNR 7.5 dB (LF baseline 1.6)、phase_dist 1–2 kHz 0.23 (LF 0.66)、4 kHz 以上は LF と同程度 (未学習)
  - PSDRES: 変動の分散比 0.08–0.13 (平滑化が強い)、acf_dist は all-mean より悪い → 生成方式は「ユーザー判断依頼事項」1

- recipe: `nnsvs/recipes/nit-song070/dev-48k-llsm` (64153a6)。acoustic `acoustic_nnsvs_llsm_multi_ar_f0` (stream [60,1,1,215], 46.6M params), timelag/duration は `*_vp_mdn`、各 100 epoch。train 25 / dev 5 / eval 1 曲
- 実行: `PATH=<root>/.venv/bin:$PATH bash run.sh --stage 2 --stop-stage 6`、log は `.temp/dev_llsm.log`。GPU/multiprocessing のため sandbox 外で実行
- [x] stage 0-1 (特徴量) 完了
- [x] 修正 (nnsvs 4180f03): Python 3.14+ の Linux は DataLoader worker が forkserver → `Dataset` の `Manager` が pickle 不可で timelag 学習が失敗。proxy のみ保持に変更 + 回帰テスト
- [x] stage 2 timelag (16 秒, loss 1.80), stage 3 duration (22 秒, loss 0.91) 完了
- [ ] stage 4 acoustic: 約 7 分/epoch (train 17 batch × 約 20 秒 + dev 約 1 分) → 100 epoch で約 11-12 時間、2026-12-06 朝 6 時頃完了見込み
  - 遅さの原因 (推定): F0 の `BiLSTMResF0NonAttentiveDecoder` が reduction 4 で時間方向に逐次計算。GPU 使用率 24%。dev-48k-world と同構成なので llsm 固有ではない
- [ ] stage 5-6 合成 (config は `*_eval_checkpoint: latest.pth`)
- [x] 評価: `utils/eval_llsm_phase.py` で `best_loss.pth` と `latest.pth` を比較 (位相は LF baseline 比、PSDRES は全平均 baseline 比)。dev は 5 曲で loss がぶれやすく、loss は全 stream 合計で位相品質と一致しないため指標で選ぶ
- [x] PSDRES (b) 実装 (nnsvs 43eafb1, `psdres_stats: true` で src +18 次元 = 6 帯域 × [log std, AR(2) k1, k2]、合成時に時変 AR(2) でサンプリング、既定 off)。test recipe (2 epoch) で var_ratio 0.001→0.56、acf_dist 0.81→0.10 (all-mean 0.19)。指標 `.temp/psdres_stoch/`
- [ ] **後で (user 就寝中・不在時に実行)**: dev-48k-llsm を psdres_stats で再学習 (**eenv 修正 nnsvs 667eb14 後に re-dump・scaler 再計算してから**) (約 12 h、GPU 占有。prepare_features から、stream_sizes 233 / out_dim 295)、試聴未実施
- [x] 評価後 (→ ユーザー判断依頼事項 1): PSDRES 生成方式 (a) GV/MS postfilter (b) 帯域ごと std と AR を予測しサンプリング (推奨) (c) MDN サンプリング を決定
- [ ] 後日 (承認済み): layer-0/1 直接学習、K=64 vs 128 比較。neural vocoder の llsm 対応は user 指示待ち
- early stopping は全モデル未実装 (best_loss.pth と latest.pth を保存するのみ)。必要なら patience 方式を追加可能 (user 未決定)
- 次の話題 (user): timelag / duration モデルの仕様変更の議論

### タイミングモデルの仕様変更 (2026-12-05 議論中)

- 課題: 現行 timelag/duration はリズム感に欠け、timing_auto_correct (ENUNU plugin) での補正が必須
- 方針 (user 提案): 子音と母音の境界を基準にする。[must] 母音開始 − ノート開始 のモデル、[must] 子音長のモデル、[optional] 直前ノートの長さを参照して子音長を調整
- データ根拠 (nit-song070, CV ノート 2753 個, `.temp/timing/onset_stats.py`): ノート開始からのずれ 子音開始 中央値 −55 ms / IQR 60 ms、母音開始 +20 ms / IQR 40 ms。母音開始のずれ ≈ −32 ms + 0.64 × 子音長。前のノートが短いと子音が短い (72 vs 84 ms)
- 設計案: 2 出力 (母音開始のずれ, 子音長) の note 単位 MDN、境界を直接構成 (rescale 不要)、ノート内の分配のみ既存 duration、子音が前の母音を食う割合に上限 r
- user 決定: 既存と混同しないようモデル名を変更 (名前は未決定) / ENUNU 対応は後で / 先に評価
- [x] 評価スクリプト `.temp/timing/eval_timing.py` (`--model_suffix _long` で再学習モデル)。結果 `.temp/timing/eval_results_long.md`
  - recipe の duration は約 400 step で学習不足 (全音素 ~30 frame)。`exp/yoko/{timelag,duration}_vp_mdn_long` に 1000 epoch (StepLR 200) で CPU 再学習 (GPU は acoustic と同時で OOM)
  - dev+eval CV 母音開始 MAE: 現行 60 ms (bias +58), 現行+tac 28 (−22), 母音=ノート開始 baseline 28 (−22)。子音長 MAE は 3 者とも約 20 ms
  - 原因: `_common/db/nit-song070/data_prep.py` の曲ごとの global offset 補正 (平均 −45 ms) が子音の先行を消し、timelag が先行を学習しない。曲ごとの実オフセット (母音開始の曲中央値 std 21 ms) も存在 → 新方式は母音開始から offset を推定する
  - バグ: 同ファイルの timelag 除外判定が `np.abs` 後に (−20, 19) と比較 (実質 ±20 frame 超を除外)
- user 決定: モデル名 `nucleus_timing`、duration 機能も統合。学習 loss に「CV 境界 − ノート開始」ペナルティは入れない (縮小推定と等価で外部調整が妥当)。推論時に MDN σ で拍へ寄せる μ·τ²/(τ²+σ²) を実装し、τ 複数と補正なしを比較する
- [x] nucleus_timing 実装 (review・commit 済み: nnsvs fe4a832, e86c214, caee39a, fb96761。T 音素なしで NaN になるバグを修正)。評価済み `.temp/timing/eval_results_nucleus.md` (dev+eval CV 母音開始 MAE: nucleus_timing 20.4 ms / bias −3, tac 28.3, 現行 59.6。τ は小さいほど悪化): 役割別 target (C: 長さ / N: ノート開始からのずれ / T: 残り区間の割合)、曲ごと offset は母音開始中央値で補正、子音の食い込み上限 r、評価 `.temp/timing/eval_results_nucleus.md`
- UST 系 recipe (namine_ritsu, amaboshi, natsume, ofuton_p, oniku_kurumi, mixed) は `_common/no2/utils/finalize_lab.py` で区間 (フレーズ) ごとにノート頭の音素の平均ずれを補正 (`global_offset_correction: False`, 閾値 10 ms)。同じ `np.abs` バグあり。nucleus_timing を適用する際は曲単位の母音中央値補正にそろえる。UST はノート開始 = 母音開始の慣習で作られている (user 確認)
- namine*ritsu データ: `/home/oatsu/workspace/data/singing_voice/Ver2NormalSoft統合*ファイル名変更/{Normal,Soft,Ver2}/<曲>/`(wav, lab=音素アライメント mono, ust, musicxml, mid)。集計`.temp/timing/ritsu_stats.py`
  - 母音開始 − ノート開始: 中央値 +13/+7/+4 ms、IQR 26/21/19 ms、±20 ms 以内 61/72/73% (Normal/Soft/Ver2)。子音開始は中央値約 −57 ms、IQR 約 52 ms。曲ごとのずれの std 6-8 ms (nit-song070 は 21 ms)
  - → 既存の区間ごとの補正はほぼ子音の先行分そのものを消している。nucleus_timing の前提と一致
  - Ver2 は 76/110 曲で 1 ノート内に複数の母音 (うぉ, ・あ, あっ 等) があり、1 ノート 1 母音の集計から除外。nucleus_timing では trailing として学習可能
- RAdamScheduleFree (scheduler は StepLR gamma=1.0 で一定、200 epoch) を試行: dev loss は lr 0.001 で 1.22、0.0025 で 1.12 (Adam 0.91) で、200 epoch では未収束。CV 母音開始 MAE 25.0 / 22.1 ms (Adam 20.4)。lr 0.0025 で 1000 epoch: dev loss は 400 epoch 付近で最良 0.90 (Adam 0.91 と同等) の後に過学習、best_loss.pth で MAE 21.2 ms (Adam と同等)。結果 `.temp/timing/eval_results_rsf*.md`、exp `nucleus_timing_vp_mdn_rsf{0.001,0.0025}`
- [x] 前後関係の調整モデル: 2 段目 GRU refiner (nnsvs 77e2420, 既定 off) は効果なし (ritsu CV 17.6→17.7、nit は dev で補正 0 が最良)。残差相関は score から予測できない成分と判断。結果 `.temp/timing/context_refine_results.md`
- [x] V-only 悪化の原因: MDN の点推定 `top` が裾側成分を選んでいた → 混合分布の median を既定に (77e2420)。ritsu V-only 22.7→19.5、CV 17.9→17.6
- [x] ritsu の timelag+duration 比較: CV 母音 MAE 39.4 (bias +37) vs nucleus_timing 17.6。学習時間は約 2 倍
- [x] Laplace / L1 (nnsvs 737ecfa, `feats_criterion=laplace`): 精度は MDN+median と同等。Laplace は best≈latest で扱いやすい。τ 縮小はどれも悪化。`.temp/timing/output_dist_comparison.md`
- [x] diphone / triphone の多峰性分析: prev を条件に含めると N・C・音素長とも実質単峰 (残る多峰は外れ値やノート長の混合)。C は右に歪むので log 化が妥当。T はデータ不足で保留。`.temp/timing/triphone/triphone_modality.md`
- [x] 出力分布を Laplace (C は log 領域) に切り替え (nnsvs 824d6c7)。ritsu CV 17.6 / nit 20.4 ms で MDN と同等、負の子音長が出ない。旧構成は config で復帰可
- [x] timelag / duration の MDN 検証 (`.temp/timing/tl_dur/timelag_duration_modality.md`): 条件付き分布は単峰。MDN の効果は多峰性ではなく音素ごとの σ (後処理のスケーリングに使用)。Laplace は StepLR step 300 で MDN 同等。L1 は σ がなく duration が悪化。K=1 は K=4 より約 1 ms 悪いだけ
- [ ] (旧) 前後関係の調整モデル (user 提案): nucleus_timing の残差の隣接ノート相関を測ってから判断 (案: 自己回帰 / 2 段目の調整モデル)

### symlink の復元 (user 決定: 案 A, 2026-12-05)

- Windows は開発者モードを有効化済み (user)。Windows 側 clone は `git config core.symlinks true` 後に checkout し直す必要あり
- [x] nnsvs: e0ad236 でコピーにした 50 件を元の symlink に戻す (元の target 一覧: `.temp/symlinks_orig.txt`)。後から追加した `nit-song070/{test,dev}-48k-llsm/conf` も `_common/conf/jp_dev_48k_nodyn` への symlink にする。`tests/test_no_symlinks.py` は「symlink が切れていない」検査に置き換え → 8123815 (51 件。mixed の dangling link は復元せず)
  - 着手条件: nucleus_timing の subagent 完了後 (recipe conf を編集中のため)。conf の中身は同一なので acoustic 学習中でも可
- [x] `nnsvs/changes.md` の symlink の項を更新

### 中断メモ (2026-12-05 夜, usage limit のため)

- 裏で継続中 (止めない): dev-48k-llsm recipe stage 4-6 (`.temp/dev_llsm.log`, 約 7 分/epoch, 2026-12-06 朝 6 時頃完了見込み)。完了検知の background wait あり (セッションが切れていたら log 末尾の `exit=` を確認)
- 中断: nucleus_timing subagent は停止済み (未レビュー) → 状態は `.temp/timing/nucleus_timing_status.md`。完了待ちの監視も停止済み。nnsvs に未 commit の変更あり (`nnsvs/nucleus_timing.py`, `nnsvs/bin/prepare_nucleus_timing.py`, `nnsvs/bin/synthesis.py`, `recipes/_common/spsvs/run_nucleus_timing.sh`, `tests/test_nucleus_timing.py`, conf `train/nucleus_timing/`)
- 再開手順:
  1. dev-48k-llsm の完了確認 → `utils/eval_llsm_phase.py` で best_loss.pth / latest.pth を比較し報告
  2. nucleus_timing を status md から再開 → 評価 (τ 複数と補正なし) → review → commit
  3. symlink 復元 (案 A) → `nnsvs/changes.md` 更新
  4. namine_ritsu で nucleus_timing を試すか user に確認

### 中断メモ (2026-12-06 午後, token 上限のため。16:42 に自動再開予定)

- 完了: float32 出力を既定 on (nnsvs 8ee0256, `synthesis.float_on_clip: true`)。PR#1 取り込み済み
- [x] (nnsvs 8d1fe11, etk 1180406, root f82068a、pytest 553 passed) 中断中 1: hed から in_ph_start/end_idx 自動算出 (null → 自動、数値は hed と不一致なら停止、推論は model.yaml の数値で互換) + etk config 修正 (102→103, 106→107)。状態 `.temp/status_hed_auto_idx.md`
- [x] (結果 `.temp/timing/optimizer_comparison.md` Laplace 構成節: AdamC-SF+ は既定 lr で発散/停滞、lr 0.1 で最良だが要調整 → 利点なし。Adam 継続) 中断中 2: AdamC-SF+ を Laplace / L1 構成で再評価 (ritsu、CPU)。学習は走行継続、評価は未。状態 `.temp/status_adamc_laplace.md`
- 再開手順: 上記 status md を各 agent (または新規 Opus subagent) に渡して再開

### kuresampler2 (hifisampler fork、branch: claude/initial、2026-12-06)

- 方針: `kuresampler2/Plan.md` (継承中心、monkeypatch は `backend.server.Resampler` のみ。上流ファイル無変更)
- [x] Plan.md (fc47711)、upstream remote、root ty root (1d3e051)。root `.gitignore` の `/kuresampler2/` 追記は user の未 commit 変更と同居のため未 commit
- [x] 骨組み: config / patch / timing / resampler (llsm debug 合成) / server / contract・timing・UTAU 3 パターンテスト (25 passed)。要判断: 48k 内部+44.1k I/O、flag 前キャッシュ、Harvest、beacon が hifiserver.py を指す
- [x] L2R layer1 DSP 移植: stretch / pitch / noise_texture / flags / layer1_utils (21 passed)。要判断: F/T flag 解析、過渡部 protect マスク、g 倍率 /200、語尾 PSDRES 外れ値
- [ ] 保留 (nnsvs・wavehax 本学習後): features (encode)、vocoder / models (wavehax)、wavtool 方式 2

### kuresampler (branch: dev, 2026-12-05)

- [x] ベース: ローカル `dev` を origin/refactor-wavtool-roundings (最新、main ⊂ dev ⊂ BatchRenderer ⊂ これ の一直線) から作成。origin/dev へ fast-forward 可
- [x] ruff / ty の解消 (f3fb23d、`convert.nnsvs_to_world` の無声区間 f0 未初期化バグも修正)、3.15 対応 (5607c73: numpy 要件を python_version で分岐、smoke test 13 件)
- [x] CPU で E2E (resampler / wavtool / unified_engine) を確認
- [x] (root e9b1c22: PyWavTool / HN-uSFGAN (dev e8b788d, setup.py 修正) を editable、他は通常依存。override に pywavtool 追加。pytest 13 passed。`.temp/*_deps` 削除) 依存をルート環境に追加するか決定待ち (utaupy, send2trash, colored-traceback, PyRwu, PyWavTool, PyUtauCli, usfgan)。PyUtauCli (サブパッケージが入らない) と usfgan (setup.py が pip/distutils を使う) はそのままでは install 不可。現在は `.temp/kuresampler_deps` 等で代用。ty root に `"kuresampler"` 追加が必要
- [ ] Windows 確認: 3.12 embed で requirements (numpy<2)、UTAU からの実呼び出し、server、CUDA、`kuresampler.py` 経路、`~/.config/ruff/ruff.toml` の有無

### enunu_training_kit (branch: dev, 2026-12-05)

- [x] ruff / ty / pytest 0 件 (f7c1054, 8372d96, a7008bb)。3.15 対応 (`ETK_PYTHON` で Python 差し替え、requirements を環境マーカーで分岐、`synthesis.dtype` 欠落と `-m` 抜けを修正、nnsvs-generate 依存の generate.sh を削除)。CPU smoke run: stage 0-4, 9, 99 OK
- [x] (nnsvs 605ae0f) nnsvs 修正: `bin/synthesis.py` の `torch.load` 3 か所と `_common/spsvs/clean_checkpoint_state.py` に `weights_only=False` がなく、schedulefree の optimizer state を含む checkpoint で stage 6 が UnpicklingError
- [x] (etk 9350395) 既定 vocoder config `etk_hn_usfgan_sr48k_schedulefree.yaml` の `resume: 143471` が残り、新規ユーザーの stage 11 が学習せず終了
- [x] (root e9b1c22, stage 0-4 smoke OK) 依存追加 (root 環境): utaupy, natsort, pydub, audioop-lts, HN-UnifiedSourceFilterGAN (local, branch nnsvs-etk, setup.py が distutils/pip 使用)。現在は `.temp/etk_deps` で代用
- [ ] (→ 判断 3) fork (enunu-python312) の float32 出力 (1e826e1) が local nnsvs に未移植
- [ ] (→ 判断 3) requirements.txt は `@enunu-python312` fork を参照したまま (push するか参照先を変えるか user 判断)
- 所見 (未変更): timelag 256/2 layers/dropout 0.6、duration VP 5 layers/256 と大きめ。RAdamScheduleFree lr 0.01 は高め、weight_decay 不揃い、ExponentialLR(gamma=1.0) は無意味。acoustic は embed_dim null・音素 index 終端 106 が `vy` を含まない。uSFGAN の D 41M に対し G 2.4M。`check_lab_files` の閾値比較バグ疑い等
- 注意: 並行作業で CPU/メモリが逼迫し、acoustic 学習が一時 20 s/it → 60-80 s/it に低下 (プロセスは生存)

### 保留・順番待ち (2026-12-05)

- [x] utaupy / PyUtauCli / PyRwu を root 環境に editable で追加
- [x] PyUtauCli / PyRwu: Opus subagent 完了 (3.15、lint/test、明らかな計算誤りは修正して各 repo の CHANGES.md に記載、PyUtauCli の packaging 修正)
- [x] AdamCScheduleFreePlusPaper 対応 (nnsvs 486502f: upstream 70785b5 を vendoring、`train_util.optimizer_step()` で step_func 対応、AMP 経路は未対応 / wavehax 39e1afe) と比較実験 (namine_ritsu Normal 49 曲、1000 epoch、結果 `.temp/timing/optimizer_comparison.md`)
  - CV 母音 MAE (best_loss): Adam 17.9 / AdamW-SF 17.8 / RAdam-SF 17.6 / AdamC lr 0.01 17.7 ms (baseline 22.5)。精度は同等で、最良到達は Adam が最速。SF 2 種は最良後に過学習するので best_loss.pth 必須
  - AdamC の既定 lr 1.0 は発散、0.01 で安定だが収束は 3〜4 倍遅い (MDN の NLL が負になり Polyak step の前提と合わない可能性)
  - 未調査: 母音始まりノートの MAE が baseline 18.4 → 22〜23 ms に悪化
- weights_only=False 修正 (nnsvs 605ae0f)。pytest 586 passed / 1 failed (`test_mdn_get_most_probable_sigma_and_mu`、今回の変更前からの失敗)
- [x] (605ae0f) acoustic 学習終了後: nnsvs `bin/synthesis.py` と `_common/spsvs/clean_checkpoint_state.py` の `torch.load` に `weights_only=False` を追加 (enunu_training_kit の stage 6 対策)

### PyRwu / PyUtauCli (branch: dev, 2026-12-06)

- [x] PyRwu (b8b1635..04e1a1e): ruff / ty 0、pytest 129 passed。計算修正 8 件を `PyRwu/CHANGES.md` に記載 (ステレオ offset 2 倍、8bit 符号、24bit 書き出し、frq 周期 44100 固定、B/eb 帯域、vf、P の NaN、**pitchShift の平均 f0 に無声フレームを含めていた → kuresampler の modulation≠0 時の音高が変わる**)。要確認 7 件も同ファイル
- [x] PyUtauCli (31111aa..a64bc66): ruff / ty 0、pytest 439 passed / 25 skipped (Windows 依存)。packaging 修正 (サブパッケージを含める)。不具合修正 (ListEntry/PrefixMap の共有 mutable、Mode2=False が True、Frq の 24/8bit、`=` を含む行) を `PyUtauCli/CHANGES.md` に記載。要確認 7 件
- kuresampler の tests 13 件は新版で pass。root ty には `[tool.ty.environment] root` に "PyRwu", "PyUtauCli" が必要。PyRwu の optional psutil は未導入。`PyUtauCli/PyUtauCli/requirements.txt` は 3.9 時代の pin のまま
- [ ] Windows: PyUtauCli の skip 25 件、Windows 形式の oto エイリアス、VirtualStore 判定、PyRwuIniquity の実起動

### ParallelWaveGAN (branch: dev, 2026-12-06)

- [x] PR#1 (nnsvs/ParallelWaveGAN の nnsvs branch との同期) を merge (f20b22b、conflict は pqmf.py の空行のみ)。dev は nnsvs/nnsvs に 0 behind。kan-bayashi master の 37 commit (black 適用等) は merge 済み (64d7970, 4b5ad7c。ruff/ty 0、pytest 123 pass、generator 出力は 12 config で一致)
- [x] 3.15 対応、ruff / ty 0 (PWG と nnsvs)、pytest 121 passed (e2c4192..2839be6)。Dataset の Manager pickle バグ (nnsvs 4180f03 と同じ) を修正。hifigan `remove_parametrizations` の TypeError 等の既存バグ修正。nnsvs の PWG config 12 本で出力が修正前と完全一致
- [x] **user 作業: GitHub へ push** (2026-12-06 user 完了) (推奨 `cd ParallelWaveGAN && git push origin dev:nnsvs`、fast-forward で PR#1 が merged になる)
- [ ] nnsvs config の既存不整合: `train_parallel_wavegan/hn-sinc-hifigan_sr24k_pwgD_test.yaml` の `melf0vuv` (存在しない引数)、`hn-sinc-hifigan_sr48k_pwgD_test.yaml` の forward 失敗 (jp/zh)
- [ ] Windows: editable install、pytest 121 件 (spawn)、nnsvs stage 10 (num_workers≥2, allow_cache)、egs の symlink 23 件
- [x] root 環境: ParallelWaveGAN・utaupy・PyRwu・PyUtauCli をローカル editable に (PyUtauCli の git PyRwu 要求は `override-dependencies` で local に置換、PyWavTool は git)。注意: root を cwd にすると `PyRwu/` dir が namespace package として優先される

### pyllsm2 / ciglet vendor 更新 (2026-12-06)

- [x] ciglet dev 741c83e (#4)、389e4a3 (changes.md)。pyllsm2 dev a1ced4c..f9d4364 (Dreamtonics ciglet、#12、PATCHES.md、fast-math `-ffast-math -fno-finite-math-only` (`PYLLSM2_STRICT_MATH=1` で無効)、phasepropagate double、雑音全長生成、tests、changes.md)。fast 8% 速、FTZ 波及なし
- [x] kuresampler2 3f1ce14 (F/T flag、F 反転、子音部 protect)、b5affa4 (changes.md)。nnsvs 7761283 (changes.md)
- [ ] 要判断: layer0.c:173 `baseidx` 切り捨て→round、F の既定値 (100/0)、libllsm2 changes.md の置き場、kuresampler2 test_stretch[2.0] 閾値 (雑音全長生成で 3.04 dB)、akai_kutsu の eenv 発散 (edc 下限 1e-30)
- [ ] Windows: MSVC `/fp:fast` で NaN 判定が残るか確認、onnxruntime (py3.15 wheel 無し)
- [x] pyllsm2 f905ec6 (layer1 合成フレーム位置 round、strict/fast SNR 18.6→87.3 dB)、2c96b1f。kuresampler2 27c9bde (雑音閾値 texture あり -6<d<3、根拠 `.temp/kure_noise_threshold.md`)。sync_ciglet 4acf31c。MSVC /fp:fast で NaN 判定残存を確認 (Windows 10 passed)
- [ ] 要判断: noise_texture `PSD_CLAMP=6` (L2R 値) が大音量フレームを削り -0.7 dB バイアス (100 で解消)、layer1 合成で edc がほぼ無効、harvest の長尺 OOM、layer0.c の未修正切り捨て 3 件 (196/218/331)
- [ ] user: `sudo apt install build-essential` 後に .venv-py314 で kuresampler2 全テスト
- [x] nnsvs 667eb14 (`encode_eenv`: edc≤1e-12→0、|z|≤1.5、interp_unvoiced 前。akai_kutsu ch3 max 4.3e15→1.5)。kuresampler2 f50d0d0 (B flag の edc ゲイン削除)、d9e4bdd (texture 後に雑音パワーを ±75ms 窓で補正、平均 -0.035 dB、±3 dB 内)

### 中断・再開メモ (2026-12-06 23:40、トークン残少のため)

- 実行中の agent (止まっていたら .temp/audit/ と各 repo の git log で進捗確認して再開):
  1. nnsvs: llsm 選択時に不要な dump を skip + hmc/phase 解析を平滑化後 f0 に揃える (re-dump 必要、changes.md ⚠)
  2. 調査: llsm 単体での V/UV 判定 (音素別統計 nit/ritsu、D4C 比較) → `.temp/audit/llsm_vuv.md`。閾値は user と再相談
  3. etk: llsm+wavehax 経路移植、requirements→pyproject、in_ph null、acoustic ES は非 diffusion のみ (patience 30)、nucleus_timing ずれ補正を曲単位、ES 時 nepochs 1000、stage5 bat、bat errorlevel 停止、world/llsm の CPU smoke
- 完了済み: pyllsm2 の古い .so/.pyd 削除・再 build (tests 69 passed)、kuresampler2 は .venv-py314 で 312 passed

### V/UV (llsm hnr_w4k) 設計案 (2026-12-07、実装は user 承認待ち)

- 閾値は学習データから自動算出 (`vuv_threshold: auto | <dB>`)。train の母音 (a i u e o N) 中心部 (境界 ±3 frame 除外) の hnr_w4k の下位分位で決める。有声率 100/99.5/99 % を比較済み (`.temp/audit/vuv_vowel_pct.py`)。100 % は外れ値に支配されて不可、推奨 99.5 % (nit 6.8 dB / ritsu 17.1 dB)
- 大文字母音 (A I U E O) は無声として扱う (user 指示): ラベルで強制的に無声にし、閾値統計では無声側の基準に使う (nit/ritsu には 0 件)
- f0: 外れ値 (有声区間内の median 7 から 100 cent 超) のフレームだけを median で置換し、他は不変。20 Hz LPF は残す (user 承認)
- 決定 (user): 閾値 99.5 %、harvest 有声 AND HNR (harvest は残す)、f0 探索範囲マージンも自動算出。D4C 併用は効果なしで不採用 (`.temp/audit/vuv_hnr_d4c.py`)
- ラベル境界補正: DB を問わず全データに適用する「学習しやすいラベルへの補正」として設計 (調査中 `.temp/audit/label_shift/`)
- [x] etk llsm CPU smoke: stage 1-5, 9, 11, 14, 6, 99 全通過 (nnsvs b1a96ce / 7031547 で全無声発話の encode 修正後)。ログ `.temp/etk_llsm_smoke_*.log`
- ラベル境界補正 (user 決定 2026-12-07): 各境界ごとに HNR で見直す (一律オフセット不可)。V→無声C、無声C→V、pau↔V が対象で C→V も動かす (nucleus_timing が吸収)。音素長下限 1 frame。固定上限より「元に近いほど有利」なスコア (contrast/√d 等) を比較中 (`.temp/audit/label_shift/report.md` 追記2)

## 進捗: llsm V/UV・F0 (nnsvs dev ada71f3..b8e4f34, etk dev 2253e76)

- 実装済み: F0 外れ値 median、HNR V/UV (大文字母音は無声)、`nnsvs-fit-llsm-vuv` (閾値と F0 margin を auto)、recipe/etk の stage 1 組み込み。
- 未解決: F0 margin の auto は広い範囲 harvest の octave 誤りで [14, 10] と大きい。要検討。
- ラベル境界補正 方式決定 (user): B2 = 元ラベル基準の発話単位 DP、各境界を最近傍の HNR 閾値交差 (2 frame 持続、探索 ±200 ms) へ、順序保持・音素 ≥1 frame・縮み比 ≥0.3。h/f も同じ扱い (リツで 25% 残る、聴感確認待ち)。下限 0.4 以上は効果消失。kodoku DB で妥当性調査中 (report.md 追記5)。実装は V/UV 実装後、etk finalize_lab の前に新段、既定 off
- [x] (2026-12-07 夜) kodoku で HNR 閾値が -38〜+9 dB と低すぎ B2 補正が無効 → 原因調査とロバスト閾値 R1-R5 比較中 (report.md 追記6)。結果次第で nnsvs fit_llsm_vuv の閾値算出を差し替え。f0 margin auto (nit で [14,10] と過大) は kodoku 分布を見て決める (推奨 p1/p99+1 半音)
- nnsvs 実装済み (未 push): ada71f3 83154a0 0cbebfa b8e4f34、etk 2253e76 (llsm V/UV・外れ値置換・auto fit)
- kodoku 調査結果 (report.md 追記6): 低閾値の原因は母音 HNR の下裾 (低エネルギー縁・息/リバーブ・ノイズ床)。推奨 R3b = 母音中心 vs 摩擦・破擦 (s sh ts ch) 区間 50-90% の balanced error 最小 (nit 6.2 / リツ 17.8 / kodoku 歌手 7.6-21.7 dB、母音有声率 kodoku 93%)。nnsvs に `vuv_threshold_method: fric_eer` として追加中 (既定は vowel_pct のまま)。**user 判断待ち**: 既定を R3b にするか、多歌手 DB は歌手別に fit するか、B2 追加ガード (子音 3 倍/150 ms 超の延長は不採用・pau 切り出し、エネルギー差 <6 dB は不採用) の採否
- 注意: harvest を 30 s ちょうどで分割すると空チャンクで pyworld が落ちる (監査スクリプトのみ、nnsvs 本体は分割なし)
- nnsvs e472b4c / 2924db8: `vuv_threshold_method: fric_eer` (R3b) 追加。既定 vowel_pct のまま。nit train: vowel_pct 7.13 / fric_eer 6.37 dB。リツは nnsvs 経路で未検証
