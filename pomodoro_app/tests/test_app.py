import pytest
from flask import Flask
from pomodoro_app.app import app as flask_app

def test_index_route():
    client = flask_app.test_client()
    response = client.get('/')
    assert response.status_code == 200
    assert b'ポモドーロタイマー' in response.data
