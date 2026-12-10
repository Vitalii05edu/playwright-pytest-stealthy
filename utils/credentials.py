from pathlib import Path
import pytest

KEYS_DIR = Path('files/keys')
PASSWORDS_DIR = Path('files/passwords')

def get_pairs():
    key_files = sorted(KEYS_DIR.glob('*.jks'))
    pairs = []

    for key_file in key_files:
        password_file = PASSWORDS_DIR / f'{key_file.stem}.txt'
        pairs.append(pytest.param(key_file, password_file, id=key_file.stem))
    return pairs