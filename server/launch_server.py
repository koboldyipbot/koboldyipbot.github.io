#!/usr/bin/env python3

from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler, test
from http import HTTPStatus
import sys
import logging
import json
import pathlib

import channel_points_handler
import tf_machine_handler

# TODO: break apart handlers into a more efficient path router

class CORSRequestHandler (SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        parent_dir = pathlib.Path(__file__).resolve().parent.parent
        print(parent_dir)
        super().__init__(*args, directory=parent_dir, **kwargs)
        self.extensions_map['.json'] = 'application/json'

    def end_headers (self):
        # self.send_header('Access-Control-Allow-Origin', 'localhost')
        self.send_header('Connection', 'Keep-Alive')
        SimpleHTTPRequestHandler.end_headers(self)

    # def send_head(self):
    #     super().send_head()

    def basic_response(self, status_code, content_type='text/plain', content=''):
        self.send_response(status_code)
        self.send_header('Content-type', content_type)
        self.send_header('Content-length', len(content))
        self.end_headers()
        if len(content) > 0:
            self.wfile.write(content.encode('utf-8'))

    def handle_ping(self):
        return self.basic_response(
            HTTPStatus.OK
        )

    def do_GET(self):
        if channel_points_handler.matches_path(self.path):
            return channel_points_handler.do_GET(self)
        elif tf_machine_handler.matches_path(self.path):
            return tf_machine_handler.do_GET(self)
        elif self.path == '/ping':
            return self.handle_ping()
        super().do_GET()

    def do_POST(self):
        print(self.path)
        if channel_points_handler.matches_path(self.path):
            return channel_points_handler.do_POST(self)
        elif tf_machine_handler.matches_path(self.path):
            return tf_machine_handler.do_POST(self)
        return self.basic_response(HTTPStatus.NOT_FOUND)

    def do_DELETE(self):
        if channel_points_handler.matches_path(self.path):
            return channel_points_handler.do_DELETE(self)
        return self.basic_response(HTTPStatus.NOT_FOUND)

if __name__ == '__main__':
    test(CORSRequestHandler, ThreadingHTTPServer, port=int(sys.argv[1]) if len(sys.argv) > 1 else 8000)