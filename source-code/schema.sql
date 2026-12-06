-- Illustrative SQLite schema; no actual employee data.
PRAGMA foreign_keys = ON;
CREATE TABLE departments (
  dept_id INTEGER PRIMARY KEY,
  name TEXT NOT NULL UNIQUE,
  created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);
CREATE TABLE users (
  user_id INTEGER PRIMARY KEY,
  username TEXT NOT NULL UNIQUE,
  email TEXT NOT NULL UNIQUE,
  password_hash TEXT NOT NULL,
  full_name TEXT NOT NULL,
  role TEXT NOT NULL CHECK(role IN ('admin','manager','employee')),
  dept_id INTEGER REFERENCES departments(dept_id) ON DELETE SET NULL,
  shift_start TEXT NOT NULL DEFAULT '09:00',
  is_active INTEGER NOT NULL DEFAULT 1 CHECK(is_active IN (0,1)),
  failed_attempts INTEGER NOT NULL DEFAULT 0 CHECK(failed_attempts >= 0),
  locked_until TEXT
);
CREATE TABLE login_logs (
  log_id INTEGER PRIMARY KEY,
  user_id INTEGER REFERENCES users(user_id) ON DELETE CASCADE,
  login_time TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
  logout_time TEXT,
  ip_address TEXT,
  user_agent TEXT,
  browser TEXT,
  device TEXT,
  status TEXT NOT NULL CHECK(status IN ('success','failed','timed_out')),
  session_duration INTEGER CHECK(session_duration >= 0),
  is_late INTEGER NOT NULL DEFAULT 0 CHECK(is_late IN (0,1))
);
CREATE INDEX idx_user_time ON login_logs(user_id, login_time);
CREATE INDEX idx_status_time ON login_logs(status, login_time);
CREATE INDEX idx_ip_time ON login_logs(ip_address, login_time);
