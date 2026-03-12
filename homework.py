from web3 import Web3
from typing import Dict, Any


# ============================================================
# TASK: FILL IN WITH YOUR DATA
# ============================================================
# See the provided task document for detailed instructions.
#
# 1. wallet_address    - your Sepolia address (for ownership verification)
# 2. erc20_address     - address of your deployed ERC20 token contract
# 3. erc20_transfer_tx - tx hash of an ERC20 transfer you made
# 4. pool_address      - address of the Uniswap V3 pool you created
# 5. swap_tx           - tx hash of a swap on your pool
# 6. erc721_address    - address of your deployed ERC721 (NFT) contract
# 7. nft_mint_tx       - tx hash of the NFT mint transaction
# ============================================================

STUDENT_DATA = {
    "wallet_address": "0x...",
    "erc20_address": "0x...",
    "erc20_transfer_tx": "0x...",
    "pool_address": "0x...",
    "swap_tx": "0x...",
    "erc721_address": "0x...",
    "nft_mint_tx": "0x...",
}


# ============================================================
# TASK: IMPLEMENT THESE FUNCTIONS
# ============================================================

def get_token_info(w3: Web3, token_address: str) -> Dict[str, Any]:
    """
    Retrieve basic information about an ERC20 token.

    Args:
        w3            - connected Web3 instance (Sepolia)
        token_address - ERC20 contract address

    Returns a dict with keys:
        name         (str) - token name
        symbol       (str) - token symbol
        decimals     (int) - token decimals
        total_supply (int) - total supply in smallest units
    """
    return {
        "name": "",
        "symbol": "",
        "decimals": 0,
        "total_supply": 0,
    }


def get_nft_owner(w3: Web3, nft_address: str, token_id: int) -> str:
    """
    Get the owner address of a specific NFT.

    Args:
        w3          - connected Web3 instance (Sepolia)
        nft_address - ERC721 contract address
        token_id    - NFT token ID

    Returns:
        Owner address as a string (checksummed)
    """
    return "0x..."
