# NNSVS TODOs

Claude Code でやりたいこと

---

Written by human ↓ (Not allowed to edit)

---

## Todo (事前準備): hooks/skills の整備 (完了次第この行は消します)

- ubuntu に cuda をセットアップして下さい。
- hook: Python 作成・編集時は ruff での lint & format (fixall) を自動実行
- hook: Markdown 作成・編集時は Prettier での format を自動実行
- skill: `python-check` Python のタスク完了時は `ruff check` `ty <project>` `pytest` を実行しして、警告とエラーをすべて解決する。

## Todo: Wavehax の整備

- [Wavehax](https://github.com/chomeyama/wavehax) とは、高品質なニューラルボコーダーです。
- Wavehax を Python 3.15 で動作させてください。
- Ruff, ty, pytest を使ってソースコードをチェックして、警告とエラーをすべて解決してください。
- その後、Windows でも動作するようにしてください。

## Todo: pyllsm2 の整備

- [pyllsm2](https://github.com/yjzxkxdn/Python-Wrapper-for-Llsm2-Vocoder) とは、[libllsm2](https://github.com/Sleepwalking/libllsm2) という音声分析・合成ライブラリの Python wrapper です。
- pyllsm2 を Python 3.15 で動作させてください。
- Ruff, ty, pytest を使ってソースコードをチェックして、警告とエラーをすべて解決してください。
- Windows でも動作するようにしてください。

## Todo: NNSVS の整備

- [NNSVS](https://github.com/nnsvs/nnsvs) とは、ニューラルネットワーク音声合成のライブラリです。
- Wavehax Vocoder 対応済みのフォーク (https://github.com/taroushirani/nnsvs/tree/wavehax-support) から作業を始めます。
- NNSVS を Python 3.15 で動作させてください。ただし、機能は変えず、変更は最小限にすること。
- Ruff, ty, pytest を使ってソースコードをチェックして、警告とエラーをすべて解決してください。
- その後、少量のデータで訓練と合成のテストを行ってください。
- その後、Windows 環境でも環境でも訓練と推論を行えるようにしてください。

## Todo: NNSVS の機能追加

- acoustic モデルにおいて、[PyWorld](https://github.com/JeremyCCHsu/Python-Wrapper-for-World-Vocoder) 特徴量の代わりに [pyllsm2](https://github.com/yjzxkxdn/Python-Wrapper-for-Llsm2-Vocoder) の特徴量を使用して、訓練と合成を行えるようにしてください。
  - その際、高品質な合成を行うために、libllsm2 の長所である layer-0, layer-1 の機能を有効活用してください。
- Ruff, ty, pytest を使ってソースコードをチェックして、警告とエラーをすべて解決してください。
- その後、少量のデータで訓練と合成のテストを行ってください。
- その後、Windows 環境でも環境でも訓練と推論を行えるようにしてください。

---

Written by AI agents ↓ (Allowed to edit if you need): TODO の進捗状況を、完了/未完了をチェックリスト形式で箇条書きで簡潔に記載してください。

---

## TODOs

- [x] ルートに `pyproject.toml` (Python 3.15, dev: ruff / ty / pytest) を作成し `uv sync` 済み (2026-12-05)
- [ ] 各ライブラリ (wavehax, pyllsm2, nnsvs) を Python 3.15 対応後、ルートに editable 依存として追加する
- [x] hook: `.claude/settings.json` + `.claude/hooks/format_file.sh` (*.py → ruff fix/format, *.md → prettier) (2026-12-05)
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
- [ ] Windows: MSVC でビルドする方針 (zig cc は Windows の setuptools が CC を無視するため不可)。VS 18 を確認済み
  - Windows 側 clone: `E:\ClaudeCode\nnsvs_related` (WSL の各 repo を remote `wsl` として clone)。Windows 側の Claude Code はここで起動
  - 手順案: (1) `cl.exe` (C++ build tools) 確認 (2) `uv sync` (pyllsm2 / pysinsy / nnmnkwii / pyworld / pysptk を MSVC で build。libllsm2 は C99 で MSVC 非対応機能があり得る) (3) pytest (4) recipe を Git Bash で stage 0-6 (GPU 学習) (5) 修正は各 repo の dev に commit し、WSL 側で fetch して統合
  - [x] (Windows agent, 2026-12-05) 結果: 手順 (1)-(3) 完了、(4) は symlink 問題で未着手。WSL 側で `git fetch wsl` ではなく、Windows clone を remote 追加して fetch してください (例: `git remote add win /mnt/e/ClaudeCode/nnsvs_related/<repo>`)
    - commit: root `977363c` (tools/env_msvc.sh, hook の venv 自動判別), wavehax `996f75b` (extract_features の list パスを Windows 区切りで置換できない不具合), nnsvs `8004097` (tests/test_io_hts.py: user 依頼で io/hts.py のテスト追加)
    - build: `. tools/env_msvc.sh` (vcvars64 取り込み + DISTUTILS_USE_SDK; setuptools<81 は VS 18 を自動検出できない) → `uv sync`。venv は `UV_PROJECT_ENVIRONMENT=.venv-win` (user 環境変数)。libllsm2/pyllsm2 は MSVC でそのまま build 可
    - praat-parselmouth 0.4.7 は同梱 pybind11 2.6.2 が MSVC 14.52 (v145) で C2440 → `CMAKE_GENERATOR_TOOLSET=v143` (env_msvc.sh で設定済み) で build 可
    - torch 2.15.0+cu134 で CUDA 利用可 (RTX 4070 Ti SUPER)
    - pytest (Windows, GPU): nnsvs/tests 493 passed + 6 xfailed (test_svs 除外), tests/ 9 passed, pyllsm2 53 passed。ルートから 3 つ同時に渡すと `tests` package 名が衝突するため suite ごとに実行
    - ruff global 設定: Windows の ruff は `~/ruff.toml` も `~/.config/ruff` も user config として読まない → `~/.config/ruff/ruff.toml` (nnsvs の extend 先) と `%APPDATA%\ruff\ruff.toml` (前者を extend) を作成
    - [x] `segment_labels` 末尾無音バグ修正 (user 指示, nnsvs `e6c5483`)。末尾ラベルを単独 segment にし、force split 後の末尾ラベル欠落も修正。修正前コードで新テスト 7 件 fail を確認済み。使用箇所は svs.py の segmented synthesis のみ (学習データには影響なし)。`recipes/_common/no2/utils/util.py` の別実装は未変更
    - [x] test_svs (Windows): 8 passed
    - [x] hook 修正 (user 指示, root `7736c8b`): venv パス決め打ちをやめ `uv run --no-sync --project "$CLAUDE_PROJECT_DIR" ruff|npx ...` で実行 (UV_PROJECT_ENVIRONMENT と bin/Scripts の差を uv が吸収)。**WSL 側でも root を fetch/merge して hook を更新し、動作確認してください** (prettier は .gitignore 対象のファイルを無視する点に注意)
- [x] (WSL) **nnsvs dev の履歴を書き換え済み** (user 指示: 誤 commit した 40 MB を削除。tree は同一、commit hash は ee978f6 以降すべて変更。現 HEAD `6c2e186`)。**Windows 側の nnsvs は `git -C nnsvs fetch wsl && git -C nnsvs reset --hard wsl/dev` で置き換えてください** (Windows 側に未 push の nnsvs commit がないことを先に確認。未 commit の `tests/test_io_hts.py` 変更は退避)。以下の旧 hash (b572a3c, ff94811, e6c5483 等) は無効
- [x] (WSL) symlink 除去を nnsvs dev に merge: `ff94811` (b572a3c: 全 50 件を実体コピー化 + `tests/test_no_symlinks.py` で元との一致を検査。ff94811: ee978f6 で誤 commit した recipe 生成物 `dump_wavehax/` `train.log` (40 MB) を追跡解除)。WSL で test-48k-world stage 0-6 完走。**Windows 側で `git -C nnsvs fetch wsl && git -C nnsvs merge wsl/dev` して recipe (GPU) を実行してください**
  - 注意: conf は共通 dir のコピーのため、`_common/conf/*` を編集したら各 recipe の conf にも反映すること (test が検出)
- [x] (WSL) Windows 側 commit (root d589f61 merge, nnsvs e6c5483, wavehax 996f75b) を取り込み済み。hook は WSL でも動作確認済み。
- [x] (Windows agent, 2026-12-05) 履歴書き換え後の nnsvs dev (`6c2e186`) に reset 済み (旧 dev は Windows 側 branch `backup/dev-before-rewrite` に退避)。root `8e6c745` / pyllsm2 `92f3e90` も ff merge、`uv sync` OK
  - [x] Windows fix: nnsvs `e3ad6b0` — `llsm.srand` で `ctypes.util.find_library("c")` が Windows では None → `CDLL(None)` の TypeError で test_llsm 3 件失敗していた。None を skip (ucrtbase で seed 再現性も確認)。**WSL 側で `git fetch win && git merge win/dev` 等で取り込んでください**
  - [x] pytest (Windows, GPU): nnsvs/tests 577 passed (test_svs, test_no_symlinks, test_llsm 含む), pyllsm2 57 passed
  - [x] recipe (Windows, GPU, Git Bash): nit-song070 test-48k-world stage 0-6 完走 (`RUNNING_TEST_RECIPES=1`, `--timelag-model timelag_test --duration-model duration_test --acoustic-model acoustic_nnsvs_world_test`, venv は `.venv-win/Scripts/activate`)。合成 wav 2 件 (48 kHz, 31 s, finite)。データは WSL の downloads をコピー
  - [ ] 未実施 (Windows): wavehax vocoder recipe, test-48k-llsm recipe
- [ ] **WSL agent への依頼 (user 指示): nnsvs から symlink をなくす** (Windows は Developer Mode 無効で symlink 不可。Windows 側は編集しない)
  - 対象: `git -C nnsvs ls-files -s | awk '$1==120000'` の 50 件。内訳: recipes の `conf` → `_common/conf/jp_dev_48k_nodyn` 等 (dir, 15 件), icassp2023 派生 recipe の `run.sh` / `conf` / `*.sh` / `README.md` → `../icassp2023-24k-world/...` (21 件), `_common/conf/*` 内の相互参照, `_common/spsvs/*.py` (3), `docs/notebooks`, `nnsvs/bin/conf/prepare_static_features`, `world.yaml` など
  - 方針は WSL agent に任せるが、機能は変えないこと。重複が多い dir (conf) は、コピーより run.sh / config 側で共通 dir を参照する方が保守しやすい可能性あり。コピーを選ぶ場合は元と同期しているか検査する仕組み (test 等) を検討
  - 完了条件: symlink 0 件、WSL で nnsvs tests と nit-song070 test recipe (stage 0-6) が従来どおり通る。commit 後、この TODO に hash を記載 → Windows 側で fetch して recipe (GPU) を実行する
- 相談中: Windows 対応 (他作業と並行)

### 本格学習 dev-48k-llsm (2026-12-05 開始, 実行中)

- recipe: `nnsvs/recipes/nit-song070/dev-48k-llsm` (64153a6)。acoustic `acoustic_nnsvs_llsm_multi_ar_f0` (stream [60,1,1,215], 46.6M params), timelag/duration は `*_vp_mdn`、各 100 epoch。train 25 / dev 5 / eval 1 曲
- 実行: `PATH=<root>/.venv/bin:$PATH bash run.sh --stage 2 --stop-stage 6`、log は `.temp/dev_llsm.log`。GPU/multiprocessing のため sandbox 外で実行
- [x] stage 0-1 (特徴量) 完了
- [x] 修正 (nnsvs 4180f03): Python 3.14+ の Linux は DataLoader worker が forkserver → `Dataset` の `Manager` が pickle 不可で timelag 学習が失敗。proxy のみ保持に変更 + 回帰テスト
- [x] stage 2 timelag (16 秒, loss 1.80), stage 3 duration (22 秒, loss 0.91) 完了
- [ ] stage 4 acoustic: 約 7 分/epoch (train 17 batch × 約 20 秒 + dev 約 1 分) → 100 epoch で約 11-12 時間、2026-12-06 朝 6 時頃完了見込み
  - 遅さの原因 (推定): F0 の `BiLSTMResF0NonAttentiveDecoder` が reduction 4 で時間方向に逐次計算。GPU 使用率 24%。dev-48k-world と同構成なので llsm 固有ではない
- [ ] stage 5-6 合成 (config は `*_eval_checkpoint: latest.pth`)
- [ ] 評価: `utils/eval_llsm_phase.py` で `best_loss.pth` と `latest.pth` を比較 (位相は LF baseline 比、PSDRES は全平均 baseline 比)。dev は 5 曲で loss がぶれやすく、loss は全 stream 合計で位相品質と一致しないため指標で選ぶ
- [ ] 評価後: PSDRES 生成方式 (a) GV/MS postfilter (b) 帯域ごと std と AR を予測しサンプリング (推奨) (c) MDN サンプリング を決定
- [ ] 後日 (承認済み): layer-0/1 直接学習、K=64 vs 128 比較。neural vocoder の llsm 対応は user 指示待ち
- early stopping は全モデル未実装 (best_loss.pth と latest.pth を保存するのみ)。必要なら patience 方式を追加可能 (user 未決定)
- 次の話題 (user): timelag / duration モデルの仕様変更の議論

### タイミングモデルの仕様変更 (2026-12-05 議論中)

- 課題: 現行 timelag/duration はリズム感に欠け、timing_auto_correct (ENUNU plugin) での補正が必須
- 方針 (user 提案): 子音と母音の境界を基準にする。[must] 母音開始 − ノート開始 のモデル、[must] 子音長のモデル、[optional] 直前ノートの長さを参照して子音長を調整
- データ根拠 (nit-song070, CV ノート 2753 個, `.temp/timing/onset_stats.py`): ノート開始からのずれ 子音開始 中央値 −55 ms / IQR 60 ms、母音開始 +20 ms / IQR 40 ms。母音開始のずれ ≈ −32 ms + 0.64 × 子音長。前のノートが短いと子音が短い (72 vs 84 ms)
- 設計案: 2 出力 (母音開始のずれ, 子音長) の note 単位 MDN、境界を直接構成 (rescale 不要)、ノート内の分配のみ既存 duration、子音が前の母音を食う割合に上限 r
- user 決定: 既存と混同しないようモデル名を変更 (名前は未決定) / ENUNU 対応は後で / 先に評価
- [ ] 評価スクリプト `.temp/timing/eval_timing.py` (subagent 作業中): 現行 / 現行+timing_auto_correct / 母音をノート開始に置く baseline を dev+eval で比較 (母音開始誤差, 子音開始・子音長誤差, リズム指標)
