from flask import Flask, render_template, url_for, redirect, request
from database import db, Users, init_db

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///users.db'  
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False


init_db(app)
    
@app.route('/', methods=['POST', 'GET'])
def homePage():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        if not username or not password:
            return render_template('index.html', error="Вы ввели неверный логин или пароль. Пожалуйста проверьте ещё раз введенные данные")

        user = Users.query.filter_by(username=username, password=password).first()

        if user:
            return render_template('index.html', success="Вы успешно авторизовались")
        else:
            return render_template('index.html', error="Вы ввели неверный логин или пароль. Пожалуйста проверьте ещё раз введенные данные")
    else:
        return render_template('index.html')

if __name__ == "__main__":
    app.run(debug=True)