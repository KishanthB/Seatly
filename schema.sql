DROP TABLE IF EXISTS registrations;
DROP TABLE IF EXISTS events;
DROP TABLE IF EXISTS users;


CREATE TABLE users (
    user_id INT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    user_name TEXT NOT NULL,

    user_gender TEXT
        CHECK (user_gender IN ('male', 'female')),

    mail_id TEXT UNIQUE NOT NULL,
    password_hash TEXT NOT NULL,
    dept TEXT NOT NULL
);

CREATE TABLE events (
    event_id INT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    event_name TEXT NOT NULL,
    organizer_id INT NOT NULL REFERENCES users (user_id),

    max_allowed INT NOT NULL
        CHECK (max_allowed > 0),

    allowed_gender TEXT NOT NULL DEFAULT 'any'
        CONSTRAINT is_valid_gender CHECK (allowed_gender IN ('male', 'female', 'any')),

    registration_starts TIMESTAMPTZ NOT NULL,
    registration_closes TIMESTAMPTZ NOT NULL,

    event_starts TIMESTAMPTZ,
    event_closes TIMESTAMPTZ,

    CONSTRAINT reg_window_valid 
        CHECK (registration_starts < registration_closes),

    CONSTRAINT event_window_valid 
        CHECK (event_starts < event_closes)
);

CREATE TABLE registrations (
    user_id INT REFERENCES users (user_id),
    event_id INT REFERENCES events (event_id),
    registration_date TIMESTAMPTZ NOT NULL DEFAULT now(),

    PRIMARY KEY (user_id, event_id)
);