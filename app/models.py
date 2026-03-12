from app import db
from sqlalchemy.dialects.postgresql import JSONB

class FormData(db.Model):
    __tablename__ = 'form_data'
    
    id = db.Column(db.Integer, primary_key=True)
    inputs = db.Column(JSONB, nullable=False)
    created_at = db.Column(db.DateTime, default=db.func.now())
    
    def to_dict(self):
        return {
            'id': self.id,
            'inputs': self.inputs,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }