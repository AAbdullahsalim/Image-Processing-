# Image Processing Application

A simple yet powerful desktop application for basic image processing operations built with Python and Tkinter.

## Features

### 1. Color Channel Separation
- **Red Channel**: Displays only the red component of the image
- **Green Channel**: Displays only the green component of the image  
- **Blue Channel**: Displays only the blue component of the image

### 2. Spatial Reduction
- Resize images to custom dimensions
- Maintains aspect ratio considerations
- Displays both original and processed images side by side

## Screenshots

The application provides a clean, intuitive interface with:
- Left panel: Control buttons and input fields
- Right panel: Side-by-side display of original and processed images

## Requirements

- Python 3.6+
- Pillow (PIL) library
- Tkinter (usually comes with Python)

## Installation

1. Clone this repository:
```bash
git clone https://github.com/AAbdullahsalim/Image-Processing-.git
cd Image-Processing-
```

2. Install required dependencies:
```bash
pip install Pillow
```

## Usage

1. Run the application:
```bash
python ImageProcessorApp.py
```

2. **Load an Image**: Click "Load Image" to select an image file from your computer

3. **Color Channel Separation**: 
   - Click "Show Red Channel" to view only the red component
   - Click "Show Green Channel" to view only the green component
   - Click "Show Blue Channel" to view only the blue component

4. **Spatial Reduction**:
   - Enter desired width and height in the input fields
   - Click "Reduce Image" to resize the image
   - Note: New dimensions must be smaller than the original

## Supported Image Formats

The application supports all formats supported by PIL/Pillow, including:
- JPEG/JPG
- PNG
- BMP
- TIFF
- GIF
- And many more

## Technical Details

- **GUI Framework**: Tkinter
- **Image Processing**: PIL (Python Imaging Library)
- **Architecture**: Object-oriented design with a main `ImageProcessorApp` class
- **Image Display**: Images are automatically resized to fit the display area (400x400 max)

## Code Structure

- `ImageProcessorApp`: Main application class
  - `load_image()`: Handles image loading and display
  - `show_channel()`: Implements color channel separation
  - `reduce_image_on_canvas()`: Handles spatial reduction
  - `display_processed_image()`: Updates the processed image display

## Future Enhancements

- Additional image filters (blur, sharpen, edge detection)
- Batch processing capabilities
- Image format conversion
- Histogram display
- Undo/Redo functionality
- Save processed images

## Contributing

Feel free to submit issues, feature requests, or pull requests to improve this application.

## License

This project is open source and available under the MIT License.

## Author

[AAbdullahsalim](https://github.com/AAbdullahsalim)
