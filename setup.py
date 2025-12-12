#!/usr/bin/env python3
"""
Setup script for LandGuard Hackathon Edition
"""

import os
import sys
import subprocess

def install_python_dependencies():
    """Install Python dependencies"""
    print("Installing Python dependencies...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ Python dependencies installed successfully")
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to install Python dependencies: {e}")
        return False
    return True

def check_nodejs():
    """Check if Node.js is installed"""
    try:
        subprocess.check_output(["node", "--version"])
        print("✅ Node.js is installed")
        return True
    except (subprocess.CalledProcessError, FileNotFoundError):
        print("❌ Node.js is not installed. Please install Node.js to use blockchain features.")
        return False

def main():
    print("🚀 Setting up LandGuard Hackathon Edition")
    print("=" * 50)
    
    # Install Python dependencies
    if not install_python_dependencies():
        return False
    
    # Check Node.js installation
    node_available = check_nodejs()
    
    print("\n🎉 Setup completed!")
    print("\nNext steps:")
    print("1. Review the .env file and update configuration if needed")
    print("2. Run the demo: python hackathon_demo.py")
    
    if node_available:
        print("3. For blockchain features:")
        print("   - cd blockchain")
        print("   - node check-balance.js")
        print("   - node final-deploy.js (if you need to redeploy)")
    
    return True

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)