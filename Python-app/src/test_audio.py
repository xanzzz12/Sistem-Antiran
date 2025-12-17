import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from audio_manager import AudioManager

def test_audio_manager():
    print("🧪 TESTING AUDIO_MANAGER...")
    print("=" * 50)
    
    # Initialize
    audio_mgr = AudioManager()
    
    # Test single sounds
    print("1. TESTING SINGLE SOUNDS:")
    test_sounds = ['bell', 'nomor_antrian', 'a', 'menuju', '1']
    for sound in test_sounds:
        print(f"   Playing: {sound}")
        audio_mgr.play_sound(sound)
        import time
        time.sleep(1)
    
    # Test full sequence
    print("\n2. TESTING FULL SEQUENCE:")
    print("   Playing sequence: A5 -> Loket 1")
    audio_mgr.play_antrian_sequence(5, 1)
    
    print("\n3. TESTING NUMBER PLAYBACK:")
    test_numbers = [1, 15, 25, 33, 47]
    for num in test_numbers:
        print(f"   Testing number: {num}")
        audio_mgr._play_number(num)
        time.sleep(2)
    
    print("\n" + "=" * 50)
    print("🎉 AUDIO TESTS COMPLETED!")

if __name__ == "__main__":
    test_audio_manager()