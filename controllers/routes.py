import os
import requests
from flask import render_template, request

def init_app(app):

    @app.route('/')
    def home():
        return render_template('index.html')

    @app.route('/catalogo', methods=['GET', 'POST'])
    def catalogo():
        OMDB_API_KEY = os.environ.get('OMDB_API_KEY', 'YOUR_API_KEY')
        filmes = []
        query = request.form.get('termo') if request.method == 'POST' else request.args.get('q')
        if not query:
            # default query to show some results
            query = 'movie'
        url = f"http://www.omdbapi.com/?s={query}&type=movie&apikey={OMDB_API_KEY}"
        try:
            resp = requests.get(url, timeout=5).json()
            filmes = resp.get('Search', []) or []
        except Exception:
            filmes = []
        return render_template('filme_list.html', filmes=filmes, termo=query)

    @app.route('/filme/<imdb_id>')
    def detalhes_filme(imdb_id):
        OMDB_API_KEY = os.environ.get('OMDB_API_KEY', 'YOUR_API_KEY')
        url = f"http://www.omdbapi.com/?i={imdb_id}&plot=full&apikey={OMDB_API_KEY}"
        filme = {}
        try:
            filme = requests.get(url, timeout=5).json()
        except Exception:
            filme = {}
        return render_template('filme_detail.html', filme=filme)
