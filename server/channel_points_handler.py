#!/usr/bin/env python3

from http import HTTPStatus
import json
import os
import re

# Engine for storing channel points mapping between the reward and the remote Twitch ID

channel_points_file = 'managed/channelPoints.json'

base_path = '/api/channel_points'
expected_path = re.compile(f'^{base_path}(?:\\?.*|$)', re.IGNORECASE)


def matches_path(path):
    return bool(expected_path.match(path))


def do_DELETE(request_handler):
    filename = f'{request_handler.directory}{channel_points_file}'
    with open(filename, 'w') as f:
        f.write('{}')
    return request_handler.basic_response(HTTPStatus.OK)


def do_GET(request_handler):
    filename = f'{request_handler.directory}{channel_points_file}'
    try:
        if not os.path.exists(filename):
            return request_handler.basic_response(
                HTTPStatus.OK,
                content_type='application/json',
                content='{}'
            )

        with open(filename) as f:
            raw_data = f.read()
            data = json.loads(raw_data)
            return request_handler.basic_response(
                HTTPStatus.OK,
                content_type='application/json',
                content=json.dumps(data)
            )
    except Exception as e:
        return request_handler.basic_response(
            HTTPStatus.BAD_REQUEST,
            content='\n\n'.join([
                f'Saved data invalid.  Error:', 
                str(e),
                f'Data saved in {filename}:',
                raw_data
            ])
        )


def do_POST(request_handler):
    filename = f'{request_handler.directory}{channel_points_file}'
    content_length = int(request_handler.headers['Content-Length'])
    post_data = request_handler.rfile.read(content_length).decode('utf-8')
    try:
        processed = json.loads(post_data)
        pretty_data = json.dumps(processed, indent=4)
        with open(filename, 'w') as f:
            f.write(pretty_data)
        return request_handler.basic_response(HTTPStatus.OK)
    except Exception as e:
        return request_handler.basic_response(HTTPStatus.BAD_REQUEST, content='Invalid JSON provided!')
    return request_handler.basic_response(HTTPStatus.BAD_REQUEST, content='Something went wrong.')
