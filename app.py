from flask import Flask
import os

def create_app():
    app = Flask(__name__, template_folder="views", static_folder="static")
    app.secret_key = os.environ.get('SECRET_KEY', 'supersecretkey')
    # Register controllers
    from controllers.routes import init_app
    init_app(app)
    return app

app = create_app()

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=4000, debug=True)
