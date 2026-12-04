import traceback
import sys

from flask import Flask, jsonify
from flask_cors import CORS
from sqlalchemy import text
import sys
sys.path.append("../backend")
from database import engine, SessionLocal
from models import Smartphone
print("FLASK DATABASE USER:", engine.url.username)
print("FLASK DATABASE NAME:", engine.url.database)
from routes import phone_bp

app = Flask(__name__)
CORS(app)

# Register smartphone API routes
app.register_blueprint(phone_bp)


@app.route("/")
def home():
    return jsonify({
        "project": "Smartphone Competitor Analysis",
        "backend": "Flask",
        "database": "MySQL",
        "status": "Running successfully"
    })


@app.route("/api/health")
def health():
    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))

        return jsonify({
            "status": "success",
            "database": "Connected successfully"
        })

    except Exception as error:
        return jsonify({
            "status": "error",
            "message": str(error)
        }), 500


@app.route("/api/dashboard")
def dashboard():
    try:
        with engine.connect() as connection:
            phones = connection.execute(
                text("SELECT COUNT(*) FROM smartphones")
            ).scalar()

            brands = connection.execute(
                text("SELECT COUNT(DISTINCT brand) FROM smartphones")
            ).scalar()

        return jsonify({
            "total_phones": phones,
            "total_brands": brands,
            "status": "Dashboard API working"
        })

    except Exception as error:
        return jsonify({"error": str(error)}), 500
    
def make_phone(
    brand, model, year, price,
    display=None, refresh=None, processor=None,
    ram=None, storage=None, rear=None, front=None,
    battery=None, charging=None, os_name="Android",
    weight=None, resolution=None, display_type=None
):
    return {
        "brand": brand,
        "model": model,
        "release_year": year,
        "price_inr": price,
        "display_size_inch": display,
        "display_type": display_type,
        "resolution": resolution,
        "refresh_rate_hz": refresh,
        "processor": processor,
        "ram_gb": ram,
        "storage_gb": storage,
        "rear_camera": rear,
        "front_camera": front,
        "battery_mah": battery,
        "charging_w": charging,
        "operating_system": os_name,
        "network": "5G",
        "weight_g": weight
    }


