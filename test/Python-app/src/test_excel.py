import sys
import os

# Add parent directory to path so we can import our modules
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from excel_manager import ExcelManager
from config import EXCEL_PATH

def test_excel_manager():
    print("🧪 TESTING EXCEL_MANAGER...")
    print("=" * 50)
    
    # Initialize manager
    em = ExcelManager()
    print(f"✅ Excel Manager initialized")
    print(f"📁 Excel path: {EXCEL_PATH}")
    print(f"📁 File exists: {os.path.exists(EXCEL_PATH)}")
    
    # Test 1: Get counters
    print("\n1. TESTING COUNTERS:")
    nomor_panggil = em.get_counter_value("NOMOR_PANGGIL")
    nomor_cetak = em.get_counter_value("NOMOR_CETAK")
    print(f"   NOMOR_PANGGIL: {nomor_panggil}")
    print(f"   NOMOR_CETAK: {nomor_cetak}")
    
    # Test 2: Update counters
    print("\n2. TESTING COUNTER UPDATE:")
    em.update_counter("NOMOR_PANGGIL", 5)
    em.update_counter("NOMOR_CETAK", 3)
    print(f"   ✅ Counters updated")
    
    # Verify update
    new_panggil = em.get_counter_value("NOMOR_PANGGIL")
    new_cetak = em.get_counter_value("NOMOR_CETAK")
    print(f"   NOMOR_PANGGIL (new): {new_panggil}")
    print(f"   NOMOR_CETAK (new): {new_cetak}")
    
    # Test 3: Get settings
    print("\n3. TESTING SETTINGS:")
    sound_enabled = em.get_setting("SOUND_ENABLED")
    loket_active = em.get_setting("LOKET_ACTIVE")
    theme = em.get_setting("THEME")
    print(f"   SOUND_ENABLED: {sound_enabled} (type: {type(sound_enabled)})")
    print(f"   LOKET_ACTIVE: {loket_active} (type: {type(loket_active)})")
    print(f"   THEME: {theme}")
    
    # Test 4: Add antrian record
    print("\n4. TESTING ADD ANTRIAN RECORD:")
    em.add_antrian_record("A1", 1, "DIPANGGIL", "TestOperator")
    print(f"   ✅ Record added: A1 -> Loket 1")
    
    # Test 5: Update settings
    print("\n5. TESTING SETTINGS UPDATE:")
    em.update_setting("SOUND_ENABLED", False)
    em.update_setting("THEME", "LIGHT")
    print(f"   ✅ Settings updated")
    
    # Verify settings update
    new_sound = em.get_setting("SOUND_ENABLED")
    new_theme = em.get_setting("THEME")
    print(f"   SOUND_ENABLED (new): {new_sound}")
    print(f"   THEME (new): {new_theme}")
    
    print("\n" + "=" * 50)
    print("🎉 ALL TESTS COMPLETED!")
    print("📊 Check Excel file manually to verify data:")

if __name__ == "__main__":
    test_excel_manager()