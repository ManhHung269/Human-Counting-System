# Human Counting System

Smart human counting system using YOLOv8 and OpenCV, running directly with computer camera.

## Key Features

### Smart Human Counting
- **AI Detection**: Uses YOLOv8 for high-accuracy person detection
- **Real-time Tracking**: Real-time person tracking with ByteTrack
- **Direction Detection**: Accurate in/out direction detection
- **Multi-line Support**: Support for multiple counting lines

### Data Management
- **JSON Export**: Export data to JSON format
- **Real-time Logging**: Live event logging
- **Screenshot Capture**: Save screenshots with timestamps
- **Data Cleanup**: Automatic data management

### Configuration & Control
- **Flexible Input**: Support for Webcam, Video file, RTSP stream
- **Customizable Settings**: Adjustable counting line, sensitivity
- **Model Selection**: Choose appropriate YOLO model
- **Real-time Control**: Direct control from interface

## Installation

### System Requirements
- Python 3.8+
- Webcam or camera
- RAM: Minimum 4GB (recommended 8GB+)
- GPU: Optional (for processing acceleration)

### Install Dependencies

```bash
# Clone repository
git clone <repository-url>
cd humancountingsystem

# Install dependencies
pip install -r requirements.txt

# YOLO model will be downloaded automatically on first run
```

### Directory Structure
```
humancountingsystem/
├── counter.py              # Main application
├── requirements.txt        # Dependencies
├── README.md              # Documentation
├── USER_GUIDE.md          # User guide
├── yolov8n.pt            # YOLO model
└── ShoppingMall.mp4      # Demo video
```

## Usage

### Run Main Application

```bash
python counter.py
```

## User Interface

### Main Application (counter.py)
- **Video Stream**: Display video with information overlay
- **Real-time Metrics**: Live statistics
- **Control Panel**: System controls
- **Configuration**: Parameter settings

## Configuration

### Video Source
- **Webcam**: `source = 0`
- **Video file**: `source = "path/to/video.mp4"`
- **RTSP stream**: `source = "rtsp://ip:port/stream"`

### Counting Line Settings
- **Position**: Adjust `line_position` (pixels)
- **Sensitivity**: Adjust `offset` (pixels)
- **Direction**: Automatic in/out detection

### YOLO Model
- **yolov8n.pt**: Fast, less accurate
- **yolov8s.pt**: Balanced
- **yolov8m.pt**: Accurate, slower

## Data and Reports

### Data Storage
- **JSON Files**: `human_count_data_YYYYMMDD_HHMMSS.json`
- **Event Logging**: Detailed event tracking
- **Auto-cleanup**: Automatic data management

### Data Export
- **JSON**: For API integration
- **Screenshots**: Visual records
- **Logs**: Detailed event logs

## Advanced Customization

### Add New Counting Line
```python
# In counter.py
def add_counting_line(self, y_position, direction="bidirectional"):
    self.counting_lines.append({
        'y': y_position,
        'direction': direction,
        'counter_in': 0,
        'counter_out': 0
    })
```

### Customize Model
```python
# Use custom model
model = YOLO("path/to/custom_model.pt")

# Fine-tuning parameters
results = model.track(
    frame,
    conf=0.6,      # Confidence threshold
    iou=0.5,       # IoU threshold
    classes=[0],    # Only detect person
    tracker="bytetrack.yaml"
)
```

## Production Deployment

### Docker Deployment
```dockerfile
FROM python:3.9-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .
EXPOSE 8501

CMD ["python", "counter.py"]
```

### Cloud Deployment
- **AWS EC2**: Scalable deployment
- **Google Cloud**: GPU support
- **Azure**: Enterprise integration

### Performance Optimization
- **GPU Acceleration**: Use CUDA
- **Model Optimization**: Quantization
- **Caching**: Redis/Memcached
- **Load Balancing**: Multiple instances

## Troubleshooting

### Common Issues

#### 1. Camera not working
```bash
# Check camera
ls /dev/video*

# Test camera
python -c "import cv2; cap = cv2.VideoCapture(0); print(cap.isOpened())"
```

#### 2. Model not loading
```bash
# Download model manually
wget https://github.com/ultralytics/assets/releases/download/v0.0.0/yolov8n.pt
```

#### 3. Memory issues
```python
# Reduce batch size
model.track(frame, batch=1)

# Reduce resolution
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
```

## Roadmap

### Version 2.0
- [ ] Multi-camera support
- [ ] Face recognition integration
- [ ] Mobile app companion
- [ ] Cloud synchronization

### Version 3.0
- [ ] AI-powered analytics
- [ ] Predictive modeling
- [ ] Integration APIs
- [ ] Enterprise features

## Contributing

1. Fork repository
2. Create feature branch
3. Commit changes
4. Push to branch
5. Create Pull Request

## License

MIT License - See LICENSE file for details.

## Support

- **Email**: support@humancountingsystem.com
- **Documentation**: [Wiki](link-to-wiki)
- **Issues**: [GitHub Issues](link-to-issues)
- **Community**: [Discord](link-to-discord)

---

**Developed by AI Assistant**

*Smart human counting system for the future*