PHONE_DATA = [
    # APPLE (10)
    make_phone("Apple", "iPhone 18 Pro", 2026, 164900, 6.3, 120, "A20 Pro", rear="48MP Triple", front="18MP", os_name="iOS"),
    make_phone("Apple", "iPhone 18 Pro Max", 2026, 179900, 6.9, 120, "A20 Pro", rear="48MP Triple", front="18MP", os_name="iOS"),
    make_phone("Apple", "iPhone Duo", 2026, 299900, 7.6, 120, "A20 Pro", rear="48MP Dual", front="12MP", os_name="iOS"),
    make_phone("Apple", "iPhone Air", 2025, 149900, 6.5, 120, "A19 Pro", rear="48MP", front="18MP", os_name="iOS"),
    make_phone("Apple", "iPhone 17", 2025, 99900, 6.3, 120, "A19", rear="48MP Dual", front="18MP", os_name="iOS"),
    make_phone("Apple", "iPhone 17e", 2026, 79900, 6.1, 60, "A19", rear="48MP", front="12MP", os_name="iOS"),
    make_phone("Apple", "iPhone 17 Pro", 2025, 134900, 6.3, 120, "A19 Pro", rear="48MP Triple", front="18MP", os_name="iOS"),
    make_phone("Apple", "iPhone 17 Pro Max", 2025, 149900, 6.9, 120, "A19 Pro", rear="48MP Triple", front="18MP", os_name="iOS"),
    make_phone("Apple", "iPhone 16", 2024, 69900, 6.1, 60, "A18", rear="48MP Dual", front="12MP", os_name="iOS"),
    make_phone("Apple", "iPhone 16 Pro", 2024, 109900, 6.3, 120, "A18 Pro", rear="48MP Triple", front="12MP", os_name="iOS"),

    # SAMSUNG (10)
    make_phone("Samsung", "Galaxy S26", 2026, 87999, 6.3, 120, "Snapdragon 8 Elite Gen 5 / Exynos 2600", 12, 256, "50MP Triple", "12MP", 4300, 25, weight=167),
    make_phone("Samsung", "Galaxy S26+", 2026, 119999, 6.7, 120, "Snapdragon 8 Elite Gen 5 / Exynos 2600", 12, 256, "50MP Triple", "12MP", 4900, 45, weight=190),
    make_phone("Samsung", "Galaxy S26 Ultra", 2026, 139999, 6.9, 120, "Snapdragon 8 Elite Gen 5", 12, 256, "200MP Quad", "12MP", 5000, 60),
    make_phone("Samsung", "Galaxy S26 FE", 2026, 79999, 6.7, 120, "Exynos 2500", 8, 256, "50MP Triple", "12MP", 4900, 45),
    make_phone("Samsung", "Galaxy S25", 2025, 74999, 6.2, 120, "Snapdragon 8 Elite", 12, 256, "50MP Triple", "12MP", 4000, 25),
    make_phone("Samsung", "Galaxy S25+", 2025, 99999, 6.7, 120, "Snapdragon 8 Elite", 12, 256, "50MP Triple", "12MP", 4900, 45),
    make_phone("Samsung", "Galaxy S25 Ultra", 2025, 129999, 6.9, 120, "Snapdragon 8 Elite", 12, 256, "200MP Quad", "12MP", 5000, 45),
    make_phone("Samsung", "Galaxy Z Fold7", 2025, 174999, 8.0, 120, "Snapdragon 8 Elite", 12, 256, "50MP Triple", "10MP", 4400, 25),
    make_phone("Samsung", "Galaxy Z Flip7", 2025, 109999, 6.9, 120, "Exynos 2500", 12, 256, "50MP Dual", "10MP", 4300, 25),
    make_phone("Samsung", "Galaxy A56", 2025, 41999, 6.7, 120, "Exynos 1580", 8, 128, "50MP Triple", "12MP", 5000, 45),

    # GOOGLE (5)
    make_phone("Google", "Pixel 11", 2026, 89999, 6.3, 120, "Google Tensor G6", 12, 256, "48MP Triple", "10.5MP", 4985, 30, weight=197),
    make_phone("Google", "Pixel 11 Pro Fold", 2026, 186999, 8.0, 120, "Google Tensor G6", 16, 256, "48MP Triple", "10MP", 4806, 30),
    make_phone("Google", "Pixel 10", 2025, 79999, 6.3, 120, "Google Tensor G5", 12, 128, "48MP Triple", "10.5MP", 4970, 30),
    make_phone("Google", "Pixel 10 Pro", 2025, 109999, 6.3, 120, "Google Tensor G5", 16, 256, "50MP Triple", "42MP", 4870, 30, weight=207),
    make_phone("Google", "Pixel 9a", 2025, 49999, 6.3, 120, "Google Tensor G4", 8, 128, "48MP Dual", "13MP", 5100, 23),

    # ONEPLUS (5)
    make_phone("OnePlus", "OnePlus 15", 2026, 72999, 6.78, 165, "Snapdragon 8 Elite Gen 5", 12, 256, "50MP Triple", "32MP", 7300, 120, weight=211),
    make_phone("OnePlus", "OnePlus 13", 2025, 69999, 6.82, 120, "Snapdragon 8 Elite", 12, 256, "50MP Triple", "32MP", 6000, 100),
    make_phone("OnePlus", "OnePlus 13R", 2025, 42999, 6.78, 120, "Snapdragon 8 Gen 3", 12, 256, "50MP Triple", "16MP", 6000, 80),
    make_phone("OnePlus", "Nord 5", 2025, 31999, 6.83, 144, "Snapdragon 8s Gen 3", 8, 256, "50MP Dual", "50MP", 6800, 80),
    make_phone("OnePlus", "Nord CE5", 2025, 24999, 6.77, 120, "Dimensity 8350", 8, 128, "50MP Dual", "16MP", 7100, 80),

    # XIAOMI AND REDMI (6)
    make_phone("Xiaomi", "Xiaomi 17", 2026, 89999, 6.3, 120, "Snapdragon 8 Elite Gen 5", 12, 256, "50MP Triple", "32MP", 6330, 100),
    make_phone("Xiaomi", "Xiaomi 17 Ultra", 2026, 119999, 6.8, 120, "Snapdragon 8 Elite Gen 5", 16, 512, "50MP Triple", "32MP", 6000, 90),
    make_phone("Xiaomi", "Xiaomi 15", 2025, 64999, 6.36, 120, "Snapdragon 8 Elite", 12, 256, "50MP Triple", "32MP", 5240, 90),
    make_phone("Xiaomi", "Xiaomi 15 Ultra", 2025, 109999, 6.73, 120, "Snapdragon 8 Elite", 16, 512, "50MP Quad", "32MP", 5410, 90),
    make_phone("Redmi", "Redmi Note 15 Pro+", 2026, 34999, 6.7, 120, "Snapdragon series", 8, 256, "200MP Triple", "20MP", 6000, 90),
    make_phone("Redmi", "Redmi Note 14 Pro+", 2025, 30999, 6.67, 120, "Snapdragon 7s Gen 3", 8, 256, "200MP Triple", "20MP", 6200, 90),

    # VIVO (4)
    make_phone("vivo", "X300", 2026, 83999, 6.31, 120, "Dimensity 9500", 12, 256, "200MP Triple", "50MP", 6040, 90, weight=190),
    make_phone("vivo", "X300 Pro", 2026, 99999, 6.78, 120, "Dimensity 9500", 16, 512, "200MP Triple", "50MP", 6510, 90),
    make_phone("vivo", "X200 FE", 2025, 54999, 6.31, 120, "Dimensity 9300+", 12, 256, "50MP Triple", "50MP", 6500, 90),
    make_phone("vivo", "V60", 2025, 36999, 6.77, 120, "Snapdragon 7 Gen 4", 8, 128, "50MP Triple", "50MP", 6500, 90),

    # OPPO (4)
    make_phone("OPPO", "Find X10", 2026, None, 6.7, 120, "MediaTek Dimensity series", 12, 256, "50MP", None, 7200, None),
    make_phone("OPPO", "Find X9", 2025, 74999, 6.59, 120, "Dimensity 9500", 12, 256, "50MP Triple", "32MP", 7025, 80),
    make_phone("OPPO", "Reno15c", 2026, 34999, 6.7, 120, "Snapdragon 6 Gen 1", 8, 128, "50MP", "32MP", 7000, None),
    make_phone("OPPO", "Reno14 Pro", 2025, 49999, 6.83, 120, "Dimensity 8450", 12, 256, "50MP Triple", "50MP", 6200, 80),

    # REALME (2)
    make_phone("realme", "GT8 Pro", 2026, 69999, 6.79, 144, "Snapdragon 8 Elite Gen 5", 16, 512, "50MP Triple", "32MP", 7000, 120),
    make_phone("realme", "15 Pro", 2025, 29999, 6.8, 144, "Snapdragon 7 Gen 4", 8, 256, "50MP Dual", "50MP", 7000, 80),

    # NOTHING (2)
    make_phone("Nothing", "Phone 3", 2025, 79999, 6.67, 120, "Snapdragon 8s Gen 4", 12, 256, "50MP Triple", "50MP", 5150, 65),
    make_phone("Nothing", "Phone 3a Pro", 2025, 29999, 6.77, 120, "Snapdragon 7s Gen 3", 8, 128, "50MP Triple", "50MP", 5000, 50),

    # MOTOROLA (2)
    make_phone("Motorola", "Edge 60 Pro", 2025, 29999, 6.7, 120, "Dimensity 8350", 8, 256, "50MP Triple", "50MP", 6000, 90),
    make_phone("Motorola", "Razr 60 Ultra", 2025, 99999, 7.0, 165, "Snapdragon 8 Elite", 16, 512, "50MP Dual", "50MP", 4700, 68),
]

