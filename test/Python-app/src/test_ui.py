import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from ui_manager import UIManager
from excel_manager import ExcelManager
from audio_manager import AudioManager

def test_ui_manager():
    print("🧪 TESTING UI_MANAGER...")
    print("=" * 50)
    
    try:
        # Initialize managers
        print("1. INITIALIZING MANAGERS...")
        excel_mgr = ExcelManager()
        audio_mgr = AudioManager()
        
        print("2. CREATING UI MANAGER...")
        ui_mgr = UIManager(excel_mgr, audio_mgr)
        
        print("3. SETTING UP UI...")
        ui_mgr.setup_ui()
        
        print("4. RUNNING APPLICATION...")
        print("   ✅ UI Manager ready!")
        print("   📱 Application window should open")
        print("   🔧 Testing basic functionality...")
        
        # Test some methods without showing UI
        print("5. TESTING METHODS...")
        
        # Test status update
        ui_mgr._update_status()
        print("   ✅ Status update: OK")
        
        # Test message display
        ui_mgr._show_message("Test", "This is a test message")
        print("   ✅ Message display: OK")
        
        # Test confirmation
        result = ui_mgr._confirm_action("Test Confirm", "Are you sure?")
        print(f"   ✅ Confirmation dialog: {result}")
        
        print("\n" + "=" * 50)
        print("🎉 UI MANAGER TESTS COMPLETED!")
        print("\n🚀 To run the full application:")
        print("   python main.py")
        
        # Optional: Uncomment untuk benar-benar run UI
        # print("\n🖥️  Launching UI...")
        # ui_mgr.run()
        
    except Exception as e:
        print(f"❌ ERROR: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_ui_manager()