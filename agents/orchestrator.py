"""
Workflow Orchestrator
Coordinates the autonomous agents for complete document processing workflow
"""

import asyncio
import uuid
from typing import List, Dict, Any
from datetime import datetime

from .base_agent import BaseAgent
from .anomaly_detection_agent import AnomalyDetectionAgent
from .compression_agent import CompressionAgent
from .storage_agent import StorageAgent

class WorkflowOrchestrator:
    """Orchestrate the complete document processing workflow through autonomous agents"""
    
    def __init__(self, encryption_password: str = "landguard_default"):
        self.agents: List[BaseAgent] = [
            AnomalyDetectionAgent(),
            CompressionAgent(password=encryption_password),
            StorageAgent()
        ]
        self.workflow_history = []
        self.created_at = datetime.utcnow()
    
    async def process_document(self, file_path: str) -> Dict[str, Any]:
        """Process a document through the complete agentic workflow"""
        workflow_id = str(uuid.uuid4())
        workflow_start = asyncio.get_event_loop().time()
        
        print(f"🚀 LANDGUARD AUTONOMOUS WORKFLOW")
        print("=" * 40)
        print(f"📄 Document: {file_path}")
        print(f"🆔 Workflow ID: {workflow_id}")
        print(f"⏱️  Start Time: {self.created_at.strftime('%Y-%m-%d %H:%M:%S')} UTC")
        
        # Step 1: Anomaly Detection
        print(f"\n🕵️ STEP 1: FRAUD DETECTION")
        print("-" * 25)
        
        anomaly_agent = self._get_agent("anomaly_detector")
        anomaly_task = {
            "file_path": file_path
        }
        
        anomaly_result = await anomaly_agent.process(anomaly_task)
        
        # Add success flag for consistency
        anomaly_result["success"] = True
        
        if anomaly_result.get("success"):
            risk_score = anomaly_result.get("risk_score", 0)
            anomalies = anomaly_result.get("anomalies", [])
            
            print(f"✅ Analysis complete")
            print(f"📊 Risk Score: {risk_score}/10")
            print(f"⚠️  Anomalies: {len(anomalies)} detected")
            
            if anomalies:
                for anomaly in anomalies[:3]:  # Show first 3 anomalies
                    print(f"   • {anomaly.get('description', anomaly.get('type', 'Unknown anomaly'))}")
                if len(anomalies) > 3:
                    print(f"   • ... and {len(anomalies) - 3} more")
        else:
            print(f"❌ Analysis failed: {anomaly_result.get('error')}")
            
        # Step 2: Compression and Encryption
        print(f"\n🔐 STEP 2: SECURITY PROCESSING")
        print("-" * 25)
        
        compression_agent = self._get_agent("compression_agent")
        compression_task = {
            "file_path": file_path,
            "risk_score": anomaly_result.get("risk_score", 5.0),
            "anomalies": anomaly_result.get("anomalies", [])
        }
        
        compression_result = await compression_agent.process(compression_task)
        
        # Add success flag if missing
        if "success" not in compression_result:
            compression_result["success"] = compression_result.get("output_path") is not None
        
        if compression_result.get("success"):
            print(f"✅ Compression successful")
            print(f"📁 Output: {compression_result.get('output_path')}")
            print(f"📊 Ratio: {compression_result.get('compression_ratio', 1.0)}x")
            print(f"🛡️ Method: {compression_result.get('method')}")
        else:
            print(f"❌ Compression failed: {compression_result.get('error')}")
            
        # Step 3: Storage on IPFS and Blockchain
        print(f"\n🌐 STEP 3: DISTRIBUTED STORAGE")
        print("-" * 25)
        
        storage_agent = self._get_agent("storage_agent")
        storage_task = {
            "file_path": compression_result.get("output_path", file_path),
            "original_file": file_path
        }
        
        storage_result = await storage_agent.process(storage_task)
        
        # Print storage results
        ipfs_result = storage_result.get("ipfs", {})
        blockchain_result = storage_result.get("blockchain", {})
        
        if ipfs_result.get("success"):
            print(f"✅ IPFS Upload Successful")
            print(f"🔗 CID: {ipfs_result.get('cid')}")
            print(f"🌐 Nodes: {ipfs_result.get('nodes')} nodes")
        else:
            print(f"❌ IPFS Upload Failed: {ipfs_result.get('error')}")
            
        if blockchain_result.get("success"):
            print(f"✅ Blockchain Registration Successful")
            print(f"🔗 TX: {blockchain_result.get('transaction_hash')[:16]}...")
            print(f"⛓️ Network: {blockchain_result.get('network')}")
            
            # Show explorer link for real transactions
            method = blockchain_result.get('method', '')
            if 'REAL' in method.upper():
                tx_hash = blockchain_result.get('transaction_hash')
                if tx_hash.startswith('0x'):
                    # Use the polygon handler's explorer URL method
                    try:
                        from ..Blockchain.blockchain.polygon_handler import PolygonHandler
                        handler = PolygonHandler()
                        explorer_url = handler.get_explorer_url(tx_hash)
                        print(f"🔍 Explorer: {explorer_url}")
                    except:
                        # Fallback to direct URL construction
                        explorer_url = f"https://mumbai.polygonscan.com/tx/{tx_hash}"
                        print(f"🔍 Explorer: {explorer_url}")
        else:
            print(f"❌ Blockchain Registration Failed: {blockchain_result.get('error')}")
            
        # Compile final results
        workflow_duration = asyncio.get_event_loop().time() - workflow_start
        final_result = {
            "workflow_id": workflow_id,
            "file_path": file_path,
            "anomaly_detection": anomaly_result,
            "compression": compression_result,
            "storage": storage_result,
            "duration_seconds": round(workflow_duration, 2),
            "timestamp": asyncio.get_event_loop().time()
        }
        
        self.workflow_history.append(final_result)
        
        # Print final summary
        print(f"\n✅ WORKFLOW COMPLETE")
        print("=" * 20)
        print(f"⏱️ Duration: {final_result['duration_seconds']}s")
        
        if ipfs_result.get("success") and blockchain_result.get("success"):
            print(f"🔒 Document secured on blockchain")
            print(f"🆔 Verification CID: {ipfs_result.get('cid')}")
            print(f"📝 TX: {blockchain_result.get('transaction_hash')}")
            
            # Show explorer link for real transactions
            method = blockchain_result.get('method', '')
            if 'REAL' in method.upper():
                tx_hash = blockchain_result.get('transaction_hash')
                if tx_hash.startswith('0x'):
                    # Use the polygon handler's explorer URL method
                    try:
                        from ..Blockchain.blockchain.polygon_handler import PolygonHandler
                        handler = PolygonHandler()
                        explorer_url = handler.get_explorer_url(tx_hash)
                        print(f"🌐 View on Explorer: {explorer_url}")
                    except:
                        # Fallback to direct URL construction
                        explorer_url = f"https://mumbai.polygonscan.com/tx/{tx_hash}"
                        print(f"🌐 View on Explorer: {explorer_url}")
            
        print(f"\n🔍 VERIFICATION COMMAND:")
        print(f"landguard-agents verify {ipfs_result.get('cid', 'CID_NOT_AVAILABLE')}")
        
        return final_result
        
    def _get_agent(self, agent_name: str) -> BaseAgent:
        """Get agent by name"""
        for agent in self.agents:
            if agent.name == agent_name:
                return agent
        raise ValueError(f"Agent {agent_name} not found")
        
    def get_agent_status(self) -> Dict[str, Any]:
        """Get status of all agents"""
        return {
            agent.name: agent.get_status() for agent in self.agents
        }
        
    def verify_document(self, cid: str) -> Dict[str, Any]:
        """Verify a document using the storage agent"""
        storage_agent = self._get_agent("storage_agent")
        return storage_agent.verify_document(cid)

# Convenience function for easy use
async def process_land_document(file_path: str) -> Dict[str, Any]:
    """Convenience function to process a land document"""
    orchestrator = WorkflowOrchestrator()
    return await orchestrator.process_document(file_path)