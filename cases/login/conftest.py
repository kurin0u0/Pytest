import pytest

@pytest.fixture(scope="package", autouse=True)
def setup_emptyEnv():
    print("\n=== setup_emptyEnv: Setting up empty environment for login tests ===")
    yield
    print("\n=== teardown_emptyEnv: Tearing down empty environment for login tests ===")