import json
from web3 import Web3
from solcx import compile_standard

# Connect to local or testnet
w3 = Web3(Web3.HTTPProvider('http://127.0.0.1:8545'))  # Adjust URL

with open('MedicineRegistry.sol', 'r') as file:
    contract_source_code = file.read()

compiled_sol = compile_standard({
    "language": "Solidity",
    "sources": {"MedicineRegistry.sol": {"content": contract_source_code}},
    "settings": {"outputSelection": {"*": {"*": ["abi", "metadata", "evm.bytecode"]}}},
}, solc_version="0.8.20")

abi = compiled_sol['contracts']['MedicineRegistry.sol']['MedicineRegistry']['abi']
bytecode = compiled_sol['contracts']['MedicineRegistry.sol']['MedicineRegistry']['evm']['bytecode']['object']

# Save ABI for backend use
with open('MedicineRegistryABI.json', 'w') as abi_file:
    json.dump(abi, abi_file)

# Deploy contract
acct = w3.eth.accounts[0]
MedicineRegistry = w3.eth.contract(abi=abi, bytecode=bytecode)
tx_hash = MedicineRegistry.constructor().transact({'from': acct})
tx_receipt = w3.eth.wait_for_transaction_receipt(tx_hash)
print("Contract deployed at:", tx_receipt.contractAddress)

# In production assign roles by calling grantRole with transactions here
