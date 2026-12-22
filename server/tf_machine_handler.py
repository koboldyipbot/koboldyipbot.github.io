#!/usr/bin/env python3

from http import HTTPStatus
from urllib.parse import urlparse
from pathlib import Path
import json
import os
import re

# Engine for storing user strings for custom TF Machine avatars

base_path = '/api/tf_machine'
expected_path = re.compile(f'^{base_path}(?:\\?.*|$)', re.IGNORECASE)


def matches_path(path):
    return bool(expected_path.match(path))


def get_username(request_handler):
    query = urlparse(request_handler.path).query
    if len(query) == 0:
        return None
    query_components = dict(qc.split("=") for qc in query.split("&"))
    return query_components.get('username', None)

def do_GET(request_handler):
    username = get_username(request_handler)
    if username is None:
        return request_handler.basic_response(
            HTTPStatus.BAD_REQUEST,
            content='No username provided.'
        )

    filename = f'{request_handler.directory}/managed/tf_machine/users/{username}'

    data = ''
    if os.path.exists(filename):
        with open(filename) as f:
            data = f.read()
    return request_handler.basic_response(
        HTTPStatus.OK,
        content_type='text/plain',
        content=data
    )


def do_POST(request_handler):
    username = get_username(request_handler)
    if username is None:
        return request_handler.basic_response(
            HTTPStatus.BAD_REQUEST,
            content='No username provided.'
        )

    filename = f'{request_handler.directory}/managed/tf_machine/users/{username}'

    # ensure directory exists
    Path(filename).parent.mkdir(parents=True, exist_ok=True)

    content_length = int(request_handler.headers['Content-Length'])
    post_data = request_handler.rfile.read(content_length).decode('utf-8')
    try:
        with open(filename, 'w') as f:
            f.write(post_data)
        return request_handler.basic_response(HTTPStatus.OK)
    except Exception as e:
        return request_handler.basic_response(HTTPStatus.BAD_REQUEST, content='Something went wrong.')
    return request_handler.basic_response(HTTPStatus.BAD_REQUEST, content='Something went wrong.')
