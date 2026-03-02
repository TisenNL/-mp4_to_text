import os
import sys
try:
    import imageio_ffmpeg
    exe = imageio_ffmpeg.get_ffmpeg_exe()
    print(f"Imageio FFmpeg path: {exe}")
    print(f"Exists: {os.path.exists(exe)}")
    print(f"Dirname: {os.path.dirname(exe)}")
    print(f"Basename: {os.path.basename(exe)}")
except ImportError:
    print("imageio_ffmpeg not installed")

import shutil
print(f"Which ffmpeg: {shutil.which('ffmpeg')}")
print(f"PATH: {os.environ['PATH']}")
