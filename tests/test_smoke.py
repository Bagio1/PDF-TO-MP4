import os
import pytest

from pdftomp4 import pdf_to_mp4


def test_module_imports():
    # module import should succeed and function should be callable
    assert callable(pdf_to_mp4)


def test_missing_pdf_raises():
    # calling with a non-existent path should raise FileNotFoundError
    fake_path = 'non_existent_file_123456.pdf'
    with pytest.raises(FileNotFoundError):
        pdf_to_mp4(fake_path, output_path='out.mp4')
