"""Run retention maintenance in the worker that mounts DeskGuide's SQLite disk."""

from threading import Event, Thread

from app.feedback import run_inquiry_cleanup
from app.support import run_support_cleanup


def post_worker_init(worker):
    # Render uses one Gunicorn worker with several request threads.
    worker.retention_cleanup_stop = Event()
    for cleanup in (run_inquiry_cleanup, run_support_cleanup):
        Thread(
            target=cleanup,
            args=(worker.wsgi, worker.retention_cleanup_stop, worker.log),
            name=cleanup.__name__,
            daemon=True,
        ).start()


def worker_exit(server, worker):
    stop = getattr(worker, "retention_cleanup_stop", None)
    if stop is not None:
        stop.set()
