"""合成音声で wavehax の CLI パイプライン (特徴抽出 → 統計量 → 学習 → 推論) を通す。"""

import subprocess
import sys
from pathlib import Path

import numpy as np
import pytest
import soundfile as sf

SR = 24000
SPLITS = {'train_no_dev': 6, 'dev': 2, 'eval_mid': 2}


def make_wav(path: Path, f0: float, rng: np.random.Generator) -> None:
    """ビブラート付きの調波音を書き出す。"""
    t = np.arange(int(SR * 1.5)) / SR
    inst_f0 = f0 * (1 + 0.02 * np.sin(2 * np.pi * 5 * t))
    phase = 2 * np.pi * np.cumsum(inst_f0) / SR
    x = sum(np.sin(k * phase) / k for k in range(1, 8))
    x = 0.3 * x / np.abs(x).max() + 0.003 * rng.standard_normal(len(t))
    path.parent.mkdir(parents=True, exist_ok=True)
    sf.write(path, x.astype(np.float32), SR)


def cli(name: str, *args: str, cwd: Path) -> None:
    """Wavehax の console script を venv から実行する。"""
    exe = Path(sys.executable).parent / f'wavehax-{name}'
    subprocess.run([str(exe), *args], cwd=cwd, check=True)


@pytest.mark.slow
def test_pipeline(tmp_path: Path) -> None:
    """全工程がエラーなく完了し、推論音声が出力されることを確認する。"""
    rng = np.random.default_rng(0)
    (tmp_path / 'data' / 'scp').mkdir(parents=True)
    (tmp_path / 'data' / 'list').mkdir()
    all_paths = []
    for split, n in SPLITS.items():
        paths = [f'data/ver1/spk001/style/wav/{split}_{i}.wav' for i in range(n)]
        for p in paths:
            make_wav(tmp_path / p, rng.uniform(150, 400), rng)
        (tmp_path / 'data' / 'scp' / f'{split}.scp').write_text('\n'.join(paths) + '\n')
        all_paths += paths
    (tmp_path / 'data' / 'scp' / 'all.scp').write_text('\n'.join(all_paths) + '\n')

    for split in SPLITS:
        cli('extract-features', f'audio_scp=data/scp/{split}.scp', cwd=tmp_path)
    cli(
        'compute-statistics',
        'filepath_list=data/list/train_no_dev.list',
        'save_path=data/stats/train_no_dev.joblib',
        cwd=tmp_path,
    )
    steps = 4
    common = ['generator=wavehax.v1', 'data=jvs', 'out_dir=exp/wavehax']
    cli(
        'train',
        *common,
        'discriminator=univnet',
        'train=wavehax',
        f'train.train_max_steps={steps}',
        f'train.save_interval_steps={steps}',
        'train.eval_interval_steps=2',
        'train.log_interval_steps=2',
        'data.batch_size=2',
        'data.num_workers=0',
        cwd=tmp_path,
    )
    cli('decode', *common, f'ckpt_steps={steps}', cwd=tmp_path)

    wavs = list((tmp_path / 'exp' / 'wavehax' / 'wav' / str(steps)).rglob('*.wav'))
    assert len(wavs) == SPLITS['eval_mid']
    y, sr = sf.read(wavs[0])
    assert sr == SR
    assert np.isfinite(y).all()
