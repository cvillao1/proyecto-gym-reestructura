
-- FUNCIONES ÚTILES

-- 1. Obtener el total pagado por un cliente
CREATE OR REPLACE FUNCTION total_pagado_cliente(p_id_cliente INT)
RETURNS NUMERIC AS $$
    SELECT COALESCE(SUM(precio), 0)
    FROM pagos p
    JOIN membresias m ON m.id_membresia = p.id_membresia
    WHERE p.id_cliente = p_id_cliente;
$$ LANGUAGE SQL;

-- 2. Verificar estado de membresía
CREATE OR REPLACE FUNCTION estado_membresia(p_id_cliente INT)
RETURNS VARCHAR AS $$
DECLARE
    estado VARCHAR;
BEGIN
    SELECT m.estado INTO estado
    FROM pagos p
    JOIN membresias m ON m.id_membresia = p.id_membresia
    WHERE p.id_cliente = p_id_cliente
    ORDER BY fecha_pago DESC
    LIMIT 1;

    RETURN COALESCE(estado, 'No registrado');
END;
$$ LANGUAGE plpgsql;

-- 3. Obtener cantidad de clases asistidas por cliente
CREATE OR REPLACE FUNCTION clases_asistidas(p_id_cliente INT)
RETURNS INT AS $$
    SELECT COUNT(*) FROM asistencias_clases WHERE id_cliente = p_id_cliente;
$$ LANGUAGE SQL;

-- 4. Consultar entrenadores activos
CREATE OR REPLACE FUNCTION entrenadores_con_clases()
RETURNS TABLE(entrenador_id INT, clases INT) AS $$
    SELECT id_entrenador, COUNT(*) as clases
    FROM clases
    GROUP BY id_entrenador;
$$ LANGUAGE SQL;
