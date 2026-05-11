import pytest
import re
import subprocess
from app.converter.mp3_wav import MP3ToWavConverter

@pytest.mark.parametrize("file_path, expected_output", [
    ("path/to/file.mp3", "file.wav"),
    ("another/path/example_song.mp3", "example_song.wav"),
    ("music/audio.track.mp3", "audio.track.wav"),
])
def test_convert_calls_ffmpeg(mocker, file_path, expected_output):
    mock_subprocess = mocker.patch("subprocess.call")
    output_path = MP3ToWavConverter.convert(file_path)

    expected_output_name = re.sub(r'\..*', '.wav', file_path.split('/')[-1])
    assert output_path == expected_output_name
    mock_subprocess.assert_called_once_with(['ffmpeg', '-i', file_path, expected_output_name])

def test_convert_with_unusual_filename(mocker):
    mock_subprocess = mocker.patch("subprocess.call")
    file_path = "path/to/filename"
    expected_output = "filename"
    output_path = MP3ToWavConverter.convert(file_path)
    assert output_path == expected_output
    mock_subprocess.assert_called_once_with(['ffmpeg', '-i', file_path, expected_output])

@pytest.mark.parametrize("file_path, expected_output", [
    ("path/to/file_with_no_extension", "file_with_no_extension"),
    ("path/to/.hiddenfile.mp3", ".hiddenfile.wav"),
    ("path/to/nasty.name.with.dots.mp3", "nasty.name.with.dots.wav"),
])
def test_convert_various_filenames(mocker, file_path, expected_output):
    mock_subprocess = mocker.patch("subprocess.call")
    output_path = MP3ToWavConverter.convert(file_path)

    expected_output_name = re.sub(r'\..*', '.wav', file_path.split('/')[-1])
    assert output_path == expected_output_name
    mock_subprocess.assert_called_once_with(['ffmpeg', '-i', file_path, expected_output_name])

def test_convert_relative_path(mocker):
    mock_subprocess = mocker.patch("subprocess.call")
    relative_path = "relative/path/song.mp3"
    output_path = MP3ToWavConverter.convert(relative_path)

    expected_output_name = re.sub(r'\..*', '.wav', relative_path.split('/')[-1])
    assert output_path == expected_output_name
    mock_subprocess.assert_called_once_with(['ffmpeg', '-i', relative_path, expected_output_name])

@pytest.mark.parametrize("file_path", [
    "path/to/longer_filename_with_special_chars!@#$%^&*().mp3",
    "another_path/файл_на_русском.mp3",
])
def test_convert_special_characters(mocker, file_path):
    mock_subprocess = mocker.patch("subprocess.call")
    output_path = MP3ToWavConverter.convert(file_path)
    expected_output_name = re.sub(r'\..*', '.wav', file_path.split('/')[-1])
    assert output_path == expected_output_name
    mock_subprocess.assert_called_once_with(['ffmpeg', '-i', file_path, expected_output_name])

def test_convert_ffmpeg_error(mocker):
    mock_subprocess = mocker.patch("subprocess.call")
    mock_subprocess.side_effect = subprocess.CalledProcessError(1, ['ffmpeg'])
    
    with pytest.raises(subprocess.CalledProcessError):
        MP3ToWavConverter.convert("path/to/file.mp3")