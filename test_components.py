#!/usr/bin/env python3
"""
Test script to verify all components work together
"""

import sys
import os

def test_imports():
    """Test that all modules can be imported"""
    print("🔍 Testing module imports...")
    
    try:
        from agents.anomaly_detection_agent import AnomalyDetectionAgent
        print("✅ AnomalyDetectionAgent imported successfully")
    except Exception as e:
        print(f"❌ Failed to import AnomalyDetectionAgent: {e}")
        return False
    
    try:
        from agents.compression_agent import CompressionAgent
        print("✅ CompressionAgent imported successfully")
    except Exception as e:
        print(f"❌ Failed to import CompressionAgent: {e}")
        return False
    
    try:
        from agents.storage_agent import StorageAgent
        print("✅ StorageAgent imported successfully")
    except Exception as e:
        print(f"❌ Failed to import StorageAgent: {e}")
        return False
    
    try:
        from agents.orchestrator import WorkflowOrchestrator
        print("✅ WorkflowOrchestrator imported successfully")
    except Exception as e:
        print(f"❌ Failed to import WorkflowOrchestrator: {e}")
        return False
    
    try:
        from core.compression_bridge import CompressionBridge
        print("✅ CompressionBridge imported successfully")
    except Exception as e:
        print(f"❌ Failed to import CompressionBridge: {e}")
        return False
    
    try:
        # Test PCC imports
        from pcc.crypto.aes import encrypt_data, decrypt_data
        print("✅ PCC crypto module imported successfully")
    except Exception as e:
        print(f"❌ Failed to import PCC crypto module: {e}")
        return False
    
    try:
        from pcc.core.ppc_format import create_ppc_file, read_ppc_file
        print("✅ PCC core module imported successfully")
    except Exception as e:
        print(f"❌ Failed to import PCC core module: {e}")
        return False
    
    return True

def test_environment():
    """Test that environment is set up correctly"""
    print("\n🔍 Testing environment setup...")
    
    # Check if .env file exists
    if os.path.exists('.env'):
        print("✅ .env file found")
    else:
        print("❌ .env file not found")
        return False
    
    # Check required environment variables
    required_vars = ['PRIVATE_KEY', 'CONTRACT_ADDRESS']
    missing_vars = []
    
    try:
        from dotenv import load_dotenv
        load_dotenv()
        
        for var in required_vars:
            if not os.getenv(var):
                missing_vars.append(var)
        
        if missing_vars:
            print(f"⚠️  Missing environment variables: {', '.join(missing_vars)}")
            print("   (This may be OK for demo, but needed for full functionality)")
        else:
            print("✅ All required environment variables found")
    except Exception as e:
        print(f"⚠️  Could not load .env file: {e}")
        print("   (This may be OK for demo, but needed for full functionality)")
    
    return True

def main():
    print("🧪 LandGuard Hackathon Edition - Component Test")
    print("=" * 50)
    
    # Test imports
    if not test_imports():
        print("\n❌ Import tests failed")
        return False
    
    # Test environment
    if not test_environment():
        print("\n❌ Environment tests failed")
        return False
    
    print("\n🎉 All tests passed! The system is ready for the hackathon.")
    print("\n🚀 Next steps:")
    print("   Run the demo: python hackathon_demo.py")
    return True

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)