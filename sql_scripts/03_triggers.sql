
-- TRIGGERS

-- 1. Bitácora al actualizar cliente
CREATE OR REPLACE FUNCTION log_update_cliente()
RETURNS TRIGGER AS $$
BEGIN
    CALL registrar_bitacora(current_user, 'clientes', 'UPDATE', 'Cliente actualizado');
    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

CREATE TRIGGER trg_update_cliente
AFTER UPDATE ON clientes
FOR EACH ROW EXECUTE FUNCTION log_update_cliente();

-- 2. Verificar membresía activa antes de pago
CREATE OR REPLACE FUNCTION validar_membresia()
RETURNS TRIGGER AS $$
BEGIN
    IF (SELECT estado FROM membresias WHERE id_membresia = NEW.id_membresia) != 'activa' THEN
        RAISE EXCEPTION 'No se puede registrar pago: membresía inactiva';
    END IF;
    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

CREATE TRIGGER trg_validar_membresia
BEFORE INSERT ON pagos
FOR EACH ROW EXECUTE FUNCTION validar_membresia();

-- 3. Asistencia genera bitácora
CREATE OR REPLACE FUNCTION log_asistencia()
RETURNS TRIGGER AS $$
BEGIN
    CALL registrar_bitacora(current_user, 'asistencias_clases', 'INSERT', 'Asistencia registrada');
    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

CREATE TRIGGER trg_insert_asistencia
AFTER INSERT ON asistencias_clases
FOR EACH ROW EXECUTE FUNCTION log_asistencia();

-- 4. Expirar membresía automáticamente
CREATE OR REPLACE FUNCTION expirar_membresia()
RETURNS TRIGGER AS $$
BEGIN
    IF CURRENT_DATE > NEW.fecha_pago + (SELECT duracion_dias FROM membresias WHERE id_membresia = NEW.id_membresia) THEN
        UPDATE membresias SET estado = 'expirada' WHERE id_membresia = NEW.id_membresia;
    END IF;
    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

CREATE TRIGGER trg_expirar_membresia
AFTER INSERT ON pagos
FOR EACH ROW EXECUTE FUNCTION expirar_membresia();
