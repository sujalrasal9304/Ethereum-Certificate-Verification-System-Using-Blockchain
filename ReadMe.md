# CertChain — Ethereum Certificate Verification System

A decentralized web application for issuing and verifying academic or professional certificates on the **Ethereum Sepolia** testnet. Instead of storing large PDFs or images on-chain, CertChain computes a **SHA-256 cryptographic digest** of each file in the browser and anchors that 32-byte fingerprint inside an immutable Solidity smart contract.

## Key Features
- **MetaMask Admin Issuance:** Authorized deployer signs `issueCertificate()` transactions directly via MetaMask (`ethers.js` v6.13.4).
- **Zero-Gas Public Verification:** Anyone can upload a certificate to the Flask backend (`web3.py`) to verify authenticity without needing a wallet or paying gas.
- **Instant Tamper Detection:** Modifying even a single character alters the SHA-256 hash and flags the document as invalid.
- **Access Control & Duplicate Prevention:** `onlyAdmin` modifier restricts issuance to the contract deployer and rejects duplicate certificate hashes on-chain.
- **Dark-Themed UI:** Clean, responsive interface with drag-and-drop file upload and live transaction feedback (block number, gas used, SHA-256 hash).

## Tech Stack
- **Smart Contract:** Solidity `^0.8.20`
- **Blockchain Network:** Ethereum Sepolia Testnet (Chain ID: `11155111`)
- **Development & Deployment:** Hardhat (`hardhat`, `@nomicfoundation/hardhat-toolbox`)
- **Frontend:** HTML/CSS/JS, Web Crypto API (SHA-256), `ethers.js` v6.13.4, MetaMask
- **Backend:** Python, Flask, `web3.py`
- **RPC Provider:** PublicNode (`https://ethereum-sepolia-rpc.publicnode.com`)

## Project Structure
```text
cert-verify-demo/
├── contracts/CertificateRegistry.sol   # Smart contract logic & storage
├── scripts/deploy.js                   # Deploys contract & writes contract_data.json
├── templates/index.html                # Dark UI + MetaMask (ethers.js) integration
├── app.py                              # Flask backend web3.py verification route
├── hardhat.config.js                   # Solidity 0.8.20 & Sepolia network config
├── contract_data.json                  # Auto-generated contract address + ABI
└── README.md
```

## Live Contract (Ethereum Sepolia)
- **Contract Address:** `0x85b35b609301Ec6FD603A7331D65d4E8D22b4B58`
- **Explorer:** https://sepolia.etherscan.io/address/0x85b35b609301Ec6FD603A7331D65d4E8D22b4B58

## How to Run Locally

### 1. Clone the repository
```bash
git clone
