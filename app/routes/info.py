from flask import Blueprint, request, flash, redirect, url_for, render_template, url_for, session
from app.models import User, db, Profile

info_bp = Blueprint('info', __name__)

@info_bp.route('/view_info', methods=['POST', 'GET'])
def view_info():
    if 'user' not in session:
        flash('Please login first', 'error')
        return redirect(url_for('auth.login'))
    
    user_id = session['user']['id']
    
    profile = Profile.query.filter_by(user_id=user_id).first()
    if not profile:
        flash('Please complete the assessment first', 'error')
        return redirect(url_for('auth.assignment'))
    
    return render_template('info.html', profile=profile)