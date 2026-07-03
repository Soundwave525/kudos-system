
from database import db
from datetime import datetime
class Kudos(db.Model):
    id=db.Column(db.Integer,primary_key=True)
    sender_id=db.Column(db.Integer,nullable=False)
    receiver_id=db.Column(db.Integer,nullable=False)
    message=db.Column(db.String(500),nullable=False)
    created_at=db.Column(db.DateTime,default=datetime.utcnow)
    is_visible=db.Column(db.Boolean,default=True)
    moderated_by=db.Column(db.Integer)
    moderation_reason=db.Column(db.String(200))
