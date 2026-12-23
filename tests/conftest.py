# SPDX-License-Identifier: BSD-3-Clause
# Copyright (c) 2026 Fábio P. Fortkamp

import importlib.util
import sys
from pathlib import Path
from types import ModuleType

import pytest

SCRIPT = Path(__file__).parents[1] / 'scripts' / 'fetch_v29_data.py'


@pytest.fixture(scope='session')
def fetch_v29_data() -> ModuleType:
    """The data-fetch script, imported as a module."""
    spec = importlib.util.spec_from_file_location('fetch_v29_data', SCRIPT)
    assert spec is not None
    assert spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module  # dataclasses look their module up here
    spec.loader.exec_module(module)
    return module
