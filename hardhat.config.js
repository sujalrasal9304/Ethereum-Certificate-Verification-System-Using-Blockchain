require("@nomicfoundation/hardhat-toolbox");

// Paste your Sepolia RPC URL (e.g., from Alchemy, Infura, or a public RPC)
const SEPOLIA_RPC_URL = "https://ethereum-sepolia-rpc.publicnode.com";;

// Paste the private key of the MetaMask account that received the Sepolia faucet ETH
// (NEVER commit or share this key publicly!)
const PRIVATE_KEY = "785249fcaa2e392fa7f08fb827e43e13e1e8f50fa930fda5402199f8c8ea6528";

module.exports = {
  solidity: "0.8.20",
  networks: {
    localhost: {
      url: "http://127.0.0.1:8545",
      chainId: 31337,
    },
    sepolia: {
      url: SEPOLIA_RPC_URL,
      accounts: [PRIVATE_KEY],
      chainId: 11155111,
    },
  },
};