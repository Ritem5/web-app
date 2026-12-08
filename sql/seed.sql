SET NAMES utf8mb4;

INSERT IGNORE INTO games (id, name, team_size_min, team_size_max, format) VALUES
(1, 'Dota 2', 5, 5, 'team'),
(2, 'Counter-Strike 2', 5, 5, 'team'),
(3, 'Valorant', 5, 5, 'team'),
(4, 'League of Legends', 5, 5, 'team'),
(5, 'EA Sports FC (FIFA)', 1, 1, 'solo'),
(6, 'Standoff 2', 5, 5, 'team');

INSERT IGNORE INTO users (id, nickname, email, password_hash, role) VALUES
(1, 'admin', 'admin@example.com', '', 'admin'),
(2, 'org_alex', 'organizer@example.com', '', 'organizer'),
(3, 'player_max', 'player@example.com', '', 'player');

INSERT IGNORE INTO teams (id, name, captain_id, game_id) VALUES
(1, 'Cyber Wolves', 3, 2);

INSERT IGNORE INTO team_members (id, team_id, user_id, role) VALUES
(1, 1, 3, 'captain');

INSERT IGNORE INTO tournaments (id, title, description, game_id, organizer_id, format, registration_type, status, max_participants, start_date, end_date) VALUES
(1, 'Kostroma Open Cup CS2', 'Открытый командный турнир по Counter-Strike 2 для студенческих составов. Формат Single Elimination, честная игра и трансляция финала.', 2, 2, 'single_elimination', 'team', 'published', 8, DATE_ADD(NOW(), INTERVAL 3 DAY), DATE_ADD(NOW(), INTERVAL 5 DAY)),
(2, 'Weekend FIFA 1v1 Challenge', 'Быстрый одиночный турнир выходного дня по круговой системе. Регистрация открыта для всех желающих игроков.', 5, 2, 'round_robin', 'solo', 'published', 8, DATE_ADD(NOW(), INTERVAL 2 DAY), DATE_ADD(NOW(), INTERVAL 3 DAY));
