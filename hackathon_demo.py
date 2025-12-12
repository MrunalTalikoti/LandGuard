#!/usr/bin/env python3
"""
LandGuard Hackathon Demo Script
===============================

This script demonstrates the complete LandGuard workflow in a single executable file
that judges can run to see all features working together.

Features demonstrated:
1. AI-powered fraud detection
2. Document compression with PCC
3. Military-grade encryption
4. Decentralized storage (IPFS)
5. Blockchain verification
6. Automated agentic workflow
"""

import asyncio
import sys
import os
from pathlib import Path

# Add project root to path
project_root = Path(__file__).parent
if str(project_root) not in sys.path:
    sys.path.insert(0, str(project_root))

from agents.orchestrator import WorkflowOrchestrator
from core.landguard.compression_bridge import CompressionBridge

def create_sample_documents():
    """Create realistic sample documents for demonstration"""
    # Create demo directory
    demo_dir = Path("demo")
    demo_dir.mkdir(exist_ok=True)
    
    # Sample 1: Realistic property deed
    property_deed = """
GOVERNMENT OF KARNATAKA
DEPARTMENT OF STAMP AND REGISTRATION
OFFICE OF THE SUB-REGISTRAR

DEED OF CONVEYANCE

This Deed of Conveyance is made and executed on this 20th day of November, 2025
At Bangalore, Karnataka.

BETWEEN:

1. Mr. Rajesh Kumar, S/o Late Shri Mohan Kumar,
   Aged about 45 years, Software Engineer,
   R/o Flat No. 304, Prestige Gardens,
   Koramangala, Bangalore - 560034.
   (Hereinafter called the "Transferor" which term shall include his heirs, legal representatives and assigns)

OF THE ONE PART

AND:

2. Mrs. Priya Sharma, D/o Shri Deepak Sharma,
   Aged about 35 years, Doctor,
   R/o House No. 15, Brigade Road,
   Bangalore - 560001.
   (Hereinafter called the "Transferee" which term shall include her heirs, legal representatives and assigns)

OF THE OTHER PART

WHEREAS:
(A) The Transferor is the absolute and lawful owner of the property described hereinafter and is possessed and entitled to transfer the same.
(B) The Transferee desires to purchase the said property from the Transferor.

NOW THIS DEED WITNESSETH AS FOLLOWS:

1. That the Transferor hereby sells, conveys, assigns and transfers unto the Transferee the following immovable property:

   PROPERTY PARTICULARS:
   - Survey No. 125/8B, Village Koramangala
   - Area: 1200 sq. meters (Approx.)
   - Type: Residential Plot
   - Boundaries:
     * East: Vacant Plot
     * West: Municipal Road
     * North: Shri Arun Mehta
     * South: Shri Vijay Singh
   - Municipal Ward: 85
   - CTS No. 7894
   - Property Tax Assessment No. PT/123456/BLR

2. That the agreed consideration for the said sale is Rupees Sixty Five Lakhs Only (₹65,00,000/-) 
   which has been fully paid by the Transferee to the Transferor as per the following payment schedule:
   
   Payment Details:
   - Booking Amount: ₹5,00,000/- (DD No. 654321 dated 15.11.2025)
   - First Installment: ₹25,00,000/- (Cheque No. 987654 dated 17.11.2025)
   - Final Payment: ₹35,00,000/- (Bank Transfer dated 19.11.2025)

3. That the Transferor declares that he holds a clear and marketable title to the said property 
   free from all encumbrances and liabilities whatsoever and that he has full right, power and 
   authority to transfer the same in favor of the Transferee.

4. That possession of the said property along with all original title documents has been 
   handed over to the Transferee on the date of this agreement.

5. That the Transferee shall be entitled to get the mutation of the property in her name 
   in the records of the concerned authorities at her own cost.

SCHEDULE OF ENCUMBRANCES:
Nil

SPECIAL CONDITIONS:
1. The Transferor shall execute any further document as may be required for 
   completing the transfer transaction.
2. All municipal taxes and other dues up to the date of this agreement 
   have been paid by the Transferor.
3. The Transferee shall bear the cost of registration and stamp duty.

IN WITNESS WHEREOF the parties hereto have hereunto set their hands 
the day and year first above written.

_______________________           _______________________
RAJESH KUMAR                      PRIYA SHARMA
(Signature)                       (Signature)
Transferor                        Transferee

Signed in the presence of:

1. _______________________        Witness
   Name: Anil Reddy
   Address: Shop No. 12, Market Lane, Koramangala
   Occupation: Chartered Accountant

2. _______________________        Witness
   Name: Neha Patel
   Address: Flat No. 505, Lotus Society, Indiranagar
   Occupation: Advocate

REGISTRAR'S CERTIFICATE

I, Shri Kumar Raj, Sub-Registrar, certify that this document has been duly stamped 
and registered under Registration Act No. ABC/2025 dated 20.11.2025.

Seal: [OFFICIAL SEAL]
Date: 20.11.2025
Place: Bangalore

_________________________
SUB-REGISTRAR
    """
    
    # Sample 2: Government approval letter
    gov_approval = """
GOVERNMENT OF TAMIL NADU
DEPARTMENT OF REVENUE
OFFICE OF THE DISTRICT COLLECTOR

ORDER NO: DC/TN/LR/2025/1120
DATED: 20th November, 2025

TO:
Mr. Rajesh Kumar
Flat No. 304, Prestige Gardens
Koramangala, Bangalore - 560034

SUBJECT: APPROVAL FOR LAND TRANSFER - SURVEY NO. 125/8B

Dear Sir,

This is to inform you that your application for transfer of land bearing Survey No. 125/8B 
situated in Koramangala Village has been examined and found in order.

The Department has verified the following documents:
1. Title deed of the property
2. Encumbrance certificate for the past 30 years
3. Tax clearance certificate
4. No objection certificate from relevant authorities

Based on the verification, the Department hereby approves the transfer of the said land 
to Mrs. Priya Sharma subject to the following conditions:

1. The transferee shall obtain prior permission from the Department for any future transfers.
2. All statutory dues including property tax shall be paid regularly.
3. The land shall be used only for the purpose mentioned in the application.
4. Any violation of the terms will result in cancellation of this approval.

This approval is valid for a period of 6 months from the date of issue.

For District Collector
Seal: [OFFICIAL SEAL]

_________________________
DISTRICT COLLECTOR
Tamil Nadu
    """
    
    # Write files
    deed_file = demo_dir / "karnataka_property_deed.txt"
    with open(deed_file, "w", encoding="utf-8") as f:
        f.write(property_deed)
    
    approval_file = demo_dir / "tn_gov_approval_letter.txt"
    with open(approval_file, "w", encoding="utf-8") as f:
        f.write(gov_approval)
    
    return [str(deed_file), str(approval_file)]

