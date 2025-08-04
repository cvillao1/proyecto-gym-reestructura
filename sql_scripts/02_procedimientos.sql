
-- PROCEDIMIENTOS ALMACENADOS

-- 1. Registrar pago
CREATE OR REPLACE PROCEDURE registrar_pago(p_id_cliente INT, p_id_membresia INT, p_metodo VARCHAR)
LANGUAGE plpgsql
AS $$
BEGIN
    INSERT INTO pagos (id_cliente, id_membresia, fecha_pago, metodo_pago)
    VALUES (p_id_cliente, p_id_membresia, CURRENT_DATE, p_metodo);
END;
$$;

-- 2. Asignar rutina
CREATE OR REPLACE PROCEDURE asignar_rutina(p_id_cliente INT, p_id_entrenador INT, p_objetivo VARCHAR)
LANGUAGE plpgsql
AS $$
BEGIN
    INSERT INTO rutinas (id_cliente, id_entrenador, objetivo, fecha_asignacion)
    VALUES (p_id_cliente, p_id_entrenador, p_objetivo, CURRENT_DATE);
END;
$$;

-- 3. Registrar bitácora
CREATE OR REPLACE PROCEDURE registrar_bitacora(p_usuario VARCHAR, p_tabla TEXT, p_tipo TEXT, p_descripcion TEXT)
LANGUAGE plpgsql
AS $$
BEGIN
    INSERT INTO bitacora (usuario, hora_ingreso, hora_salida, ip, navegador, host, tabla_afectada, tipo_accion, descripcion)
    VALUES (p_usuario, now(), now(), '127.0.0.1', 'Desconocido', 'localhost', p_tabla, p_tipo, p_descripcion);
END;
$$;

-- 4. Cancelar membresía de cliente
CREATE OR REPLACE PROCEDURE cancelar_membresia(p_id_cliente INT)
LANGUAGE plpgsql
AS $$
BEGIN
    UPDATE membresias SET estado = 'cancelada'
    WHERE id_membresia IN (
        SELECT id_membresia FROM pagos WHERE id_cliente = p_id_cliente
    );
END;
$$;
