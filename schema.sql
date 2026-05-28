-- ============================================================
--  Nexora IT Services – Database Schema
--  Run as MySQL user: flask / database: flask
-- ============================================================

CREATE DATABASE IF NOT EXISTS flask
  CHARACTER SET utf8mb4
  COLLATE utf8mb4_unicode_ci;

USE flask;

-- ── Citas (appointment requests) ───────────────────────────
CREATE TABLE IF NOT EXISTS citas (
    id          INT AUTO_INCREMENT PRIMARY KEY,
    nombre      VARCHAR(120)  NOT NULL,
    empresa     VARCHAR(120),
    email       VARCHAR(180)  NOT NULL,
    telefono    VARCHAR(30),
    servicio    VARCHAR(100)  NOT NULL,
    fecha       DATE          NOT NULL,
    hora        TIME          NOT NULL,
    mensaje     TEXT,
    estado      ENUM('pendiente','confirmada','cancelada') DEFAULT 'pendiente',
    created_at  DATETIME      NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- ── Contactos (lead / inquiry form) ────────────────────────
CREATE TABLE IF NOT EXISTS contactos (
    id          INT AUTO_INCREMENT PRIMARY KEY,
    nombre      VARCHAR(120)  NOT NULL,
    empresa     VARCHAR(120),
    email       VARCHAR(180)  NOT NULL,
    telefono    VARCHAR(30),
    asunto      VARCHAR(200),
    mensaje     TEXT          NOT NULL,
    leido       TINYINT(1)    DEFAULT 0,
    created_at  DATETIME      NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- ── Reseñas (testimonials) ──────────────────────────────────
CREATE TABLE IF NOT EXISTS resenas (
    id          INT AUTO_INCREMENT PRIMARY KEY,
    nombre      VARCHAR(120)  NOT NULL,
    empresa     VARCHAR(120),
    cargo       VARCHAR(100),
    valoracion  TINYINT       NOT NULL DEFAULT 5
                  CHECK (valoracion BETWEEN 1 AND 5),
    comentario  TEXT          NOT NULL,
    aprobada    TINYINT(1)    DEFAULT 0,
    created_at  DATETIME      NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- ── Optional: seed a couple of approved demo reviews ────────
INSERT INTO resenas (nombre, empresa, cargo, valoracion, comentario, aprobada, created_at) VALUES
('Carlos Méndez',  'Innotec SL',      'CTO',              5, 'Nexora transformó por completo nuestra infraestructura cloud. Tiempo de respuesta brutal y cero incidencias en 8 meses.', 1, NOW()),
('Laura Sánchez',  'Grupo Alianza',   'Directora IT',     5, 'El equipo de Nexora entiende el negocio antes de proponer soluciones. Relación calidad-precio inmejorable.', 1, NOW()),
('Marc Puigdomènech', 'Startupcat',   'CEO',              4, 'Onboarding muy ágil y soporte 24/7 real. Los dashboards de monitorización son una joya.', 1, NOW());
