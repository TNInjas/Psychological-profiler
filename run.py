from app import create_app, db

app = create_app()

def init_db():
    with app.app_context():
        try:
            db.drop_all()
            db.create_all()
            print('Database created successfully.')
        except Exception as e:
            print(f'Error occured: {e}')
    

if __name__ == '__main__':
    init_db()
    app.run(debug=True)