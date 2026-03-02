import os
import sys
import shutil
import whisper
from moviepy.editor import VideoFileClip

def setup_ffmpeg():
    """Garante que o executável ffmpeg esteja acessível para o Whisper"""
    if shutil.which("ffmpeg"):
        return

    print("FFmpeg não encontrado no PATH. Tentando configurar automaticamente...")
    try:
        import imageio_ffmpeg
        src = imageio_ffmpeg.get_ffmpeg_exe()
        
        # Copiar para o diretório do executável Python atual (Scripts/ ou bin/)
        # Isso garante que esteja no PATH se estivermos rodando via venv ou python global
        dest_dir = os.path.dirname(sys.executable)
        dest = os.path.join(dest_dir, "ffmpeg.exe")
        
        if not os.path.exists(dest):
            print(f"Copiando FFmpeg para {dest}...")
            shutil.copy(src, dest)
        
        # Adicionalmente, adicionar ao PATH atual só para garantir
        os.environ["PATH"] += os.pathsep + dest_dir
        
    except Exception as e:
        print(f"Aviso: Não foi possível configurar FFmpeg automaticamente: {e}")

# Executar configuração antes de qualquer coisa
setup_ffmpeg()

def extract_audio(video_path, audio_path):
    print(f"Extraindo áudio de {video_path}...")
    try:
        video = VideoFileClip(video_path)
        video.audio.write_audiofile(audio_path, verbose=False, logger=None)
        print(f"Áudio salvo em {audio_path}")
        return True
    except Exception as e:
        print(f"Erro ao extrair áudio: {e}")
        return False

def transcribe_audio(audio_path, output_text_path, model_size="base"):
    print(f"Carregando modelo Whisper ({model_size})...")
    try:
        model = whisper.load_model(model_size)
        print("Transcrevendo... Isso pode levar algum tempo.")
        result = model.transcribe(audio_path)
        
        with open(output_text_path, "w", encoding="utf-8") as f:
            f.write(result["text"])
            
        print(f"Transcrição salva em {output_text_path}")
        return True
    except Exception as e:
        print(f"Erro na transcrição: {e}")
        return False

def main():
    if len(sys.argv) < 2:
        print("Uso: python convert.py <caminho_do_video_mp4>")
        # Modo interativo se nenhum argumento for passado
        video_path = input("Digite o caminho do arquivo MP4: ").strip()
        if not video_path:
            return
    else:
        video_path = sys.argv[1]

    # Remover aspas se houver
    video_path = video_path.strip('"').strip("'")

    if not os.path.exists(video_path):
        print("Arquivo não encontrado.")
        return

    base_name = os.path.splitext(os.path.basename(video_path))[0]
    audio_path = f"{base_name}.mp3"
    text_path = f"{base_name}.txt"

    # 1. Extrair áudio
    if extract_audio(video_path, audio_path):
        # 2. Transcrever
        transcribe_audio(audio_path, text_path)
        
        # Limpar arquivo de áudio temporário (opcional)
        # os.remove(audio_path)
        print("Concluído!")

if __name__ == "__main__":
    main()
