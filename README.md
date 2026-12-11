# Smart Parking Space Detection System

A computer vision-based Smart Parking Space Detection System developed using Python and OpenCV. The system processes parking lot video footage and identifies vacant and occupied parking spaces using image processing techniques.

## Features

- Detects vacant and occupied parking spaces.
- Uses predefined parking space coordinates.
- Processes parking lot videos frame by frame.
- Applies image preprocessing and adaptive thresholding.
- Displays available parking spaces.
- Generates an output video with parking occupancy information.

## Technologies Used

- Python
- OpenCV
- NumPy
- Jupyter Notebook
- Google Colab

## How It Works

1. Load the parking lot video.
2. Load predefined parking space coordinates from `CarParkPos`.
3. Convert each video frame into grayscale.
4. Apply Gaussian blur to reduce noise.
5. Use adaptive thresholding to identify foreground regions.
6. Apply median blur and dilation.
7. Count non-zero pixels in each parking space.
8. Classify spaces as vacant or occupied using a threshold.
9. Draw green rectangles for vacant spaces and red rectangles for occupied spaces.
10. Generate the processed output video.

## Project Structure

```text
Smart-Parking-Space-Detection/
│
├── notebooks/
│   ├── Smart_Parking_Detection.ipynb
│   └── capture_parking_area.ipynb
│
├── src/
│   └── parking_detection.py
│
├── data/
│   └── CarParkPos
│
├── videos/
│   ├── input/
│   │   └── parking.mp4
│   └── output/
│       └── Smart_Parking_Output.mp4
│
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation

Clone the repository:

```bash
git clone https://github.com/Eswar984/Smart-Parking-Space-Detection.git
cd Smart-Parking-Space-Detection
```

Install the required libraries:

```bash
pip install -r requirements.txt
```

## Run the Project

Run the Python implementation from the project root:

```bash
python src/parking_detection.py
```

The processed video will be saved at:

```text
videos/output/Smart_Parking_Output.mp4
```

Alternatively, open the Jupyter notebooks in Google Colab or Jupyter Notebook to explore the implementation.

## Input Files

- `videos/input/parking.mp4` - Input parking lot video.
- `data/CarParkPos` - Predefined parking space coordinates.

The coordinate file is specific to the parking layout and video used in this project.

## Output

The system generates a processed video showing:

- Green rectangles: Vacant parking spaces.
- Red rectangles: Occupied parking spaces.
- Free parking count: Total available spaces.

## Future Improvements

- Real-time parking space detection.
- Automatic parking space identification.
- Web-based parking monitoring dashboard.
- Integration with a live CCTV camera.

## Author

Eswar Kakulapati

## License

This project is licensed under the MIT License.
