from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
import os
import time

app = Flask(__name__)

# 🔥 берем строку подключения из Docker env
app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv(
    "DATABASE_URL",
    "postgresql://ads_user:ads_password@localhost:5432/ads_db"
)

app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)


# =========================
# 📦 МОДЕЛЬ
# =========================
class Ad(db.Model):
    __tablename__ = 'ads'

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(255), nullable=False)
    description = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    owner = db.Column(db.String(100), nullable=False)

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "created_at": self.created_at.isoformat(),
            "owner": self.owner
        }


# =========================
# ⏳ ожидание Postgres (важно для Docker)
# =========================
def wait_for_db():
    """Ждём пока Postgres поднимется"""
    while True:
        try:
            db.engine.connect()
            break
        except Exception:
            print("⏳ Waiting for DB...")
            time.sleep(2)


with app.app_context():
    wait_for_db()
    db.create_all()


# =========================
# 🟢 CREATE
# =========================
@app.route('/ads', methods=['POST'])
def create_ad():
    data = request.get_json()

    ad = Ad(
        title=data['title'],
        description=data['description'],
        owner=data['owner']
    )

    db.session.add(ad)
    db.session.commit()

    return jsonify(ad.to_dict()), 201


# =========================
# 🔵 READ
# =========================
@app.route('/ads/<int:ad_id>', methods=['GET'])
def get_ad(ad_id):
    ad = Ad.query.get(ad_id)

    if not ad:
        return jsonify({"error": "Ad not found"}), 404

    return jsonify(ad.to_dict())


# =========================
# 🟡 UPDATE (PUT)
# =========================
@app.route('/ads/<int:ad_id>', methods=['PUT'])
def update_ad(ad_id):
    ad = Ad.query.get(ad_id)

    if not ad:
        return jsonify({"error": "Ad not found"}), 404

    data = request.get_json()

    ad.title = data.get('title', ad.title)
    ad.description = data.get('description', ad.description)
    ad.owner = data.get('owner', ad.owner)

    db.session.commit()

    return jsonify(ad.to_dict())


# =========================
# 🔴 DELETE
# =========================
@app.route('/ads/<int:ad_id>', methods=['DELETE'])
def delete_ad(ad_id):
    ad = Ad.query.get(ad_id)

    if not ad:
        return jsonify({"error": "Ad not found"}), 404

    db.session.delete(ad)
    db.session.commit()

    return jsonify({"message": "Ad deleted"})


# =========================
# 🚀 RUN
# =========================
@app.route('/')
def index():
    return {"status": "API running in Docker"}


if __name__ == '__main__':
    app.run(host="0.0.0.0", port=5000, debug=True)