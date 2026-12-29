from pathlib import Path

import pytest

from train import train

DATA = Path(__file__).resolve().parent.parent / "data" / "wine.csv"


@pytest.fixture(scope="session")
def model_dir(tmp_path_factory):
    out = tmp_path_factory.mktemp("model")
    train(DATA, out)
    return out