# Verified smartphone specifications
# Values represent the base storage configuration where applicable.

PHONE_SPECS = {

    # APPLE
    "iPhone 16": {
        "storage_gb": 128,
        "resolution": "2556x1179",
        "display_type": "OLED"
    },

    "iPhone 16 Pro": {
        "storage_gb": 128,
        "resolution": "2622x1206",
        "display_type": "OLED"
    },

    "iPhone 17": {
        "storage_gb": 256,
        "resolution": "2622x1206",
        "display_type": "OLED"
    },

    "iPhone 17 Pro": {
        "storage_gb": 256,
        "resolution": "2622x1206",
        "display_type": "OLED"
    },

    "iPhone 17 Pro Max": {
        "storage_gb": 256,
        "resolution": "2868x1320",
        "display_type": "OLED"
    },

    # GOOGLE
    "Pixel 10": {
        "ram_gb": 12,
        "storage_gb": 128,
        "battery_mah": 4970,
        "resolution": "2424x1080",
        "display_type": "OLED"
    },

    "Pixel 11": {
        "ram_gb": 12,
        "storage_gb": 256,
        "battery_mah": 4985,
        "resolution": "2424x1080",
        "display_type": "OLED"
    },

    "Pixel 11 Pro Fold": {
        "ram_gb": 16,
        "storage_gb": 256,
        "battery_mah": 4806,
        "resolution": "2076x2152",
        "display_type": "OLED"
    },

    # ONEPLUS
    "OnePlus 13": {
        "ram_gb": 12,
        "storage_gb": 256,
        "battery_mah": 6000,
        "resolution": "3168x1440",
        "display_type": "LTPO AMOLED"
    },

    "OnePlus 13R": {
        "ram_gb": 12,
        "storage_gb": 256,
        "battery_mah": 6000,
        "resolution": "2780x1264",
        "display_type": "LTPO AMOLED"
    },

    "Nord 5": {
        "ram_gb": 8,
        "storage_gb": 256,
        "battery_mah": 6800,
        "resolution": "2800x1272",
        "display_type": "AMOLED"
    },

    # OPPO
    "Find X9": {
        "ram_gb": 12,
        "storage_gb": 256,
        "battery_mah": 7025,
        "resolution": "2760x1256",
        "display_type": "AMOLED"
    },

    # REALME
    "GT8 Pro": {
        "ram_gb": 16,
        "storage_gb": 512,
        "battery_mah": 7000,
        "resolution": "3136x1440",
        "display_type": "AMOLED"
    },

    # VIVO
    "X300 Pro": {
        "ram_gb": 16,
        "storage_gb": 512,
        "battery_mah": 6510,
        "resolution": "2800x1260",
        "display_type": "AMOLED"
    }
}

