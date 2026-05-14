import os
import time
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

class Watcher:
    def __init__(self, directory):
        self.observer = Observer()
        self.directory = directory

    def run(self):
        event_handler = Handler()
        self.observer.schedule(event_handler, self.directory, recursive=True)
        self.observer.start()
        try:
            while True:
                time.sleep(5)
        except:
            self.observer.stop()
            print("Error")
        self.observer.join()

class Handler(FileSystemEventHandler):
    @staticmethod
    def on_any_event(event):
        print(f"Event occurred: {event.event_type} {event.src_path}")

    @staticmethod
    def on_created(event):
        print(f"File created: {event.src_path}")

    @static
    def on_deleted(event):
        print(f"File deleted: {event.src_path}")

    @staticmethod
    def on_modified(event):
        print(f"File modified: {event.src_path}")

    @staticmethod
    def on_moved(event):
        print(f"File moved: {event.src_path} to {event.dest_path}")

if __name__ == '__main__':
    w = Watcher(".")
    w.run() 


import threading

class WatcherThread(threading.Thread):
    def __init__(self, directory):
        threading.Thread.__init__(self)
        self.directory = directory
        self.observer = Observer()

    def run(self):
        event_handler = Handler()
        self.observer.schedule(event_handler, self.directory, recursive=True)
        self.observer.start()
        try:
            while True:
                time.sleep(5)
        except:
            self.observer.stop()
            print("Error")
        self.observer.join()


if __name__ == '__main__':
    t = WatcherThread(".")
    t.start()


import logging

logging.basicConfig(level=logging.INFO,
                    format='%(asctime)s - %(message)s',
                    datefmt='%Y-%m-%d %H:%M:%S')


class Watcher:
    def __init__(self, directory):
        self.observer = Observer()
        self.directory = directory

    def run(self):
        event_handler = Handler()
        self.observer.schedule(event_handler, self.directory, recursive=True)
        self.observer.start()
        try:
            while True:
                time.sleep(5)
        except:
            self.observer.stop()
            print("Error")
        self.observer.join()


class Handler(FileSystemEventHandler):
    @staticmethod
    def on_any_event(event):
        logging.info(f"Event occurred: {event.event_type} {event.src_path}")

    @staticmethod
    def on_created(event):
        logging.info(f"File created: {event.src_path}")

    @staticmethod
    def on_deleted(event):
        logging.info(f"File deleted: {event.src_path}")

    @staticmethod
    def on_modified(event):
        logging.info(f"File modified: {event.src_path}")

    @staticmethod
    def on_moved(event):
        logging.info(f"File moved: {event.src_path} to {event.dest_path}")


if __name__ == '__main__':
    w = Watcher(".")
    w.run()