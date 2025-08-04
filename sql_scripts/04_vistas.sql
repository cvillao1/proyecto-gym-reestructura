
-- VISTAS

-- 1. Vista clientes con membresía actual
CREATE OR REPLACE VIEW vista_clientes_membresia AS
SELECT c.id_cliente, c.nombre, m.tipo, m.estado, p.fecha_pago
FROM clientes c
JOIN pagos p ON c.id_cliente = p.id_cliente
JOIN membresias m ON m.id_membresia = p.id_membresia;

-- 2. Vista de entrenadores con sus clases
CREATE OR REPLACE VIEW vista_entrenadores_clases AS
SELECT e.id_entrenador, e.especialidad, COUNT(c.id_clase) AS total_clases
FROM entrenadores e
LEFT JOIN clases c ON c.id_entrenador = e.id_entrenador
GROUP BY e.id_entrenador;