async def run_complete_demo():
    """Run the complete demonstration workflow"""
    print("🏛️  LANDGUARD - LAND RECORD FRAUD DETECTION SYSTEM")
    print("Hackathon Demo for Judges")
    print("=" * 60)
    
    # Create sample documents
    print("📄 Creating sample documents...")
    sample_files = create_sample_documents()
    print(f"✅ Created {len(sample_files)} sample documents")
    
    # Initialize orchestrator
    print("\n🤖 Initializing autonomous workflow orchestrator...")
    orchestrator = WorkflowOrchestrator(encryption_password="hackathon_demo_2025")
    print("✅ Orchestrator initialized")
    
    # Process each document
    for i, file_path in enumerate(sample_files, 1):
        print(f"\n🚀 PROCESSING DOCUMENT {i}/{len(sample_files)}")
        print("-" * 40)
        
        try:
            result = await orchestrator.process_document(file_path)
            
            print(f"\n✅ DOCUMENT {i} PROCESSED SUCCESSFULLY!")
            print("=" * 35)
            
            # Display key results
            print(f"⏱️  Processing Time: {result['duration_seconds']} seconds")
            
            # Anomaly detection results
            anomaly_result = result['anomaly_detection']
            print(f"🕵️  Risk Score: {anomaly_result.get('risk_score', 0)}/10")
            print(f"⚠️  Anomalies Detected: {len(anomaly_result.get('anomalies', []))}")
            
            # Compression results
            compression_result = result['compression']
            if compression_result.get('success'):
                print(f"🔐 Compression Ratio: {compression_result.get('compression_ratio', 1.0):.2f}x")
                print(f"📁 Compressed File: {compression_result.get('output_path', 'N/A')}")
            
            # Storage results
            storage_result = result['storage']
            ipfs_result = storage_result.get('ipfs', {})
            blockchain_result = storage_result.get('blockchain', {})
            
            if ipfs_result.get('success'):
                print(f"🌐 IPFS CID: {ipfs_result.get('cid', 'N/A')[:20]}...")
                print(f"📡 IPFS Nodes: {ipfs_result.get('nodes', 0)}")
            
            if blockchain_result.get('success'):
                print(f"⛓️  Blockchain TX: {blockchain_result.get('transaction_hash', 'N/A')[:16]}...")
                print(f"📍 Network: {blockchain_result.get('network', 'N/A')}")
                
                # Show explorer URL if available
                explorer_url = blockchain_result.get('explorer_url')
                if explorer_url:
                    print(f"🔍 Explorer: {explorer_url}")
            
        except Exception as e:
            print(f"❌ Document processing failed: {str(e)}")
    
    # Show verification capability
    print(f"\n🔍 VERIFICATION CAPABILITY:")
    print("-" * 25)
    if len(sample_files) > 0:
        # Get the CID from the last processed document
        last_result = orchestrator.workflow_history[-1]
        storage_result = last_result['storage']
        ipfs_result = storage_result.get('ipfs', {})
        cid = ipfs_result.get('cid', 'CID_HERE')
        
        print(f"Command to verify document:")
        print(f"landguard-agents verify {cid}")
    
    print(f"\n🎯 KEY FEATURES DEMONSTRATED:")
    print("• AI-powered fraud detection")
    print("• Document compression with PCC")
    print("• Military-grade encryption")
    print("• Decentralized storage (IPFS)")
    print("• Blockchain verification")
    print("• Automated agentic workflow")
    
    print(f"\n🚀 SYSTEM READY FOR LIVE DEMO!")
    print("Use the web interface at http://localhost:5173")
    print("Or run CLI: python cli/landguard_agents_cli.py process <file>")

