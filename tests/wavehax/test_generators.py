"""Wavehax の generator / discriminator が forward できることを確認する。"""

from pathlib import Path

import pytest
import torch
from hydra.utils import instantiate
from omegaconf import OmegaConf

import wavehax

CONFIG_DIR = Path(wavehax.__file__).parent / 'bin' / 'config'
DEVICE = 'cuda' if torch.cuda.is_available() else 'cpu'
FRAMES = 32


@pytest.mark.parametrize('name', sorted(p.stem for p in (CONFIG_DIR / 'generator').glob('*.yaml')))
def test_generator_forward(name: str) -> None:
    """全 generator config で forward と inference の出力長が正しいことを確認する。"""
    cfg = OmegaConf.load(CONFIG_DIR / 'generator' / f'{name}.yaml')
    model = instantiate(cfg).to(DEVICE)
    cond = torch.randn(2, cfg.in_channels, FRAMES, device=DEVICE)
    f0 = torch.full((2, 1, FRAMES), 220.0, device=DEVICE)

    y, prior = model(cond, f0)
    expected = (2, 1, FRAMES * cfg.hop_length)
    assert y.shape == expected
    assert prior.shape == expected
    assert torch.isfinite(y).all()
    assert model.inference(cond, f0).shape == expected


@pytest.mark.parametrize(
    'name', sorted(p.stem for p in (CONFIG_DIR / 'discriminator').glob('*.yaml'))
)
def test_discriminator_forward(name: str) -> None:
    """全 discriminator config で forward できることを確認する。"""
    cfg = OmegaConf.load(CONFIG_DIR / 'discriminator' / f'{name}.yaml')
    model = instantiate(cfg).to(DEVICE)
    outs, fmaps = model(torch.randn(2, 1, 7680, device=DEVICE))
    assert len(outs) > 0
    assert len(fmaps) > 0
