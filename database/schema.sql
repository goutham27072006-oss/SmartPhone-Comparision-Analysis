
CREATE DATABASE IF NOT EXISTS smartphone_competitor_analysis
CHARACTER SET utf8mb4
COLLATE utf8mb4_unicode_ci;

USE smartphone_competitor_analysis;

CREATE TABLE IF NOT EXISTS smartphones (
    id INT PRIMARY KEY AUTO_INCREMENT,

    brand VARCHAR(100) NOT NULL,
    model VARCHAR(150) NOT NULL,

    release_year INT,
    price_inr INT,

    display_size_inch DECIMAL(4,2),
    display_type VARCHAR(100),
    resolution VARCHAR(50),
    refresh_rate_hz INT,

    processor VARCHAR(150),
    ram_gb INT,
    storage_gb INT,

    rear_camera VARCHAR(150),
    front_camera VARCHAR(100),

    battery_mah INT,
    charging_w INT,

    operating_system VARCHAR(150),
    network VARCHAR(50),
    weight_g INT,

    INDEX idx_brand (brand),
    INDEX idx_model (model)
);
