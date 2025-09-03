"""Shared pytest fixtures for testing the Spotify voice control application."""

import pytest
import tempfile
import os
import json
from unittest.mock import Mock, MagicMock
from pathlib import Path


@pytest.fixture
def temp_dir():
    """Create a temporary directory for test files."""
    with tempfile.TemporaryDirectory() as tmp_dir:
        yield Path(tmp_dir)


@pytest.fixture
def mock_settings():
    """Mock settings configuration for testing."""
    return {
        "presets": [
            {
                "preset": "rock",
                "type": "playlist",
                "name": "Rock Classics"
            },
            {
                "preset": "jazz",
                "type": "album",
                "name": "Kind of Blue"
            },
            {
                "preset": "beatles",
                "type": "artist",
                "name": "The Beatles"
            }
        ]
    }


@pytest.fixture
def mock_settings_file(temp_dir, mock_settings):
    """Create a temporary settings.json file for testing."""
    settings_file = temp_dir / "settings.json"
    with open(settings_file, "w") as f:
        json.dump(mock_settings, f)
    return settings_file


@pytest.fixture
def mock_spotify():
    """Mock Spotify client for testing."""
    mock_sp = Mock()
    
    # Mock common Spotify API responses
    mock_sp.search.return_value = {
        'tracks': {
            'items': [{
                'uri': 'spotify:track:123456',
                'name': 'Test Track',
                'artists': [{'name': 'Test Artist'}]
            }]
        },
        'albums': {
            'items': [{
                'uri': 'spotify:album:123456',
                'name': 'Test Album'
            }]
        },
        'artists': {
            'items': [{
                'uri': 'spotify:artist:123456',
                'name': 'Test Artist'
            }]
        }
    }
    
    mock_sp.current_user_playing_track.return_value = {
        'item': {
            'name': 'Current Song',
            'artists': [{'name': 'Current Artist'}]
        }
    }
    
    mock_sp.current_user_saved_tracks.return_value = {
        'items': [
            {'track': {'name': 'Saved Track 1', 'artists': [{'name': 'Artist 1'}]}},
            {'track': {'name': 'Saved Track 2', 'artists': [{'name': 'Artist 2'}]}}
        ]
    }
    
    mock_sp.current_user_playlists.return_value = {
        'items': [
            {'name': 'Playlist 1', 'id': 'playlist_id_1'},
            {'name': 'Playlist 2', 'id': 'playlist_id_2'}
        ]
    }
    
    return mock_sp


@pytest.fixture
def mock_speech_recognizer():
    """Mock speech recognizer for testing voice commands."""
    mock_recognizer = Mock()
    mock_recognizer.recognize_google.return_value = "play test song"
    return mock_recognizer


@pytest.fixture
def mock_audio_data():
    """Mock audio data for speech recognition testing."""
    return Mock()


@pytest.fixture
def mock_env_vars():
    """Mock environment variables for testing."""
    env_vars = {
        "SPOTIFY_CLIENT_ID": "test_client_id",
        "SPOTIFY_CLIENT_SECRET": "test_client_secret"
    }
    return env_vars


@pytest.fixture
def mock_dotenv_file(temp_dir, mock_env_vars):
    """Create a temporary .env file for testing."""
    env_file = temp_dir / ".env"
    with open(env_file, "w") as f:
        for key, value in mock_env_vars.items():
            f.write(f"{key}={value}\n")
    return env_file


@pytest.fixture
def sample_track_data():
    """Sample track data for testing."""
    return {
        "name": "Test Track",
        "uri": "spotify:track:123456",
        "artists": [{"name": "Test Artist"}]
    }


@pytest.fixture
def sample_album_data():
    """Sample album data for testing."""
    return {
        "name": "Test Album",
        "uri": "spotify:album:123456",
        "artists": [{"name": "Test Artist"}]
    }


@pytest.fixture
def sample_artist_data():
    """Sample artist data for testing."""
    return {
        "name": "Test Artist",
        "uri": "spotify:artist:123456"
    }


@pytest.fixture
def sample_playlist_data():
    """Sample playlist data for testing."""
    return {
        "name": "Test Playlist",
        "id": "playlist_id_123"
    }


@pytest.fixture
def mock_async_function():
    """Helper fixture to create mock async functions."""
    async def _mock_async_function(*args, **kwargs):
        return Mock()
    return _mock_async_function


@pytest.fixture(autouse=True)
def setup_test_environment(monkeypatch, mock_env_vars):
    """Automatically set up test environment for all tests."""
    # Set mock environment variables
    for key, value in mock_env_vars.items():
        monkeypatch.setenv(key, value)
    
    # Mock os.getenv to return our test values
    def mock_getenv(key, default=None):
        return mock_env_vars.get(key, default)
    
    monkeypatch.setattr(os, "getenv", mock_getenv)


@pytest.fixture
def capture_output():
    """Fixture to capture print output during tests."""
    from io import StringIO
    import sys
    
    captured_output = StringIO()
    sys.stdout = captured_output
    yield captured_output
    sys.stdout = sys.__stdout__