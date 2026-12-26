CREATE TABLE IF NOT EXISTS announcements (
    id BIGSERIAL PRIMARY KEY,
    title VARCHAR(120) NOT NULL,
    body TEXT NOT NULL,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

INSERT INTO announcements (title, body)
VALUES
    ('Лабораторна №3', 'Розгортаємо вебзастосунок у Docker Compose.'),
    ('Підключення до PostgreSQL', 'Застосунок отримує дані через service db.');
