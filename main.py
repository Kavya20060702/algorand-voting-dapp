from algosdk.v2client import algod
from algosdk import account, mnemonic

# Connect to Algorand TestNet
algod_address = "https://testnet-api.algonode.cloud"
algod_token = ""

client = algod.AlgodClient(algod_token, algod_address)

# Generate a new account (for demo)
private_key, address = account.generate_account()

print("Address:", address)
print("Private Key:", private_key)

# Check account balance
account_info = client.account_info(address)
print("Balance:", account_info.get("amount"), "microAlgos")