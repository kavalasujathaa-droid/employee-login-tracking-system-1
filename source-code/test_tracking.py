import unittest
import sqlite3
from pathlib import Path
from datetime import datetime, timedelta, time, timezone
from tracking import (hash_password, verify_password, failed_login, is_late,
                      session_seconds, idle_timeout, can_view_report)

class TrackingTests(unittest.TestCase):
    def setUp(self):
        self.now = datetime(2026, 1, 1, 9, tzinfo=timezone.utc)
    def test_hash(self):
        h = hash_password('example-password')
        self.assertTrue(verify_password(h, 'example-password'))
        self.assertFalse(verify_password(h, 'wrong'))
    def test_lockout(self):
        self.assertEqual(failed_login(3, self.now), (4, None))
        self.assertEqual(failed_login(4, self.now), (5, self.now + timedelta(hours=1)))
    def test_punctuality(self):
        self.assertFalse(is_late(time(9), time(9)))
        self.assertTrue(is_late(time(9, 1), time(9)))
    def test_duration(self):
        self.assertEqual(session_seconds(self.now, self.now + timedelta(minutes=3)), 180)
    def test_timeout(self):
        self.assertFalse(idle_timeout(self.now, self.now + timedelta(minutes=29)))
        self.assertTrue(idle_timeout(self.now, self.now + timedelta(minutes=30)))
    def test_roles(self):
        self.assertTrue(can_view_report('manager', 1, 1))
        self.assertFalse(can_view_report('manager', 1, 2))
        self.assertFalse(can_view_report('employee', 1, 1))
        self.assertTrue(can_view_report('admin', 1, 2))
    def test_schema(self):
        with sqlite3.connect(':memory:') as db:
            db.executescript(Path(__file__).with_name('schema.sql').read_text())
            self.assertEqual(db.execute("SELECT count(*) FROM sqlite_master WHERE type='table'").fetchone()[0], 3)

if __name__ == '__main__':
    unittest.main()
