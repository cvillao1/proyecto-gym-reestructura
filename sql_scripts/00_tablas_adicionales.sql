
-- Nuevas tablas

-- Tabla de productos del gimnasio
CREATE TABLE productos (
    id_producto SERIAL PRIMARY KEY,
    nombre VARCHAR(100),
    precio NUMERIC(6,2),
    stock INTEGER
);

-- Tabla de ventas de productos
CREATE TABLE ventas (
    id_venta SERIAL PRIMARY KEY,
    id_cliente INTEGER REFERENCES clientes(id_cliente),
    id_producto INTEGER REFERENCES productos(id_producto),
    cantidad INTEGER,
    fecha_venta DATE
);

-- Tabla de encuestas de satisfacción
CREATE TABLE encuestas (
    id_encuesta SERIAL PRIMARY KEY,
    id_cliente INTEGER REFERENCES clientes(id_cliente),
    puntuacion INTEGER CHECK (puntuacion BETWEEN 1 AND 5),
    comentario TEXT,
    fecha DATE
);
