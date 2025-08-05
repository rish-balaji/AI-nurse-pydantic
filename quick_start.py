#!/usr/bin/env python3
"""
Quick Start Script for AI Nurse with Pydantic
This script helps users get the application running quickly.
"""

import os
import sys
import subprocess
import shutil
from pathlib import Path

def check_python_version():
    """Check if Python version is compatible."""
    if sys.version_info < (3, 8):
        print("❌ Python 3.8 or higher is required!")
        print(f"Current version: {sys.version}")
        return False
    print(f"✅ Python {sys.version_info.major}.{sys.version_info.minor} detected")
    return True

def check_dependencies():
    """Check if required dependencies are installed."""
    try:
        import flask
        import pydantic
        import requests
        print("✅ All required dependencies are installed")
        return True
    except ImportError as e:
        print(f"❌ Missing dependency: {e}")
        print("Run: pip install -r requirements.txt")
        return False

def setup_environment():
    """Set up the environment file."""
    env_file = Path(".env")
    env_example = Path(".env.example")
    
    if not env_file.exists() and env_example.exists():
        shutil.copy(env_example, env_file)
        print("✅ Created .env file from .env.example")
        print("📝 Edit .env file to add your API keys (optional)")
    elif env_file.exists():
        print("✅ .env file already exists")
    else:
        print("⚠️  No .env.example file found")

def create_directories():
    """Create necessary directories."""
    directories = ["uploads", "chroma_db"]
    for directory in directories:
        Path(directory).mkdir(exist_ok=True)
    print("✅ Created necessary directories")

def run_tests():
    """Run basic tests to ensure everything is working."""
    print("\n🧪 Running basic tests...")
    
    try:
        # Test 1: Health check
        import requests
        response = requests.get("http://localhost:8000/health", timeout=5)
        if response.status_code == 200:
            print("✅ Health check passed")
        else:
            print("❌ Health check failed")
            
        # Test 2: API root
        response = requests.get("http://localhost:8000/", timeout=5)
        if response.status_code == 200:
            print("✅ API root accessible")
        else:
            print("❌ API root not accessible")
            
    except requests.exceptions.ConnectionError:
        print("⚠️  Server not running. Start with: python3 main.py")
    except Exception as e:
        print(f"⚠️  Test error: {e}")

def main():
    """Main quick start function."""
    print("🏥 AI Nurse with Pydantic - Quick Start")
    print("=" * 50)
    
    # Check Python version
    if not check_python_version():
        return
    
    # Check dependencies
    if not check_dependencies():
        print("\n📦 Installing dependencies...")
        try:
            subprocess.run([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"], check=True)
            print("✅ Dependencies installed successfully")
        except subprocess.CalledProcessError:
            print("❌ Failed to install dependencies")
            return
    
    # Setup environment
    setup_environment()
    
    # Create directories
    create_directories()
    
    print("\n🎉 Setup complete!")
    print("\n📋 Next steps:")
    print("1. Start the server: python3 main.py")
    print("2. Open your browser to: http://localhost:8000/dashboard")
    print("3. Try the AI Assessment: http://localhost:8000/ai-assessment")
    print("4. Check the API: http://localhost:8000/")
    
    print("\n🔧 Optional configuration:")
    print("- Edit .env file to add OpenAI API key for AI features")
    print("- Edit .env file to add Oura Ring token for health data")
    
    print("\n📚 Documentation:")
    print("- README.md - Complete setup and usage guide")
    print("- PATIENT_UPDATE_GUIDE.md - How to manage patient data")
    print("- test_api.py - API testing examples")
    print("- test_pydantic_questions.py - AI assessment testing")

if __name__ == "__main__":
    main() 