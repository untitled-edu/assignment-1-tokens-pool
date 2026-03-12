# Assignment 1 - Deploy Tokens & Create Uniswap Pool

## Objective

Learn to deploy smart contracts (ERC20 and ERC721), create a liquidity pool on Uniswap V3, and interact with them programmatically using web3.py.

**Detailed task description is provided in the accompanying document.**

## Steps

### 1. Deploy Your ERC20 Token

Deploy an ERC20 token contract on Sepolia. You can use [Remix IDE](https://remix.ethereum.org/) with [OpenZeppelin Contracts](https://wizard.openzeppelin.com/).

Save the **contract address** after deployment.

### 2. Make an ERC20 Transfer

Transfer some of your tokens to another address (can be your second wallet).

Save the **transaction hash**.

### 3. Create a Uniswap V3 Pool

Create a liquidity pool on Uniswap V3 (Sepolia) pairing your ERC20 token with WETH.

- Uniswap V3 App: https://app.uniswap.org/
- Make sure you're on Sepolia network

Save the **pool address**.

### 4. Execute a Swap

Perform a swap on your pool.

Save the **swap transaction hash**.

### 5. Deploy Your ERC721 (NFT) Contract

Deploy an ERC721 contract on Sepolia.

Save the **contract address**.

### 6. Mint an NFT

Mint a token from your NFT contract.

Save the **mint transaction hash**.

### 7. Fill in `STUDENT_DATA` in `homework.py`

```python
STUDENT_DATA = {
    "wallet_address": "0xYOUR_ADDRESS",
    "erc20_address": "0xYOUR_ERC20_CONTRACT",
    "erc20_transfer_tx": "0xTRANSFER_TX_HASH",
    "pool_address": "0xYOUR_POOL_ADDRESS",
    "swap_tx": "0xSWAP_TX_HASH",
    "erc721_address": "0xYOUR_NFT_CONTRACT",
    "nft_mint_tx": "0xMINT_TX_HASH",
}
```

### 8. Implement Functions in `homework.py`

Implement `get_token_info()` and `get_nft_owner()` functions.

### 9. Test Locally

```bash
pip install -r requirements.txt
pytest tests/test_visible.py -v
```

### 10. Submit Your Solution

```bash
git add homework.py
git commit -m "solution"
git push
```

After `push`, autograding will run. Check results in the **Actions** tab.

## Grading Criteria

| Points | Condition |
|--------|-----------|
| 1 | Wallet address is valid with balance |
| 3 | ERC20 token deployed (valid contract with standard methods) |
| 2 | ERC20 transfer transaction is valid |
| 3 | Uniswap V3 pool created with your token |
| 3 | Swap transaction executed on the pool |
| 3 | ERC721 contract deployed (valid NFT contract) |
| 2 | NFT mint transaction is valid |
| 3 | `get_token_info()` works correctly |
| 2 | `get_nft_owner()` works correctly |
| **22** | **Total** |

## Useful Links

- [web3.py docs](https://web3py.readthedocs.io/)
- [OpenZeppelin Contracts Wizard](https://wizard.openzeppelin.com/)
- [Remix IDE](https://remix.ethereum.org/)
- [Uniswap V3 Docs](https://docs.uniswap.org/contracts/v3/overview)
- [Sepolia Etherscan](https://sepolia.etherscan.io/)
