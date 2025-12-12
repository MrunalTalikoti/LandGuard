# LandGuard Hackathon Edition - System Architecture

## Component Connectivity Diagram

```mermaid
graph TD
    A[User Input] --> B[CLI / Demo Script]
    B --> C[Orchestrator]
    C --> D[Anomaly Detection Agent]
    C --> E[Compression Agent]
    C --> F[Storage Agent]
    E --> G[PCC Compression System]
    G --> H[Compressors]
    G --> I[Crypto]
    G --> J[Core]
    G --> K[Detector]
    G --> L[Storage]
    F --> M[IPFS Storage]
    F --> N[Polygon Blockchain]
    D --> O[Fraud Analysis]
    O --> P[Database]
    M --> Q[IPFS Network]
    N --> R[Polygon Amoy Testnet]
```

## Data Flow Explanation

1. **Input**: User provides a land document through CLI or demo script
2. **Orchestration**: The Orchestrator coordinates all agents
3. **Fraud Detection**: Anomaly Detection Agent analyzes the document for fraud patterns
4. **Compression**: Compression Agent uses PCC to compress and encrypt the document
5. **Storage**: Storage Agent stores the document on IPFS and registers it on Polygon
6. **Verification**: Users can verify document authenticity through blockchain

## Key Integration Points

### 1. PCC Integration (compression_bridge.py)
- Bridges LandGuard with PCC compression system
- Handles fallback imports for demo environments
- Manages encryption and compression workflows

### 2. Blockchain Integration (blockchain/)
- Smart contract deployed at: 0x311050c9eC06F57Ad6A5013e8db90038BC6142a2
- Polygon Amoy testnet registration
- IPFS CID storage on blockchain

### 3. Agent Communication
- Agents communicate through the Orchestrator
- Each agent has specific capabilities
- Results are aggregated by the Orchestrator

## File Structure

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
└── setup.py               # Setup script
```

## Quick Commands

```bash
# Install dependencies
pip install -r requirements.txt

# Run demo
python hackathon_demo.py

# Check blockchain balance
cd blockchain && node check-balance.js

# Deploy contract (if needed)
cd blockchain && node final-deploy.js
```