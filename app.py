import os
from flask import Flask, render_template, request, Response
import yt_dlp

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def home():
    video_info = None
    error_msg = None

    if request.method == 'POST':
        url = request.form.get('url')
        if url:
            try:
                ydl_opts = {
                    'format': 'best',
                    'quiet': True,
                    'no_warnings': True
                }
                with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                    info = ydl.extract_info(url, download=False)
                    video_info = {
                        'title': info.get('title', 'Media File'),
                        'download_url': info.get('url'),
                        'thumbnail': info.get('thumbnail')
                    }
            except Exception as e:
                error_msg = "Link invalid hai ya media nahi mil paya."

    return render_template('index.html', video_info=video_info, error_msg=error_msg)

if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port)
