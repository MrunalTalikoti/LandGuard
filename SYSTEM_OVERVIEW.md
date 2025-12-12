# LandGuard Hackathon Edition - Complete System Overview

## 🚀 Quick Start

1. **Setup**: Run `python setup.py` to install dependencies
2. **Test**: Run `python test_components.py` to verify installation
3. **Demo**: Run `python hackathon_demo.py` to see the full workflow
4. **CLI**: Use `python cli/landguard_cli.py` for interactive use

## 🏗️ System Architecture

### Core Components

1. **Agents System** (`agents/`)
   - **AnomalyDetectionAgent**: AI-powered fraud detection
   - **CompressionAgent**: Document compression and encryption using PCC
   - **StorageAgent**: IPFS storage and blockchain registration
   - **Orchestrator**: Coordinates all agents in workflow

2. **PCC Compression** (`pcc/`)
   - **Compressors**: Document compression algorithms
   - **Crypto**: AES-256-GCM encryption
   - **Core**: PPC file format handling
   - **Detector**: File type detection
   - **Storage**: IPFS integration

3. **Blockchain Integration** (`blockchain/`)
   - **Smart Contract**: Deployed at `0x311050c9eC06F57Ad6A5013e8db90038BC6142a2`
   - **Network**: Polygon Amoy Testnet
   - **Tools**: Deployment and balance checking scripts

### Data Flow

```
[Document Input] 
      ↓
[Anomaly Detection Agent] → Fraud Analysis
      ↓
[Compression Agent] → PCC Compression & Encryption
      ↓
[Storage Agent] → IPFS Storage + Blockchain Registration
      ↓
[Verification] ← Blockchain Explorer
```

## 🔧 Key Integrations

### 1. PCC Integration (`core/compression_bridge.py`)
- Bridges LandGuard with PCC compression system
- Handles fallback imports for demo environments
- Manages encryption and compression workflows

### 2. Blockchain Integration (`blockchain/`)
- Smart contract already deployed at: `0x311050c9eC06F57Ad6A5013e8db90038BC6142a2`
- Polygon Amoy testnet registration
- IPFS CID storage on blockchain

### 3. Agent Communication
- Agents communicate through the Orchestrator
- Each agent has specific capabilities
- Results are aggregated by the Orchestrator

## 📁 File Structure

```
landguard_hackathon/
├── agents/                 # AI processing agents
│   ├── anomaly_detection_agent.py
│   ├── compression_agent.py
│   ├── orchestrator.py
│   └── storage_agent.py
├── blockchain/             # Blockchain integration
│   ├── check-balance.js
│   └── final-deploy.js
├── cli/                    # Command line interface
│   └── landguard_cli.py
├── core/                   # Core integration
│   └── compression_bridge.py
├── pcc/                    # Pied Piper Compression
│   ├── compressors/
│   ├── core/
│   ├── crypto/
│   ├── detector/
│   └── storage/
├── .env                    # Configuration
├── hackathon_demo.py       # Main demo script
├── requirements.txt        # Dependencies
├── setup.py               # Setup script
├── test_components.py     # Component test script
└── sample_document.txt    # Sample document
```

## 🧪 Testing the System

1. **Component Test**: 
   ```bash
   python test_components.py
   ```

2. **Full Demo**:
   ```bash
   python hackathon_demo.py
   ```

3. **Interactive CLI**:
   ```bash
   python cli/landguard_cli.py
   ```

4. **Blockchain Verification**:
   ```bash
   cd blockchain
   node check-balance.js
   ```

## 🌐 Blockchain Details

- **Network**: Polygon Amoy Testnet
- **Smart Contract**: `0x311050c9eC06F57Ad6A5013e8db90038BC6142a2`
- **Explorer**: https://www.oklink.com/amoy/address/0x311050c9eC06F57Ad6A5013e8db90038BC6142a2
- **Test MATIC**: Available from https://faucet.polygon.technology/

## 🎯 Hackathon Presentation Features 

1. **AI Fraud Detection**: Real-time anomaly detection with risk scoring
2. **Document Compression**: PCC integration with fallback mechanisms
3. **Military-grade Encryption**: AES-256-GCM encryption
4. **Decentralized Storage**: IPFS content addressing
5. **Blockchain Verification**: Immutable record registration
6. **Agentic Workflow**: Self-orchestrating document processing

## 🛠️ Troubleshooting 

1. **Import Errors**: Run `python test_components.py` to identify issues
2. **Blockchain Issues**: Check balance with `node blockchain/check-balance.js`
3. **PCC Issues**: Verify PCC modules with compression bridge
4. **Environment Issues**: Check `.env` file for required variables

## 📞 Support

For hackathon support, refer to:
- `README.md` for detailed instructions
- `ARCHITECTURE.md` for system diagrams
- `hackathon_demo.py` for complete workflow example