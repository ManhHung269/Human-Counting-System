# HUMAN COUNTING SYSTEM USER GUIDE

## Quick Start

### 1. Installation
```bash
pip install opencv-python ultralytics numpy
```

### 2. Run Program
```bash
python counter.py
```

## Controls

### Keyboard Shortcuts:
- **q**: Quit program
- **r**: Reset counter
- **s**: Save data to JSON
- **p**: Pause/resume
- **+**: Increase line position
- **-**: Decrease line position
- **c**: Capture screenshot

## Display Information

- **IN**: People entering
- **OUT**: People exiting  
- **NET**: Current people count (IN - OUT)
- **FPS**: Processing speed
- **Time**: Current time

## Configuration

### Adjust counting line:
- Default: 300 pixels from top
- Can be adjusted with +/- keys

### Adjust sensitivity:
- Default: 15 pixels
- Can be changed in code

## Important Files

- `counter.py`: Main file to run
- `yolov8n.pt`: AI model (auto-download)
- `requirements.txt`: Dependencies

## Practical Usage

### 1. Camera Setup:
- Point camera at counting area
- Ensure adequate lighting
- Avoid extreme angles

### 2. Line Adjustment:
- Blue line is counting position
- Adjust so people cross the line
- Test with a few people before real use

### 3. Monitor Results:
- Real-time data display
- Can capture screenshots
- Reset when needed

## Important Notes

1. **Camera**: Need working camera
2. **Lighting**: Ensure adequate lighting
3. **Angle**: Avoid extreme angles
4. **Distance**: Not too far or too close
5. **Noise**: Avoid background noise

## Troubleshooting

### Camera not working:
- Check if camera is being used by another app
- Try different camera (change 0 to 1, 2...)
- Restart program

### Model not loading:
- Check internet connection
- Run program again
- Model will auto-download on first run

### Inaccurate counting:
- Adjust line position
- Check lighting
- Adjust sensitivity

## Support

If you encounter issues:
1. Check camera is working
2. Check lighting
3. Try adjusting line position
4. Restart program

---
**Good luck with your human counting system!**
