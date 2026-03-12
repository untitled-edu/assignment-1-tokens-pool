"""
Visible tests - you can run them locally:
    pytest tests/test_visible.py -v
"""

from homework import get_token_info, get_nft_owner, STUDENT_DATA


def test_get_token_info_exists():
    """get_token_info must exist and be callable."""
    assert callable(get_token_info)


def test_get_nft_owner_exists():
    """get_nft_owner must exist and be callable."""
    assert callable(get_nft_owner)


def test_student_data_has_required_fields():
    """STUDENT_DATA must contain all required keys."""
    required_keys = {
        "wallet_address",
        "erc20_address",
        "erc20_transfer_tx",
        "pool_address",
        "swap_tx",
        "erc721_address",
        "nft_mint_tx",
    }
    missing = required_keys - set(STUDENT_DATA.keys())
    assert not missing, f"Missing keys in STUDENT_DATA: {missing}"


def test_get_token_info_signature():
    """get_token_info must accept (w3, token_address) parameters."""
    import inspect

    sig = inspect.signature(get_token_info)
    params = list(sig.parameters.keys())
    assert len(params) >= 2, "get_token_info must accept at least 2 parameters (w3, token_address)"


def test_get_nft_owner_signature():
    """get_nft_owner must accept (w3, nft_address, token_id) parameters."""
    import inspect

    sig = inspect.signature(get_nft_owner)
    params = list(sig.parameters.keys())
    assert len(params) >= 3, "get_nft_owner must accept at least 3 parameters (w3, nft_address, token_id)"
