
from flask import Blueprint,request,jsonify
from database import db
from models import Kudos
bp=Blueprint("api",__name__)
@bp.get("/kudos/feed")
def feed():
    return jsonify([{"id":k.id,"message":k.message} for k in Kudos.query.filter_by(is_visible=True)])
@bp.post("/kudos")
def create():
    d=request.json
    if not d.get("message"): return {"error":"message required"},400
    k=Kudos(sender_id=d["sender_id"],receiver_id=d["receiver_id"],message=d["message"][:500])
    db.session.add(k);db.session.commit()
    return {"status":"created","id":k.id},201
@bp.put("/admin/kudos/<int:kid>/hide")
def hide(kid):
    k=Kudos.query.get_or_404(kid);k.is_visible=False;db.session.commit();return {"status":"hidden"}
@bp.delete("/admin/kudos/<int:kid>")
def delete(kid):
    k=Kudos.query.get_or_404(kid);db.session.delete(k);db.session.commit();return {"status":"deleted"}
