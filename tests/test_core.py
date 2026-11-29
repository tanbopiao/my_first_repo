import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from my_first_repo.core import hello


def test_hello():
    assert "万物起于微" in hello()
