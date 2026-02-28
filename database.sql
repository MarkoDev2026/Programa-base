-- Creación de tabla para PostgreSQL
CREATE TABLE Registro_Diario (
    id_registro SERIAL PRIMARY KEY,
    fecha DATE NOT NULL,
    horas_sueno NUMERIC NOT NULL,
    nivel_estres INTEGER NOT NULL
);