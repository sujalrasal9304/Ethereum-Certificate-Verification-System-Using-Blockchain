const hre = require("hardhat");
const fs = require("fs");

async function main() {
  const Registry = await hre.ethers.getContractFactory("CertificateRegistry");
  const registry = await Registry.deploy();
  await registry.waitForDeployment();

  const address = await registry.getAddress();
  const artifact = await hre.artifacts.readArtifact("CertificateRegistry");

  // Save contract address and ABI so Python/Flask can load them automatically
  fs.writeFileSync(
    "contract_data.json",
    JSON.stringify({ address: address, abi: artifact.abi }, null, 2)
  );

  console.log("CertificateRegistry deployed to:", address);
}

main().catch((error) => {
  console.error(error);
  process.exitCode = 1;
});