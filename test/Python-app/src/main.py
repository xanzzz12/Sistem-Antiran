import sys
import os
import traceback

def main():
    """Main entry point for the application"""
    try:
        print("🚀 Starting Sistem Antrian ULT BPMP...")
        
        # Import managers
        from excel_manager import ExcelManager
        from audio_manager import AudioManager
        from ui_manager import UIManager
        
        # Initialize components
        print("📊 Initializing Excel Manager...")
        excel_mgr = ExcelManager()
        
        print("🔊 Initializing Audio Manager...")
        audio_mgr = AudioManager()
        
        print("🎨 Initializing UI Manager...")
        ui_mgr = UIManager(excel_mgr, audio_mgr)
        
        # Setup and run UI
        print("🖥️  Setting up UI...")
        ui_mgr.setup_ui()
        
        print("✅ Application ready!")
        print("=" * 50)
        
        # Run the application
        ui_mgr.run()
        
    except Exception as e:
        print(f"❌ Fatal error: {e}")
        traceback.print_exc()
        input("Press Enter to exit...")

if __name__ == "__main__":
    main()