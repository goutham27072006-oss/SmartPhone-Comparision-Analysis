
from flask import Blueprint, jsonify, request
from sqlalchemy import or_
from database import SessionLocal
from models import Smartphone

phone_bp = Blueprint("phones", __name__)


def phone_to_dict(phone):
    return {
        "id": phone.id,
        "brand": phone.brand,
        "model": phone.model,
        "release_year": phone.release_year,
        "price_inr": phone.price_inr,
        "display_size_inch": phone.display_size_inch,
        "display_type": phone.display_type,
        "resolution": phone.resolution,
        "refresh_rate_hz": phone.refresh_rate_hz,
        "processor": phone.processor,
        "ram_gb": phone.ram_gb,
        "storage_gb": phone.storage_gb,
        "rear_camera": phone.rear_camera,
        "front_camera": phone.front_camera,
        "battery_mah": phone.battery_mah,
        "charging_w": phone.charging_w,
        "operating_system": phone.operating_system,
        "network": phone.network,
        "weight_g": phone.weight_g
    }


@phone_bp.route("/api/phones", methods=["GET"])
def get_phones():
    db = SessionLocal()

    try:
        query = db.query(Smartphone)

        search = request.args.get("search", "").strip()
        brand = request.args.get("brand", "").strip()

        if search:
            pattern = f"%{search}%"
            query = query.filter(
                or_(
                    Smartphone.brand.ilike(pattern),
                    Smartphone.model.ilike(pattern),
                    Smartphone.processor.ilike(pattern)
                )
            )

        if brand:
            query = query.filter(Smartphone.brand.ilike(brand))

        phones = query.order_by(
            Smartphone.brand,
            Smartphone.model
        ).all()

        return jsonify({
            "total": len(phones),
            "phones": [phone_to_dict(phone) for phone in phones]
        })

    except Exception as error:
        return jsonify({"error": str(error)}), 500

    finally:
        db.close()


@phone_bp.route("/api/phones/<int:phone_id>", methods=["GET"])
def get_phone(phone_id):
    db = SessionLocal()

    try:
        phone = db.query(Smartphone).filter(
            Smartphone.id == phone_id
        ).first()

        if not phone:
            return jsonify({"error": "Phone not found"}), 404

        return jsonify(phone_to_dict(phone))

    except Exception as error:
        return jsonify({"error": str(error)}), 500

    finally:
        db.close()


@phone_bp.route("/api/brands", methods=["GET"])
def get_brands():
    db = SessionLocal()

    try:
        brands = [
            row[0] for row in
            db.query(Smartphone.brand)
            .distinct()
            .order_by(Smartphone.brand)
            .all()
        ]

        return jsonify(brands)

    except Exception as error:
        return jsonify({"error": str(error)}), 500

    finally:
        db.close()


@phone_bp.route("/api/compare", methods=["GET"])
def compare_phones():
    db = SessionLocal()

    try:
        phone1_id = request.args.get("phone1", type=int)
        phone2_id = request.args.get("phone2", type=int)

        if not phone1_id or not phone2_id:
            return jsonify({
                "error": "Provide phone1 and phone2 IDs"
            }), 400

        if phone1_id == phone2_id:
            return jsonify({
                "error": "Select two different smartphones"
            }), 400

        phone1 = db.query(Smartphone).filter(
            Smartphone.id == phone1_id
        ).first()

        phone2 = db.query(Smartphone).filter(
            Smartphone.id == phone2_id
        ).first()

        if not phone1 or not phone2:
            return jsonify({
                "error": "One or both smartphones were not found"
            }), 404

        return jsonify({
            "phone1": phone_to_dict(phone1),
            "phone2": phone_to_dict(phone2)
        })

    except Exception as error:
        return jsonify({"error": str(error)}), 500

    finally:
        db.close()
