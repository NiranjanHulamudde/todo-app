CREATE TABLE IF NOT EXISTS todos (
	id SERIAL PRIMARY KEY,
	title VARCHAR(255) NOT NULL,
	completed BOOLEAN DEFAULT FALSE,
	created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
	);

INSERT INTO todos (title, completed) VALUES ('Learn Docker', false);
INSERT INTO todos (title, completed) VALUES ('Master Devops',false);
INSERT INTO todos (title, completed) VALUES ('Set up iptables', false);

