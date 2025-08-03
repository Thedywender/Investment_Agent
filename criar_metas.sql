CREATE TABLE IF NOT EXISTS metas (
    categoria TEXT PRIMARY KEY,
    valor REAL
);

INSERT
    OR
REPLACE INTO
    metas (categoria, valor)
VALUES ('Reserva Emergência', 600),
    ('Renda Fixa IPCA+', 600),
    ('Fundos Imobiliarios', 400),
    ('ETF Renda Variável', 200),
    ('Cripto (opcional)', 100),
    ('Oportunidades', 100);