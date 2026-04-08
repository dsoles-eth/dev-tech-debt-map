import pytest
from unittest.mock import patch, MagicMock
import churn_calculator

# Sample data fixtures
@pytest.fixture
def sample_history():
    return [
        {"file": "src/main.py", "timestamp": "2023-01-01", "action": "modified"},
        {"file": "src/main.py", "timestamp": "2023-01-02", "action": "modified"},
        {"file": "src/utils.py", "timestamp": "2023-01-01", "action": "created"},
        {"file": "tests/test_main.py", "timestamp": "2023-01-03", "action": "modified"},
    ]

@pytest.fixture
def sample_churn_map():
    return {
        "src/main.py": 2,
        "src/utils.py": 1,
        "tests/test_main.py": 1,
    }

@pytest.fixture
def mocked_response():
    mock = MagicMock()
    mock.json.return_value = {
        "repo": "example/repo",
        "comm