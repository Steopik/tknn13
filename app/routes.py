from flask import Blueprint, render_template, request, jsonify
from app import db
from app.models import FormData

main_bp = Blueprint('main', __name__)

@main_bp.route('/')
def form():
    return render_template('form.html')

@main_bp.route('/submit', methods=['POST'])
def submit():
    data = {k: v for k, v in request.form.items() if k.startswith('name_')}
    if not data:
        return jsonify({'error': 'No data provided'}), 400
    
    entry = FormData(inputs=data)
    db.session.add(entry)
    db.session.commit()
    
    return jsonify({'status': 'success', 'id': entry.id})

@main_bp.route('/results')
def results():
    entries = FormData.query.order_by(FormData.created_at.desc()).all()
    return render_template('results.html', entries=[e.to_dict() for e in entries])

@main_bp.route('/api/data')
def api_data():
    entries = FormData.query.order_by(FormData.created_at.desc()).all()
    return jsonify([e.to_dict() for e in entries])