--CATUC SDG Club Database

PRAGMA foreign_keys = ON;


CREATE TABLE sdg_goals(
    goal_id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    description TEXT
);

CREATE TABLE projects(
    project_id INTEGER PRIMARY KEY,
    title TEXT NOT NULL,
    description TEXT,
    status TEXT DEFAULT 'proposed',
    start_date TEXT,
    end_date TEXT
);

CREATE TABLE project_goals(
project_id INTEGER,
goal_id INTEGER,
PRIMARY KEY(project_id, goal_id),
FOREIGN KEY(project_id) REFERENCES projects(project_id),
FOREIGN KEY(goal_id) REFERENCES sdg_goals(goal_id)
);

CREATE TABLE activities(
    activity_id INTEGER PRIMARY KEY,
    project_id INTEGER,
    title TEXT NOT NULL,
    description TEXT,
    activity_date TEXT,
    venue TEXT,
    status TEXT DEFAULT 'planned',
    FOREIGN KEY (project_id) REFERENCES projects(project_id)
);

CREATE TABLE membership_applications(
    application_id INTEGER PRIMARY KEY,
    full_name TEXT NOT NULL,
    email TEXT NOT NULL,
    interest TEXT,
    submitted_at TEXT DEFAULT CURRENT_TIMESTAMP,
    status TEXT DEFAULT 'pending'
);

CREATE TABLE members(
    member_id INTEGER PRIMARY KEY,
    application_id INTEGER UNIQUE,
    full_name TEXT NOT NULL,
    email TEXT NOT NULL UNIQUE,
    joined_on TEXT DEFAULT CURRENT_DATE,
    role TEXT DEFAULT 'member',
    FOREIGN KEY (application_id) REFERENCES membership_applications(application_id)
);

CREATE TABLE activity_participants(
    activity_id INTEGER,
    member_id INTEGER,
    PRIMARY KEY (activity_id, member_id),
    FOREIGN KEY (activity_id) REFERENCES activities(activity_id),
    FOREIGN KEY (member_id) REFERENCES members(member_id)
);
CREATE TABLE contact_messages(
    message_id INTEGER PRIMARY KEY,
    full_name TEXT NOT NULL,
    email TEXT NOT NULL,
    subject TEXT,
    message TEXT NOT NULL,
    submitted_at TEXT DEFAULT CURRENT_TIMESTAMP,
    status TEXT DEFAULT 'unread'
);


CREATE TABLE gallery_images(
    image_id INTEGER PRIMARY KEY,
    activity_id INTEGER,
    title TEXT NOT NULL,
    image_path TEXT NOT NULL,
    caption TEXT,
    uploaded_at TEXT DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (activity_id) REFERENCES activities(activity_id)
);
