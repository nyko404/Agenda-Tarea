from app import create_app

app = create_app()

if __name__ == '__main__':
    # Ejecutamos la aplicación en modo debug.
    # En un entorno de producción, se usaría un servidor WSGI como Gunicorn.
    app.run(debug=True)