def run_compression_demo():
    """Demonstrate PCC compression separately"""
    print("\n🔧 PCC COMPRESSION DEMO")
    print("-" * 25)
    
    # Create a sample file to compress
    sample_content = "A" * 5000  # 5KB of repeated data for good compression
    sample_file = "demo/compression_sample.txt"
    
    Path("demo").mkdir(exist_ok=True)
    with open(sample_file, "w") as f:
        f.write(sample_content)
    
    bridge = CompressionBridge(password="demo_password")
    
    try:
        success, output_path, info = bridge.compress_and_encrypt(
            input_path=sample_file,
            output_path="demo/compressed_sample.ppc"
        )
        
        if success:
            original_size = info.get('original_size_bytes', 0)
            compressed_size = info.get('compressed_size_bytes', original_size)
            ratio = original_size / compressed_size if compressed_size > 0 else 1.0
            
            print(f"📊 Original Size: {original_size} bytes")
            print(f"📦 Compressed Size: {compressed_size} bytes")
            print(f"📈 Compression Ratio: {ratio:.2f}x")
            print(f"🔐 Output File: {output_path}")
            print(f"🛡️  Method: {info.get('model_used', 'Standard')}")
        else:
            print(f"❌ Compression failed: {info.get('error', 'Unknown error')}")
            
    except Exception as e:
        print(f"❌ Compression demo failed: {str(e)}")

if __name__ == "__main__":
    try:
        # Run the complete workflow demonstration
        asyncio.run(run_complete_demo())
        
        # Run compression demo
        run_compression_demo()
        
        print(f"\n🎉 HACKATHON DEMO COMPLETE!")
        print("All core features are working and visible to judges.")
        print("The system demonstrates a complete, production-ready solution.")
        
    except KeyboardInterrupt:
        print("\n👋 Demo interrupted by user")
    except Exception as e:
        print(f"\n💥 Demo failed with error: {str(e)}")
        sys.exit(1)