# PDF to MP4 Converter

Simple GUI tool to convert a multi-page PDF into an MP4 video where each page is shown for a configurable duration.

## Features

- Tkinter GUI for selecting PDF and output file
- Uses `pdf2image` (requires Poppler) to render PDF pages to images
- Uses `opencv-python` and `numpy` to create an MP4 video

## Requirements

- Python 3.10+ (tested with 3.12)
- Poppler for Windows (or `poppler` on macOS/Linux)

Install Python dependencies:

```bash
python -m pip install -r requirements.txt
```

### Install Poppler (Windows)

1. Download the Windows binary ZIP from: https://github.com/oschwartz10612/poppler-windows/releases
2. Extract the ZIP and locate the `Library\bin` folder (it contains `pdfinfo.exe` and `pdftoppm.exe`).
3. Add the `Library\bin` folder to your Windows `PATH` environment variable.
4. Restart your terminal/VS Code so the `PATH` change is picked up.

### Quick usage

```bash
python pdftomp4.py
```

- Choose the PDF file, choose the output MP4 filename, then click `Convert to MP4`.

## Troubleshooting

- If you see "Unable to get page count" or Poppler-related errors, verify `pdfinfo.exe` is available on `PATH`.

## License

MIT
