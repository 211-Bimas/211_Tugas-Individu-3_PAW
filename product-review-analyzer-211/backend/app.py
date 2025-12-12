from wsgiref.simple_server import make_server
from pyramid.config import Configurator
from db import Base, engine, get_db_session
from wsgicors import CORS
from models import Review

def main():
    # Buat tabel di database jika belum ada
    Base.metadata.create_all(engine)

    with Configurator() as config:
        # Setup Database Session
        config.add_request_method(get_db_session, 'dbsession', reify=True)
        
        # Setup Routes
        config.add_route('analyze_review', '/api/analyze-review')
        config.add_route('get_reviews', '/api/reviews')
        
        # Scan views.py
        config.scan('views')
        
    app = config.make_wsgi_app()
    app = CORS(app, headers="*", methods="*", origin="*")
    print("Server running on http://localhost:6543")
    server = make_server('0.0.0.0', 6543, app)
    server.serve_forever()

if __name__ == '__main__':
    main()