# ==========================================
# SMARTPHONE SPECIFICATIONS
# Lowest available configuration where known
# ==========================================

PHONE_SPECS = {

    # APPLE
    "iPhone 16": {
        "storage_gb": 128,
        "resolution": "2556x1179",
        "display_type": "OLED"
    },
    "iPhone 16 Pro": {
        "storage_gb": 128,
        "resolution": "2622x1206",
        "display_type": "OLED"
    },
    "iPhone 17": {
        "storage_gb": 256,
        "resolution": "2622x1206",
        "display_type": "OLED"
    },
    "iPhone 17 Pro": {
        "storage_gb": 256,
        "resolution": "2622x1206",
        "display_type": "OLED"
    },
    "iPhone 17 Pro Max": {
        "storage_gb": 256,
        "resolution": "2868x1320",
        "display_type": "OLED"
    },
    "iPhone Air": {
        "storage_gb": 256,
        "resolution": "2736x1260",
        "display_type": "OLED"
    },

    # GOOGLE
    "Pixel 10": {
        "ram_gb": 12,
        "storage_gb": 128,
        "battery_mah": 4970,
        "resolution": "2424x1080",
        "display_type": "OLED"
    },
    "Pixel 10 Pro": {
        "ram_gb": 16,
        "storage_gb": 256,
        "resolution": "2856x1280",
        "display_type": "LTPO OLED"
    },
    "Pixel 9a": {
        "ram_gb": 8,
        "storage_gb": 128,
        "battery_mah": 5100,
        "resolution": "2424x1080",
        "display_type": "pOLED"
    },

    # ONEPLUS
    "OnePlus 13": {
        "ram_gb": 12,
        "storage_gb": 256,
        "battery_mah": 6000,
        "resolution": "3168x1440",
        "display_type": "LTPO AMOLED"
    },
    "OnePlus 13R": {
        "ram_gb": 12,
        "storage_gb": 256,
        "battery_mah": 6000,
        "resolution": "2780x1264",
        "display_type": "LTPO AMOLED"
    },
    "Nord 5": {
        "ram_gb": 8,
        "storage_gb": 256,
        "battery_mah": 6800,
        "resolution": "2800x1272",
        "display_type": "AMOLED"
    },
    "Nord CE5": {
        "ram_gb": 8,
        "storage_gb": 128,
        "battery_mah": 7100,
        "resolution": "2392x1080",
        "display_type": "AMOLED"
    },

    # XIAOMI
    "Xiaomi 15": {
        "ram_gb": 12,
        "storage_gb": 256,
        "battery_mah": 5240,
        "resolution": "2670x1200",
        "display_type": "AMOLED"
    },
    "Xiaomi 15 Ultra": {
        "ram_gb": 16,
        "storage_gb": 512,
        "battery_mah": 5410,
        "resolution": "3200x1440",
        "display_type": "AMOLED"
    },
    "Redmi Note 14 Pro+": {
        "ram_gb": 8,
        "storage_gb": 256,
        "battery_mah": 6200,
        "resolution": "2712x1220",
        "display_type": "AMOLED"
    },

    # VIVO
    "X200 FE": {
        "ram_gb": 12,
        "storage_gb": 256,
        "battery_mah": 6500,
        "resolution": "2640x1216",
        "display_type": "AMOLED"
    },
    "X300": {
        "ram_gb": 12,
        "storage_gb": 256,
        "battery_mah": 6040,
        "resolution": "2640x1216",
        "display_type": "AMOLED"
    },

    # OPPO
    "Reno14 Pro": {
        "ram_gb": 12,
        "storage_gb": 256,
        "battery_mah": 6200,
        "resolution": "2800x1272",
        "display_type": "AMOLED"
    },

    # REALME
    "15 Pro": {
        "ram_gb": 8,
        "storage_gb": 128,
        "battery_mah": 7000,
        "resolution": "2800x1280",
        "display_type": "AMOLED"
    },
    "GT8 Pro": {
        "ram_gb": 16,
        "storage_gb": 512,
        "battery_mah": 7000,
        "resolution": "3136x1440",
        "display_type": "AMOLED"
    },

    # NOTHING
    "Phone 3": {
        "ram_gb": 12,
        "storage_gb": 256,
        "battery_mah": 5150,
        "resolution": "1260x2800",
        "display_type": "AMOLED"
    },
    "Phone 3a Pro": {
        "ram_gb": 8,
        "storage_gb": 128,
        "battery_mah": 5000,
        "resolution": "2392x1080",
        "display_type": "AMOLED"
    },

    # MOTOROLA
    "Edge 60 Pro": {
        "ram_gb": 8,
        "storage_gb": 256,
        "battery_mah": 6000,
        "resolution": "2712x1220",
        "display_type": "pOLED"
    },
    "Razr 60 Ultra": {
        "ram_gb": 16,
        "storage_gb": 512,
        "battery_mah": 4700,
        "resolution": "2992x1224",
        "display_type": "pOLED"
    }
}


