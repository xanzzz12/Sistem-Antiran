import os
import sys
from pathlib import Path

# Auto-detect if running as exe or script
if getattr(sys, 'frozen', False):
    # Running as compiled exe
    BASE_DIR = Path(sys.executable).parent  # Folder where exe is located
else:
    # Running as script during development  
    BASE_DIR = Path(r"C:\badduungg\feb2")

# File paths
EXCEL_PATH = BASE_DIR / "data_antrian.xlsx"
SOUNDS_DIR = BASE_DIR / "sounds"

# Excel Configuration
EXCEL_SHEETS = {
    'data': 'DATA_ANTRIAN',
    'counters': 'COUNTERS', 
    'settings': 'SETTINGS'
}

# Sound Configuration - PAKAI FORMAT .wav (tanpa double .wav.wav)
SOUND_FILES = {
    'bell': 'Bell.wav.wav',
    'nomor_antrian': 'NomorAntrian.wav.wav',
    'a': 'A.wav.wav',
    'menuju': 'Menuju.wav.wav'
}

# App Configuration
DEFAULT_SETTINGS = {
    'sound_enabled': True,
    'auto_backup': True,
    'loket_active': 4,
    'theme': 'Dark'
}