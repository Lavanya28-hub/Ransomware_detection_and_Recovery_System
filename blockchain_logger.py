from web3 import Web3
import json
import hashlib

# Connect to Ganache
ganache_url = "http://127.0.0.1:7545"
web3 = Web3(Web3.HTTPProvider(ganache_url))

# Check connection
if web3.is_connected():
    print("Connected to Blockchain")
else:
    print("Connection Failed")

# Your account details
account = "0xA698C42d5138173054CfA3429823e7683BD274e4"
private_key = "0xaef8b77578bc6fe4d6819b104424b55a6ba9f1fb8d52911e7f40f0477ae09099"   # 🔐 Keep this safe

# Contract details
contract_address = "0x2bB3A38220c26Cd84a4d8d422783089d7E519811"

abi = json.loads("""[
	{
		"anonymous": false,
		"inputs": [
			{
				"indexed": false,
				"internalType": "uint256",
				"name": "id",
				"type": "uint256"
			},
			{
				"indexed": false,
				"internalType": "string",
				"name": "detectionType",
				"type": "string"
			},
			{
				"indexed": false,
				"internalType": "string",
				"name": "modelUsed",
				"type": "string"
			},
			{
				"indexed": false,
				"internalType": "string",
				"name": "fileName",
				"type": "string"
			},
			{
				"indexed": false,
				"internalType": "string",
				"name": "logHash",
				"type": "string"
			},
			{
				"indexed": false,
				"internalType": "uint256",
				"name": "timestamp",
				"type": "uint256"
			}
		],
		"name": "IncidentRecorded",
		"type": "event"
	},
	{
		"inputs": [
			{
				"internalType": "string",
				"name": "_detectionType",
				"type": "string"
			},
			{
				"internalType": "string",
				"name": "_modelUsed",
				"type": "string"
			},
			{
				"internalType": "string",
				"name": "_fileName",
				"type": "string"
			},
			{
				"internalType": "string",
				"name": "_logHash",
				"type": "string"
			}
		],
		"name": "recordIncident",
		"outputs": [],
		"stateMutability": "nonpayable",
		"type": "function"
	},
	{
		"inputs": [
			{
				"internalType": "string",
				"name": "_name",
				"type": "string"
			},
			{
				"internalType": "string",
				"name": "_email",
				"type": "string"
			},
			{
				"internalType": "string",
				"name": "_organization",
				"type": "string"
			}
		],
		"name": "registerUser",
		"outputs": [],
		"stateMutability": "nonpayable",
		"type": "function"
	},
	{
		"anonymous": false,
		"inputs": [
			{
				"indexed": false,
				"internalType": "address",
				"name": "user",
				"type": "address"
			},
			{
				"indexed": false,
				"internalType": "string",
				"name": "name",
				"type": "string"
			}
		],
		"name": "UserRegistered",
		"type": "event"
	},
	{
		"inputs": [
			{
				"internalType": "address",
				"name": "user",
				"type": "address"
			}
		],
		"name": "getUser",
		"outputs": [
			{
				"internalType": "string",
				"name": "",
				"type": "string"
			},
			{
				"internalType": "string",
				"name": "",
				"type": "string"
			},
			{
				"internalType": "string",
				"name": "",
				"type": "string"
			},
			{
				"internalType": "bool",
				"name": "",
				"type": "bool"
			}
		],
		"stateMutability": "view",
		"type": "function"
	},
	{
		"inputs": [],
		"name": "incidentCount",
		"outputs": [
			{
				"internalType": "uint256",
				"name": "",
				"type": "uint256"
			}
		],
		"stateMutability": "view",
		"type": "function"
	},
	{
		"inputs": [
			{
				"internalType": "uint256",
				"name": "",
				"type": "uint256"
			}
		],
		"name": "incidents",
		"outputs": [
			{
				"internalType": "uint256",
				"name": "id",
				"type": "uint256"
			},
			{
				"internalType": "string",
				"name": "detectionType",
				"type": "string"
			},
			{
				"internalType": "string",
				"name": "modelUsed",
				"type": "string"
			},
			{
				"internalType": "string",
				"name": "fileName",
				"type": "string"
			},
			{
				"internalType": "string",
				"name": "logHash",
				"type": "string"
			},
			{
				"internalType": "uint256",
				"name": "timestamp",
				"type": "uint256"
			}
		],
		"stateMutability": "view",
		"type": "function"
	},
	{
		"inputs": [
			{
				"internalType": "address",
				"name": "user",
				"type": "address"
			}
		],
		"name": "isUserRegistered",
		"outputs": [
			{
				"internalType": "bool",
				"name": "",
				"type": "bool"
			}
		],
		"stateMutability": "view",
		"type": "function"
	},
	{
		"inputs": [
			{
				"internalType": "address",
				"name": "",
				"type": "address"
			}
		],
		"name": "users",
		"outputs": [
			{
				"internalType": "string",
				"name": "name",
				"type": "string"
			},
			{
				"internalType": "string",
				"name": "email",
				"type": "string"
			},
			{
				"internalType": "string",
				"name": "organization",
				"type": "string"
			},
			{
				"internalType": "bool",
				"name": "isRegistered",
				"type": "bool"
			}
		],
		"stateMutability": "view",
		"type": "function"
	}
]""")

contract = web3.eth.contract(address=contract_address, abi=abi)

# ---------------------------------------------------------
# 🔐 1️⃣ REGISTER USER
# ---------------------------------------------------------

import os

# ---------------------------------------------------------
# 🔐 1️⃣ REGISTER USER
# ---------------------------------------------------------

def register_user(name, email, organization):

    nonce = web3.eth.get_transaction_count(account)

    transaction = contract.functions.registerUser(
        name,
        email,
        organization
    ).build_transaction({
        'chainId': 1337,
        'from': account,
        'nonce': nonce,
        'gas': 3000000,
        'gasPrice': web3.to_wei('20', 'gwei')
    })

    signed_tx = web3.eth.account.sign_transaction(transaction, private_key)
    tx_hash = web3.eth.send_raw_transaction(signed_tx.raw_transaction)

    return web3.to_hex(tx_hash)

# ---------------------------------------------------------
# ✅ 2️⃣ CHECK IF USER IS REGISTERED
# ---------------------------------------------------------

def is_user_registered():

    return contract.functions.isUserRegistered(account).call()

# ---------------------------------------------------------
# 🚨 3️⃣ LOG INCIDENT (WITH ACCESS CONTROL)
# ---------------------------------------------------------

def log_incident(detection_type, model_used, file_name, full_log):

    print("Inside log_incident function")

    # 🔐 CHECK REGISTRATION FIRST
    if not is_user_registered():
        print("Access Denied: User not registered!")
        return "Access Denied"

    # Create SHA256 hash of log
    log_hash = hashlib.sha256(full_log.encode()).hexdigest()

    nonce = web3.eth.get_transaction_count(account)

    transaction = contract.functions.recordIncident(
        detection_type,
        model_used,
        file_name,
        log_hash
    ).build_transaction({
        'chainId': 1337,
        'from': account,
        'nonce': nonce,
        'gas': 3000000,
        'gasPrice': web3.to_wei('20', 'gwei')
    })

    signed_tx = web3.eth.account.sign_transaction(transaction, private_key)
    tx_hash = web3.eth.send_raw_transaction(signed_tx.raw_transaction)

    print("Incident Recorded. Tx Hash:", web3.to_hex(tx_hash))

    return web3.to_hex(tx_hash)


def get_user_details():

    return contract.functions.getUser(account).call()