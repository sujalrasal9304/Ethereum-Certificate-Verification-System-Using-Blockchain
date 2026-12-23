import hashlib
import json
from flask import Flask, render_template, request
from web3 import Web3

app = Flask(__name__)

# Connect to local Hardhat node
# Connect to Ethereum Sepolia testnet
w3 = Web3(Web3.HTTPProvider("https://ethereum-sepolia-rpc.publicnode.com"))

# Load deployed contract address and ABI
with open("contract_data.json", "r") as f:
    contract_data = json.load(f)

contract = w3.eth.contract(
    address=contract_data["address"],
    abi=contract_data["abi"]
)


def get_file_hash(file_bytes: bytes) -> bytes:
    """Returns 32-byte SHA-256 digest for Solidity bytes32."""
    return hashlib.sha256(file_bytes).digest()


@app.route("/", methods=["GET"])
def index():
    return render_template("index.html", contract_data=contract_data)


@app.route("/verify", methods=["POST"])
def verify():
    file = request.files.get("certificate")
    if not file:
        return render_template(
            "index.html",
            contract_data=contract_data,
            verify_error="Please upload a certificate file."
        )

    file_hash = get_file_hash(file.read())
    exists, student_name, course_name, issue_date = contract.functions.verifyCertificate(file_hash).call()

    if exists:
        return render_template(
            "index.html",
            contract_data=contract_data,
            verify_result={
                "valid": True,
                "student_name": student_name,
                "course_name": course_name,
                "issue_date": issue_date,
                "hash": f"0x{file_hash.hex()}"
            }
        )
    else:
        return render_template(
            "index.html",
            contract_data=contract_data,
            verify_result={"valid": False, "hash": f"0x{file_hash.hex()}"}
        )


if __name__ == "__main__":
    app.run(debug=True, port=5000)