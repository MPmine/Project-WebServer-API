from flask import render_template, redirect, url_for, flash
from forms import RegistrationForm, LoginForm
from models import db, User


def init_routes(app):
    @app.route('/')
    def index():
        return render_template('index.html')

    @app.route('/users')
    def users():
        users = User.query.all()
        return render_template('users.html', users=users)

    @app.route('/register', methods=['GET', 'POST'])
    def register():
        form = RegistrationForm()
        if form.validate_on_submit():
            try:
                user = User(
                    username=form.username.data,
                    email=form.email.data
                )
                user.set_password(form.password.data)
                db.session.add(user)
                db.session.commit()
                flash('Registration successful!', 'success')
                return redirect(url_for('users'))
            except Exception as e:
                flash(f'Error: {e}', 'danger')
        return render_template('register.html', form=form)

    @app.route('/login', methods=['GET', 'POST'])
    def login():
        form = LoginForm()
        if form.validate_on_submit():
            user = User.query.filter_by(username=form.username.data).first()
            if user and user.check_password(form.password.data):
                flash('Login successful!', 'success')
                return redirect(url_for('users'))
            else:
                flash('Invalid username or password', 'danger')
        return render_template('login.html', form=form)
