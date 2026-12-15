"""Launch Weather Studio from a file, avoiding a multi-megabyte paste into Maya's Script Editor."""
from pathlib import Path
import traceback

script_path = Path(__file__).with_name('weather_studio_full.py')
if not script_path.is_file():
    raise FileNotFoundError('Place weather_studio_full.py beside launch_weather_studio.py')
try:
    source = script_path.read_text(encoding='utf-8-sig')
    exec(compile(source, str(script_path), 'exec'), {'__name__': '__main__', '__file__': str(script_path)})
except Exception:
    traceback.print_exc()
    raise
