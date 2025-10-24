from flask import Blueprint, request, flash, redirect, url_for, render_template, url_for, session
from app.models import User, db, Profile
from app.analysis import AI
from app.Prompt import Prompt_gen
from datetime import datetime

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/signup', methods=['GET', 'POST'])
def signup():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        check_password = request.form.get('check_password')
        existing_user = User.query.filter_by(username=username).first()
        
        if password != check_password:
            flash('Passwords doesnt match!', 'error')
            return redirect(url_for('auth.signup'))
        
        if existing_user:
            flash('You have already signed up!', 'error')
            return redirect(url_for('auth.login'))
        
        if not username or not password or not check_password:
            flash('All the feilds are mandatory to fill!', 'error')
            return redirect(url_for('auth.signup'))
        
        user = User(username=username)
        user.set_password(password)

        try:
            db.session.add(user)
            db.session.commit()
            flash('Account created successfully!', 'success')
            return redirect(url_for('auth.assignment'))
        except Exception as error:
            db.session.rollback()
            flash(f'Error occured in creating account: {error}', 'error')
            return redirect(url_for('auth.signup'))
    return render_template('signup.html')

@auth_bp.route('/login', methods=['POST', 'GET'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')

        user = User.query.filter_by(username=username).first()

        try:
            if user and user.check_password(password):
                session['user'] = {'id': user.id, 'username': user.username}
                flash('login successfull', 'success')
                
                existing_profile = Profile.query.filter_by(user_id=user.id).first()
                if existing_profile:
                    flash('Welcome back!', 'info')
                    return redirect(url_for('info.view_info'))
                else:
                    return redirect(url_for('auth.assignment'))
            else:
                flash('Invalid credentials. Please try again', 'error')
                return redirect(url_for('auth.login'))
        except Exception as e:
            flash(f'Error occured: {e}', 'error')
            return redirect(url_for('auth.login'))
    return render_template('login.html')

        
@auth_bp.route('/assignment', methods=['POST', 'GET'])
def assignment():
    if 'user' not in session:
        return redirect(url_for('auth.login'))
    
    user_id = session['user']['id']
    existing_profile = Profile.query.filter_by(user_id=user_id).first()

    if existing_profile:
        flash('You already have a profile', 'info')
        return redirect(url_for('info.view_info'))
    
    if request.method == 'POST':
        Q1_answer = request.form.get('Q1_answer')
        Q2_answer = request.form.get('Q2_answer')
        Q3_answer = request.form.get('Q3_answer')
        Q4_answer = request.form.get('Q4_answer')
        Q5_answer = request.form.get('Q5_answer')
        Q6_answer = request.form.get('Q6_answer')

        Questions = {
            'Q1': 'When learning complex new information, what approach works best for you?',
            'Q2': 'How do you typically approach solving difficult problems?',
            'Q3': 'What type of learning environment helps you concentrate best?',
            'Q4': 'When you encounter challenging concepts, what is your immediate reaction?',
            'Q5': 'How do you prefer to receive feedback on your work?',
            'Q6': 'What motivates you most when learning something new?'
        }

        if not all([Q1_answer, Q2_answer, Q3_answer, Q4_answer, Q5_answer, Q6_answer]):
            flash('Answering all the questions is mandatory', 'error')
            return redirect(url_for('auth.assignment'))
        
        prompt = Prompt_gen(Q1_answer, Q2_answer, Q3_answer, Q4_answer, Q5_answer, Q6_answer,
                            Questions['Q1'], Questions['Q2'], Questions['Q3'], Questions['Q4'],
                            Questions['Q5'], Questions['Q6'])
        
        ai = AI()
        ai_response = ai.send_request(prompt)

        if ai_response:
            ai_analysis = ai.parse_ai_response(ai_response)

            profile = Profile(
                Q1_answer=Q1_answer,
                Q2_answer=Q2_answer,
                Q3_answer=Q3_answer,
                Q4_answer=Q4_answer,
                Q5_answer=Q5_answer,
                Q6_answer=Q6_answer,

                learning_style=ai_analysis.get('learning_style'),
                understanding_level=ai_analysis.get('understanding_level'),
                cognitive_level=ai_analysis.get('cognitive_level'),
                attention_span=ai_analysis.get('attention_span'),
                problem_solving_style=ai_analysis.get('problem_solving_style'),
                learning_pace=ai_analysis.get('learning_pace'),
                strengths=', '.join(ai_analysis.get('strengths', [])),
                improvement_areas=', '.join(ai_analysis.get('improvement_areas', [])),
                recommended_learning_methods=', '.join(ai_analysis.get('recommended_learning_methods', [])),
                motivation_factors=', '.join(ai_analysis.get('motivation_factors', [])),
                    
                user_id=user_id
            )

            try:
                db.session.add(profile)
                db.session.commit()
                flash('Psychological profile created successfuly', 'success')
                return redirect(url_for('info.view_info'))
            except Exception as e:
                db.session.rollback()
                flash(f'Error occured: {e}', 'error')
                return redirect(url_for('auth.assignment'))
    return render_template('assignment.html')

@auth_bp.route('/logout')
def logout():
    try:
        session.pop('user', None)
        flash('Logged out successfully', 'success')
        return redirect(url_for('auth.login'))
    except Exception as e:
        flash('Error occured while logging you out.', 'error')
        return redirect(url_for('auth.login'))