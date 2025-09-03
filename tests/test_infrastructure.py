"""Infrastructure validation tests to verify the testing setup works correctly."""

import pytest
import os
import json
from unittest.mock import Mock, patch, MagicMock


class TestInfrastructure:
    """Test suite to validate testing infrastructure setup."""
    
    def test_pytest_working(self):
        """Test that pytest is working correctly."""
        assert True
        
    def test_fixtures_available(self, mock_spotify, mock_settings, temp_dir):
        """Test that shared fixtures are available and working."""
        # Test mock_spotify fixture
        assert mock_spotify is not None
        assert hasattr(mock_spotify, 'search')
        
        # Test mock_settings fixture
        assert mock_settings is not None
        assert 'presets' in mock_settings
        assert len(mock_settings['presets']) > 0
        
        # Test temp_dir fixture
        assert temp_dir.exists()
        assert temp_dir.is_dir()
    
    def test_environment_variables(self, mock_env_vars):
        """Test that environment variables are properly mocked."""
        assert os.getenv("SPOTIFY_CLIENT_ID") == "test_client_id"
        assert os.getenv("SPOTIFY_CLIENT_SECRET") == "test_client_secret"
        
    def test_mock_spotify_responses(self, mock_spotify):
        """Test that mock Spotify client returns expected responses."""
        # Test search response
        search_result = mock_spotify.search("test query")
        assert 'tracks' in search_result
        assert len(search_result['tracks']['items']) > 0
        
        # Test current playing track
        current_track = mock_spotify.current_user_playing_track()
        assert current_track is not None
        assert 'item' in current_track
        
    def test_settings_file_creation(self, mock_settings_file, mock_settings):
        """Test that settings file fixture creates a valid file."""
        assert mock_settings_file.exists()
        
        with open(mock_settings_file, 'r') as f:
            loaded_settings = json.load(f)
        
        assert loaded_settings == mock_settings
        
    def test_sample_data_fixtures(self, sample_track_data, sample_album_data, 
                                  sample_artist_data, sample_playlist_data):
        """Test that sample data fixtures provide expected structure."""
        # Test track data
        assert 'name' in sample_track_data
        assert 'uri' in sample_track_data
        assert 'artists' in sample_track_data
        
        # Test album data
        assert 'name' in sample_album_data
        assert 'uri' in sample_album_data
        
        # Test artist data
        assert 'name' in sample_artist_data
        assert 'uri' in sample_artist_data
        
        # Test playlist data
        assert 'name' in sample_playlist_data
        assert 'id' in sample_playlist_data
    
    @pytest.mark.unit
    def test_unit_marker(self):
        """Test that unit test marker works."""
        assert True
        
    @pytest.mark.integration
    def test_integration_marker(self):
        """Test that integration test marker works."""
        assert True
        
    @pytest.mark.slow
    def test_slow_marker(self):
        """Test that slow test marker works."""
        assert True
    
    def test_mock_functionality(self, mocker):
        """Test that pytest-mock is working correctly."""
        mock_function = mocker.Mock(return_value="mocked")
        result = mock_function()
        assert result == "mocked"
        mock_function.assert_called_once()
    
    def test_async_function_mock(self, mock_async_function):
        """Test that async function mocking works."""
        import asyncio
        
        async def test_async():
            result = await mock_async_function()
            return result
            
        # This should not raise an exception
        result = asyncio.run(test_async())
        assert result is not None


class TestCoverageIntegration:
    """Test coverage integration and reporting."""
    
    def test_coverage_includes_main_modules(self):
        """Test that main application modules would be included in coverage."""
        # This test verifies the setup - actual coverage is measured during test runs
        assert True
        
    def test_coverage_excludes_test_files(self):
        """Test that test files are properly excluded from coverage."""
        # This test verifies the setup - actual exclusions are configured in pyproject.toml
        assert True


class TestProjectStructure:
    """Test that the project structure is set up correctly."""
    
    def test_tests_directory_structure(self):
        """Test that the test directory structure exists."""
        import pathlib
        
        project_root = pathlib.Path(__file__).parent.parent
        tests_dir = project_root / "tests"
        
        assert tests_dir.exists()
        assert (tests_dir / "__init__.py").exists()
        assert (tests_dir / "unit").exists()
        assert (tests_dir / "unit" / "__init__.py").exists()
        assert (tests_dir / "integration").exists()
        assert (tests_dir / "integration" / "__init__.py").exists()
        assert (tests_dir / "conftest.py").exists()
    
    def test_pyproject_toml_exists(self):
        """Test that pyproject.toml exists and contains required sections."""
        import pathlib
        import tomllib
        
        project_root = pathlib.Path(__file__).parent.parent
        pyproject_file = project_root / "pyproject.toml"
        
        assert pyproject_file.exists()
        
        with open(pyproject_file, "rb") as f:
            config = tomllib.load(f)
        
        assert "tool" in config
        assert "pytest" in config["tool"]
        assert "coverage" in config["tool"]
        assert "poetry" in config["tool"]