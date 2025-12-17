import pygame
import os
from config import SOUNDS_DIR, SOUND_FILES
import threading
import time

class AudioManager:
    def __init__(self):
        self.sound_enabled = True
        self.sounds = {}
        self._initialize_audio()
    
    def _initialize_audio(self):
        """Initialize pygame dan load semua sound files"""
        try:
            # Initialize pygame mixer dengan buffer size yang lebih besar
            pygame.mixer.init(frequency=22050, size=-16, channels=2, buffer=512)
            self._load_sounds()
            print("✅ Audio Manager initialized")
        except Exception as e:
            print(f"⚠️ Audio initialization failed: {e}")
            self.sound_enabled = False
    
    def _load_sounds(self):
        """Load semua sound files ke memory"""
        try:
            print("🔊 Loading sound files...")
            
            # Load main sounds
            for key, filename in SOUND_FILES.items():
                file_path = os.path.join(SOUNDS_DIR, filename)
                if os.path.exists(file_path):
                    try:
                        self.sounds[key] = pygame.mixer.Sound(file_path)
                        print(f"   ✅ Loaded: {filename}")
                    except pygame.error as e:
                        print(f"   ❌ Failed to load {filename}: {e}")
                        # Try alternative loading method
                        self._load_sound_alternative(key, file_path)
                else:
                    print(f"   ❌ File not found: {file_path}")
            
            # Load number sounds (1-20, 30, 40, 50)
            print("🔢 Loading number sounds...")
            for i in range(1, 21):
                filename = f"{i}.wav.wav"
                file_path = os.path.join(SOUNDS_DIR, filename)
                if os.path.exists(file_path):
                    try:
                        self.sounds[str(i)] = pygame.mixer.Sound(file_path)
                        print(f"   ✅ Loaded: {filename}")
                    except pygame.error as e:
                        print(f"   ❌ Failed to load {filename}: {e}")
            
            # Load puluhan
            for i in [30, 40, 50]:
                filename = f"{i}.wav.wav"
                file_path = os.path.join(SOUNDS_DIR, filename)
                if os.path.exists(file_path):
                    try:
                        self.sounds[str(i)] = pygame.mixer.Sound(file_path)
                        print(f"   ✅ Loaded: {filename}")
                    except pygame.error as e:
                        print(f"   ❌ Failed to load {filename}: {e}")
                        
            print(f"📊 Total sounds loaded: {len(self.sounds)}")
                    
        except Exception as e:
            print(f"⚠️ Error loading sounds: {e}")
    
    def _load_sound_alternative(self, key, file_path):
        """Alternative method untuk load sound yang problematic"""
        try:
            # Coba load dengan approach berbeda
            import wave
            with wave.open(file_path, 'rb') as wav_file:
                # Jika bisa dibuka sebagai wave file, berarti file OK
                print(f"   ⚠️ File {os.path.basename(file_path)} is valid but pygame can't load")
                # Kita skip file ini untuk sekarang
        except Exception as e:
            print(f"   ❌ File {os.path.basename(file_path)} is corrupt: {e}")
    
    def play_sound(self, sound_key):
        """Play single sound jika enabled"""
        if not self.sound_enabled:
            return False
        
        try:
            if sound_key in self.sounds:
                self.sounds[sound_key].play()
                print(f"   🔊 Playing: {sound_key}")
                return True
            else:
                print(f"   ⚠️ Sound not loaded: {sound_key}")
                return False
        except Exception as e:
            print(f"⚠️ Error playing sound {sound_key}: {e}")
            return False
    
    def play_antrian_sequence(self, nomor, loket):
        """Play full sequence untuk panggil antrian"""
        if not self.sound_enabled:
            return
        
        print(f"🎵 Playing sequence: A{nomor} -> Loket {loket}")
        
        # Run in thread agar tidak block UI
        thread = threading.Thread(target=self._play_sequence, args=(nomor, loket))
        thread.daemon = True
        thread.start()
    
    def _play_sequence(self, nomor, loket):
        """Internal method untuk play sequence dengan timing yang natural"""
        try:
            # SEQUENCE DENGAN TIMING YANG LEBIH NATURAL
            # Bell → Nomor Antrian → A → Nomor → Menuju → [PAUSE] → Loket
            
            self.play_sound('bell')
            time.sleep(0.5)           # Pause setelah bell
            
            self.play_sound('nomor_antrian')
            time.sleep(1.0)           # Pause setelah "nomor antrian"
            
            self.play_sound('a')
            time.sleep(0.5)           # Pause setelah "A"
            
            # Play nomor
            self._play_number(nomor)
            time.sleep(0.8)           # Pause setelah nomor
            
            self.play_sound('menuju')
            time.sleep(1.2)           # ⬅️ PAUSE LEBIH LAMA setelah "menuju" (dari 0.5 ke 0.8)
            
            # ⬅️ DELAY TAMBAHAN SEBELUM ANGKA LOKET
            time.sleep(0.8)           # Delay penting sebelum angka loket
            
            # Play loket number
            self.play_sound(str(loket))
            
            print("✅ Sequence completed")
            
        except Exception as e:
            print(f"⚠️ Error in sound sequence: {e}")
    
    def _play_number(self, nomor):
        """Play number sound (handle puluhan dan satuan)"""
        try:
            print(f"   🔢 Playing number: {nomor}")
            
            if nomor <= 20:
                if not self.play_sound(str(nomor)):
                    print(f"   ⚠️ Could not play number {nomor}")
            else:
                # Untuk nomor > 20, play puluhan + satuan
                puluhan = (nomor // 10) * 10
                satuan = nomor % 10
                
                if puluhan > 0:
                    if not self.play_sound(str(puluhan)):
                        print(f"   ⚠️ Could not play tens {puluhan}")
                    time.sleep(0.3)   # Pause antara puluhan dan satuan
                
                if satuan > 0:
                    if not self.play_sound(str(satuan)):
                        print(f"   ⚠️ Could not play unit {satuan}")
                    
        except Exception as e:
            print(f"⚠️ Error playing number {nomor}: {e}")
    
    def set_sound_enabled(self, enabled):
        """Enable/disable sound"""
        self.sound_enabled = enabled
        print(f"🔊 Sound {'enabled' if enabled else 'disabled'}")
    
    def get_loaded_sounds(self):
        """Return list of loaded sounds untuk debugging"""
        return list(self.sounds.keys())
    
    def test_sound_sequence(self):
        """Test function khusus untuk test timing sequence"""
        print("🧪 TESTING SOUND SEQUENCE TIMING...")
        print("Testing: A1 -> Loket 4")
        self.play_antrian_sequence(1, 4)
        # Tunggu sequence selesai
        time.sleep(6)
    
    def test_sound(self):
        """Test function untuk verify semua sound work"""
        print("🧪 TESTING INDIVIDUAL SOUNDS...")
        loaded = self.get_loaded_sounds()
        print(f"📊 Loaded sounds: {loaded}")
        
        # Test hanya sounds yang berhasil di-load
        test_sounds = [s for s in ['bell', 'nomor_antrian', 'a', 'menuju', '1', '2', '4'] if s in loaded]
        
        for sound in test_sounds:
            print(f"   Testing: {sound}")
            self.play_sound(sound)
            time.sleep(1)

# Test the audio manager
if __name__ == "__main__":
    audio_mgr = AudioManager()
    print("\n1. Testing individual sounds:")
    audio_mgr.test_sound()
    
    print("\n2. Testing sequence timing:")
    audio_mgr.test_sound_sequence()