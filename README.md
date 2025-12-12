# LandGuard - Hackathon Edition

This is a simplified version of the LandGuard project for quick setup and demonstration at hackathons.

## Project Overview

LandGuard is an AI-powered land fraud detection system that combines:
1. Machine learning for anomaly detection
2. Document compression and encryption using PCC (Pied Piper Compression)
3. Decentralized storage using IPFS
4. Blockchain verification using Polygon

## Key Components

### 1. Agents System
- `anomaly_detection_agent.py` - Detects fraudulent patterns in land records
- `compression_agent.py` - Handles document compression and encryption
- `storage_agent.py` - Manages IPFS storage and blockchain registration
- `orchestrator.py` - Coordinates all agents in the workflow

### 2. Core Modules
- `compression_bridge.py` - Integrates with PCC compression system

### 3. Blockchain
- `final-deploy.js` - Deploys smart contract to Polygon Amoy testnet
- `check-balance.js` - Checks account balance for deployment

### 4. CLI
- `landguard_cli.py` - Command line interface for the system

## How It Works

1. **Document Ingestion**: System accepts land documents (deeds, approvals, etc.)
2. **Fraud Detection**: AI analyzes documents for anomalies and suspicious patterns
3. **Compression & Encryption**: Documents are compressed and encrypted using PCC
4. **Storage**: Encrypted documents are stored on IPFS
5. **Blockchain Registration**: Document hashes are registered on Polygon blockchain
6. **Verification**: Documents can be verified against blockchain records

## Quick Start

1. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

2. Set up environment variables in `.env` file

3. Run the demo:
   ```
   python hackathon_demo.py
   ```

4. Deploy smart contract (if needed):
   ```
   cd blockchain
   node check-balance.js  # Check if you have test MATIC
   node final-deploy.js   # Deploy contract
   ```

## Smart Contract

The smart contract is already deployed at:
`0x311050c9eC06F57Ad6A5013e8db90038BC6142a2`

You can view it on the explorer:
https://www.oklink.com/amoy/address/0x311050c9eC06F57Ad6A5013e8db90038BC6142a2

## File Structure

```
landguard_hackathon/
├── agents/                 # AI agents for processing
│   ├── anomaly_detection_agent.py
│   ├── compression_agent.py
│   ├── orchestrator.py
│   └── storage_agent.py
├── blockchain/             # Blockchain integration
│   ├── check-balance.js
│   └── final-deploy.js
├── cli/                    # Command line interface
│   └── landguard_cli.py
├── core/                   # Core integration modules
│   └── compression_bridge.py
├── .env                    # Environment configuration
├── hackathon_demo.py       # Main demonstration script
└── requirements.txt        # Python dependencies
```

## Dependencies

- Python 3.8+
- Node.js 14+ (for blockchain deployment)
- Polygon Amoy testnet account with MATIC tokens