for phone in PHONE_DATA:

    specifications = PHONE_SPECS.get(phone["model"])

    if specifications:
        for field, value in specifications.items():
            if value is not None:
                phone[field] = value



# Apply verified specifications to phone records
for phone in PHONE_DATA:

    specifications = PHONE_SPECS.get(phone["model"])

    if specifications:

        for field, value in specifications.items():
            phone[field] = value


def convert_phone_to_dict(phone_data):

    # If the data is already a dictionary
    if isinstance(phone_data, dict):
        return phone_data

    # If the data is a SQLAlchemy Smartphone object
    if isinstance(phone_data, Smartphone):
        return {
            column.name: getattr(phone_data, column.name)
            for column in Smartphone.__table__.columns
            if column.name != "id"
        }

    raise TypeError(
        f"Unsupported phone data type: {type(phone_data)}"
    )


def seed_smartphones():

    db = SessionLocal()

    inserted = 0
    updated = 0

    try:
        for phone_data in PHONE_DATA:

            existing = db.query(Smartphone).filter(
                Smartphone.brand == phone_data["brand"],
                Smartphone.model == phone_data["model"]
            ).first()

            if existing:

                for key, value in phone_data.items():
                    if value is not None and hasattr(existing, key):
                        setattr(existing, key, value)

                updated += 1

            else:
                db.add(Smartphone(**phone_data))
                inserted += 1

        db.commit()

        print("\nDATASET UPDATED SUCCESSFULLY")
        print("Inserted:", inserted)
        print("Updated:", updated)
        print("Total:", db.query(Smartphone).count())

    except Exception as error:
        db.rollback()
        print("Dataset update failed:", error)
        traceback.print_exc()

    finally:
        db.close()


if __name__ == "__main__":
    if "--seed" in sys.argv:
        seed_smartphones()
    else:
        app.run(debug=True, port=5001)