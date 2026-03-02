# Conversor de MP4 para Texto

Este projeto converte vídeos MP4 em texto usando Python, MoviePy e OpenAI Whisper.

## Configuração

1.  Certifique-se de ter o Python instalado (Python 3.8+ recomendado).
2.  Instale o FFmpeg (necessário para o Whisper/MoviePy).
    *   No Windows, você pode instalar via Chocolatey (`choco install ffmpeg`) ou baixar do site oficial e adicionar ao PATH.
    *   O `moviepy` geralmente baixa um binário do ffmpeg automaticamente, mas o Whisper pode precisar dele no sistema.

3.  Instale as dependências:
    Abra o terminal na pasta deste projeto e execute:
    ```bash
    pip install -r requirements.txt
    ```
    *Nota: Se preferir, crie um ambiente virtual antes: `python -m venv venv` e ative-o.*

## Uso

1.  Execute o script passando o arquivo MP4 como argumento:
    ```bash
    python convert.py "caminho/para/seu/video.mp4"
    ```

2.  Ou simplesmente execute o script e ele pedirá o caminho:
    ```bash
    python convert.py
    ```

3.  O script irá:
    *   Extrair o áudio para um arquivo `.mp3`.
    *   Transcrever o áudio para um arquivo `.txt` com o mesmo nome.

## Notas
*   A primeira execução pode demorar um pouco pois o modelo Whisper (tamanho `base`) será baixado.
*   O arquivo de áudio temporário não é excluído automaticamente por padrão (para debug), mas você pode descomentar a linha no código para excluir.
