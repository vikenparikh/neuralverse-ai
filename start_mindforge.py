#!/usr/bin/env python3
"""
MindForge AI - Personal Knowledge Intelligence Platform
Startup script for the MindForge AI server
"""

import os
import sys
import subprocess
import webbrowser
import time
import logging
from pathlib import Path

# Configure logging
logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")
logger = logging.getLogger(__name__)

def check_dependencies():
    """Check if required dependencies are installed"""
    try:
        import fastapi
        import uvicorn
        import pandas
        import numpy
        logger.info("✅ All required dependencies are installed")
        return True
    except ImportError as e:
        logger.error(f"❌ Missing dependency: {e}")
        logger.info("Please run: pip install -r requirements.txt")
        return False

def start_server():
    """Start the MindForge AI server"""
    logger.info("🚀 Starting MindForge AI - Personal Knowledge Intelligence Platform")
    
    # Check if we're in the right directory
    if not Path("backend/app/main.py").exists():
        logger.error("❌ Please run this script from the NeuralVerse-AI directory")
        return False
    
    # Start the server
    try:
        logger.info("🌐 Starting FastAPI server on http://localhost:8000")
        logger.info("📚 API Documentation will be available at http://localhost:8000/docs")
        logger.info("🧠 MindForge AI Knowledge Intelligence Platform is starting...")
        
        # Start server in background
        server_process = subprocess.Popen([
            sys.executable, "-m", "uvicorn", 
            "backend.app.main:app", 
            "--host", "0.0.0.0", 
            "--port", "8000",
            "--reload"
        ])
        
        # Wait a moment for server to start
        time.sleep(3)
        
        # Open browser
        try:
            webbrowser.open("http://localhost:8000")
            logger.info("🌐 Opened MindForge AI in your default browser")
        except:
            logger.info("🌐 Please open http://localhost:8000 in your browser")
        
        logger.info("🎯 MindForge AI is now running!")
        logger.info("📊 Features available:")
        logger.info("  🧠 Personal Knowledge Graph")
        logger.info("  🤖 Multi-Agent Intelligence") 
        logger.info("  🔍 Semantic Search & Discovery")
        logger.info("  📊 Learning Analytics")
        logger.info("  🎯 Predictive Insights")
        logger.info("  📝 Smart Note-Taking")
        logger.info("  🔗 Knowledge Connections")
        logger.info("  📈 Progress Tracking")
        logger.info("  🎨 Visual Knowledge Maps")
        logger.info("  ⚡ Real-time Processing")
        
        logger.info("\n🛑 Press Ctrl+C to stop the server")
        
        # Wait for user to stop
        try:
            server_process.wait()
        except KeyboardInterrupt:
            logger.info("\n🛑 Stopping MindForge AI server...")
            server_process.terminate()
            server_process.wait()
            logger.info("✅ MindForge AI server stopped")
        
        return True
        
    except Exception as e:
        logger.error(f"❌ Failed to start server: {e}")
        return False

def main():
    """Main function"""
    print("=" * 80)
    print("🧠 MindForge AI - Personal Knowledge Intelligence Platform")
    print("=" * 80)
    print("Transform your scattered knowledge into an intelligent, connected ecosystem")
    print("that learns, adapts, and grows with you.")
    print("=" * 80)
    
    # Check dependencies
    if not check_dependencies():
        sys.exit(1)
    
    # Start server
    if not start_server():
        sys.exit(1)
    
    print("\n🎉 Thank you for using MindForge AI!")
    print("💡 Your knowledge is your power - make it intelligent!")

if __name__ == "__main__":
    main()
