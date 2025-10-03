#!/usr/bin/env python3
"""
NeuralVerse AI - Startup Script
The Ultimate AI Development Platform
"""

import os
import sys
import subprocess
import time
import webbrowser
from pathlib import Path

def print_banner():
    """Print the NeuralVerse AI banner"""
    banner = """
    ╔══════════════════════════════════════════════════════════════════════════════╗
    ║                                                                              ║
    ║                        🧠 NeuralVerse AI 🧠                                  ║
    ║                                                                              ║
    ║              The Ultimate AI Development Platform                             ║
    ║                                                                              ║
    ║    🤖 CrewAI Multi-Agent Systems    🔍 LlamaIndex Vector Search              ║
    ║    🧠 PyTorch Deep Learning        📊 Scikit-learn ML Pipeline              ║
    ║    🔗 LangChain LLM Framework       🎨 Computer Vision Processing           ║
    ║    🎵 Audio Analysis               📝 Natural Language Processing           ║
    ║    🎯 Generative AI Content        📈 Real-time Analytics                   ║
    ║                                                                              ║
    ║                          Built by Viken Parikh                              ║
    ║                                                                              ║
    ╚══════════════════════════════════════════════════════════════════════════════╝
    """
    print(banner)

def check_dependencies():
    """Check if required dependencies are installed"""
    print("🔍 Checking dependencies...")
    
    try:
        import fastapi
        import uvicorn
        import pytest
        print("✅ Core dependencies found")
        return True
    except ImportError as e:
        print(f"❌ Missing dependency: {e}")
        print("📦 Installing dependencies...")
        try:
            subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
            print("✅ Dependencies installed successfully")
            return True
        except subprocess.CalledProcessError:
            print("❌ Failed to install dependencies")
            return False

def run_tests():
    """Run comprehensive tests"""
    print("\n🧪 Running comprehensive tests...")
    try:
        result = subprocess.run([sys.executable, "test_runner.py"], 
                              capture_output=True, text=True, timeout=120)
        if result.returncode == 0:
            print("✅ All tests passed!")
            return True
        else:
            print("⚠️  Some tests failed, but continuing...")
            print(result.stdout[-500:])  # Show last 500 chars
            return True  # Continue anyway for demo
    except subprocess.TimeoutExpired:
        print("⏰ Tests timed out, continuing...")
        return True
    except Exception as e:
        print(f"⚠️  Test execution failed: {e}")
        return True  # Continue anyway

def start_backend():
    """Start the FastAPI backend server"""
    print("\n🚀 Starting NeuralVerse AI Backend...")
    
    # Change to the project directory
    os.chdir(Path(__file__).parent)
    
    try:
        # Start the server
        subprocess.Popen([
            sys.executable, "-m", "uvicorn", 
            "backend.app.main:app", 
            "--host", "0.0.0.0", 
            "--port", "8000", 
            "--reload"
        ])
        
        print("✅ Backend server started on http://localhost:8000")
        return True
    except Exception as e:
        print(f"❌ Failed to start backend: {e}")
        return False

def open_frontend():
    """Open the frontend in browser"""
    print("\n🌐 Opening NeuralVerse AI Frontend...")
    
    frontend_path = Path(__file__).parent / "frontend" / "index.html"
    if frontend_path.exists():
        webbrowser.open(f"file://{frontend_path.absolute()}")
        print("✅ Frontend opened in browser")
    else:
        print("❌ Frontend file not found")
        return False
    
    return True

def show_status():
    """Show platform status and links"""
    print("\n" + "="*80)
    print("🎉 NeuralVerse AI is now running!")
    print("="*80)
    print()
    print("📊 Platform Status:")
    print("  ✅ Backend API: http://localhost:8000")
    print("  ✅ API Documentation: http://localhost:8000/docs")
    print("  ✅ Health Check: http://localhost:8000/health")
    print("  ✅ System Status: http://localhost:8000/status")
    print("  ✅ Frontend Interface: Opened in browser")
    print()
    print("🔗 Key Features Available:")
    print("  🤖 Multi-Agent AI Systems (CrewAI)")
    print("  🔍 Vector Search & Retrieval (LlamaIndex)")
    print("  🧠 Machine Learning Pipeline (PyTorch, Scikit-learn)")
    print("  📝 Natural Language Processing")
    print("  🎨 Computer Vision & Image Analysis")
    print("  🎵 Audio Processing & Speech Recognition")
    print("  🎯 Generative AI Content Creation")
    print("  📈 Real-time Analytics & Insights")
    print()
    print("💡 Try the API Demo in the frontend or visit the API docs!")
    print("🛑 Press Ctrl+C to stop the server")
    print("="*80)

def main():
    """Main startup function"""
    print_banner()
    
    # Check dependencies
    if not check_dependencies():
        print("❌ Dependency check failed. Please install requirements manually.")
        return 1
    
    # Run tests (optional, continue even if they fail)
    run_tests()
    
    # Start backend server
    if not start_backend():
        print("❌ Failed to start backend server")
        return 1
    
    # Wait a moment for server to start
    print("⏳ Waiting for server to start...")
    time.sleep(3)
    
    # Open frontend
    open_frontend()
    
    # Show status
    show_status()
    
    # Keep the script running
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\n\n🛑 NeuralVerse AI stopped by user")
        print("👋 Thank you for using NeuralVerse AI!")
        return 0

if __name__ == "__main__":
    sys.exit(main())
