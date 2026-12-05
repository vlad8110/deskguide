"""Run retention jobs in the worker that can access the persistent database."""

import sqlite3


def run_daily_cleanup(app, stop, logger, label, purge):
    """Run on startup, then daily, with an earlier retry for storage errors."""
    while not stop.is_set():
        try:
            with app.app_context():
                summary = purge()
        except sqlite3.Error:
            logger.exception("%s failed. Retrying in five minutes.", label)
            delay = 5 * 60
        else:
            logger.info("%s removed %s.", label, summary)
            delay = 24 * 60 * 60
        stop.wait(delay)
