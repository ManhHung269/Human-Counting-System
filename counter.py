#!/usr/bin/env python3
"""
Human Counter
Human counting application with camera
"""

import cv2
import numpy as np
from ultralytics import YOLO
from datetime import datetime
import json
import os

class HumanCounter:
    def __init__(self, model_path="yolov8n.pt"):
        """Initialize human counting system"""
        print("Loading YOLO model...")
        self.model = YOLO(model_path)
        print("Model loaded successfully!")
        
        # Counting configuration
        self.counter_in = 0
        self.counter_out = 0
        self.line_position = 300
        self.offset = 15
        
        # Tracking
        self.track_history = {}
        self.entered_ids = set()
        self.exited_ids = set()
        
        # Statistics
        self.fps_counter = 0
        self.fps_start_time = None
        self.current_fps = 0
        
        # Data storage
        self.data_log = []
        
    def start_camera(self, camera_id=0):
        """Start camera"""
        print(f"Starting camera {camera_id}...")
        self.cap = cv2.VideoCapture(camera_id)
        
        if not self.cap.isOpened():
            print("Cannot open camera!")
            return False
        
        # Camera configuration
        self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
        self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)
        self.cap.set(cv2.CAP_PROP_FPS, 30)
        
        print("Camera ready!")
        return True
    
    def calculate_fps(self):
        """Calculate FPS"""
        if self.fps_start_time is None:
            self.fps_start_time = datetime.now()
            return
        
        self.fps_counter += 1
        elapsed = (datetime.now() - self.fps_start_time).total_seconds()
        
        if elapsed >= 1.0:
            self.current_fps = self.fps_counter / elapsed
            self.fps_counter = 0
            self.fps_start_time = datetime.now()
    
    def process_frame(self, frame):
        """Process frame and count people"""
        # Calculate FPS
        self.calculate_fps()
        
        # Detect people
        results = self.model.track(frame, persist=True, classes=[0], conf=0.5)
        
        current_in = 0
        current_out = 0
        
        if results[0].boxes.id is not None:
            ids = results[0].boxes.id.cpu().numpy()
            boxes = results[0].boxes.xyxy.cpu().numpy()
            confidences = results[0].boxes.conf.cpu().numpy()
            
            for id, box, conf in zip(ids, boxes, confidences):
                x1, y1, x2, y2 = box
                cx, cy = int((x1 + x2) / 2), int((y1 + y2) / 2)
                
                # Save previous position
                previous_y = self.track_history.get(id, [cy])[-1] if id in self.track_history else cy
                
                # Update track history
                if id not in self.track_history:
                    self.track_history[id] = []
                self.track_history[id].append(cy)
                
                # Keep maximum 10 positions
                if len(self.track_history[id]) > 10:
                    self.track_history[id].pop(0)
                
                # Check line crossing
                if len(self.track_history[id]) >= 2:
                    # Moving from top to bottom (entering)
                    if (previous_y < self.line_position <= cy and 
                        abs(cy - self.line_position) <= self.offset and
                        id not in self.entered_ids):
                        self.counter_in += 1
                        current_in += 1
                        self.entered_ids.add(id)
                        print(f"Person entered! ID: {int(id)}, Total: {self.counter_in}")
                    
                    # Moving from bottom to top (exiting)
                    elif (previous_y > self.line_position >= cy and 
                          abs(cy - self.line_position) <= self.offset and
                          id not in self.exited_ids):
                        self.counter_out += 1
                        current_out += 1
                        self.exited_ids.add(id)
                        print(f"Person exited! ID: {int(id)}, Total: {self.counter_out}")
                
                # Draw bounding box
                color = (0, 255, 0) if conf > 0.7 else (0, 255, 255)
                thickness = 3 if conf > 0.7 else 2
                
                cv2.rectangle(frame, (int(x1), int(y1)), (int(x2), int(y2)), color, thickness)
                
                # Draw ID and confidence
                label = f"ID:{int(id)} ({conf:.2f})"
                cv2.putText(frame, label, (int(x1), int(y1)-10), 
                           cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
                
                # Draw centroid
                cv2.circle(frame, (cx, cy), 5, (0, 0, 255), -1)
                
                # Draw path
                if len(self.track_history[id]) > 1:
                    points = [(int((x1+x2)/2), y) for y in self.track_history[id][-5:]]
                    for i in range(1, len(points)):
                        cv2.line(frame, points[i-1], points[i], (255, 0, 0), 2)
        
        # Draw counting line
        cv2.line(frame, (0, self.line_position), (frame.shape[1], self.line_position), (255, 0, 0), 4)
        cv2.rectangle(frame, (0, self.line_position - self.offset), 
                     (frame.shape[1], self.line_position + self.offset), (255, 0, 0), 2)
        
        # Display information
        self.draw_info_panel(frame)
        
        # Log events
        if current_in > 0 or current_out > 0:
            self.log_event(current_in, current_out)
        
        return frame
    
    def draw_info_panel(self, frame):
        """Draw information panel"""
        # Background
        overlay = frame.copy()
        cv2.rectangle(overlay, (10, 10), (400, 200), (0, 0, 0), -1)
        cv2.addWeighted(overlay, 0.7, frame, 0.3, 0, frame)
        
        # Information
        y_offset = 40
        cv2.putText(frame, f"IN: {self.counter_in}", (20, y_offset), 
                   cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0, 255, 0), 2)
        
        y_offset += 40
        cv2.putText(frame, f"OUT: {self.counter_out}", (20, y_offset), 
                   cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0, 0, 255), 2)
        
        y_offset += 40
        net_count = self.counter_in - self.counter_out
        cv2.putText(frame, f"NET: {net_count}", (20, y_offset), 
                   cv2.FONT_HERSHEY_SIMPLEX, 1.2, (255, 255, 0), 2)
        
        y_offset += 40
        cv2.putText(frame, f"FPS: {self.current_fps:.1f}", (20, y_offset), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2)
        
        # Time
        current_time = datetime.now().strftime("%H:%M:%S")
        cv2.putText(frame, current_time, (frame.shape[1] - 150, 30), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2)
    
    def log_event(self, current_in, current_out):
        """Log event"""
        log_entry = {
            'timestamp': datetime.now().isoformat(),
            'in_count': current_in,
            'out_count': current_out,
            'total_in': self.counter_in,
            'total_out': self.counter_out,
            'net_count': self.counter_in - self.counter_out
        }
        self.data_log.append(log_entry)
    
    def save_data(self):
        """Save data"""
        if not self.data_log:
            print("No data to save!")
            return
        
        filename = f"human_count_data_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        
        data = {
            'summary': {
                'total_in': self.counter_in,
                'total_out': self.counter_out,
                'net_count': self.counter_in - self.counter_out,
                'session_duration': len(self.data_log),
                'export_time': datetime.now().isoformat()
            },
            'events': self.data_log
        }
        
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        
        print(f"Data saved to {filename}")
        return filename
    
    def reset_counters(self):
        """Reset all counters"""
        self.counter_in = 0
        self.counter_out = 0
        self.track_history.clear()
        self.entered_ids.clear()
        self.exited_ids.clear()
        self.data_log.clear()
        print("All counters reset!")
    
    def adjust_line_position(self, new_position):
        """Adjust line position"""
        self.line_position = new_position
        print(f"Line position adjusted: {new_position}")
    
    def run(self):
        """Run human counting system"""
        print("\n" + "="*50)
        print("HUMAN COUNTER")
        print("="*50)
        print("Controls:")
        print("   - Press 'q' to quit")
        print("   - Press 'r' to reset counter")
        print("   - Press 's' to save data")
        print("   - Press 'p' to pause")
        print("   - Press '+' to increase line position")
        print("   - Press '-' to decrease line position")
        print("   - Press 'c' to capture screenshot")
        print("="*50)
        
        if not self.start_camera():
            return
        
        paused = False
        frame_count = 0
        
        try:
            while True:
                if not paused:
                    ret, frame = self.cap.read()
                    if not ret:
                        print("Cannot read frame from camera!")
                        break
                    
                    # Process frame
                    processed_frame = self.process_frame(frame)
                    
                    # Display frame
                    cv2.imshow("Human Counter", processed_frame)
                    frame_count += 1
                    
                    # Display information every 30 frames
                    if frame_count % 30 == 0:
                        print(f"Frame {frame_count}: IN={self.counter_in}, OUT={self.counter_out}, NET={self.counter_in - self.counter_out}")
                
                # Handle key presses
                key = cv2.waitKey(1) & 0xFF
                
                if key == ord('q'):
                    break
                elif key == ord('r'):
                    self.reset_counters()
                elif key == ord('s'):
                    self.save_data()
                elif key == ord('p'):
                    paused = not paused
                    status = "Paused" if paused else "Resumed"
                    print(f"{status}")
                elif key == ord('+'):
                    self.adjust_line_position(self.line_position + 10)
                elif key == ord('-'):
                    self.adjust_line_position(self.line_position - 10)
                elif key == ord('c'):
                    # Capture screenshot
                    screenshot_name = f"screenshot_{datetime.now().strftime('%Y%m%d_%H%M%S')}.jpg"
                    cv2.imwrite(screenshot_name, processed_frame)
                    print(f"Screenshot saved: {screenshot_name}")
        
        except KeyboardInterrupt:
            print("\nStopped by user")
        
        finally:
            # Display final statistics
            print("\nFinal Statistics:")
            print(f"   - Total IN: {self.counter_in}")
            print(f"   - Total OUT: {self.counter_out}")
            print(f"   - NET: {self.counter_in - self.counter_out}")
            print(f"   - Average FPS: {self.current_fps:.1f}")
            
            # Save final data
            if self.data_log:
                self.save_data()
            
            # Release resources
            self.cap.release()
            cv2.destroyAllWindows()
            print("Program exited!")

def main():
    """Main function"""
    print("Starting Human Counter...")
    
    # Check model
    if not os.path.exists("yolov8n.pt"):
        print("Model yolov8n.pt not found!")
        print("Downloading model...")
        try:
            from ultralytics import YOLO
            model = YOLO("yolov8n.pt")
            print("Model downloaded successfully!")
        except Exception as e:
            print(f"Error downloading model: {e}")
            return
    
    # Initialize and run
    counter = HumanCounter()
    counter.run()

if __name__ == "__main__":
    main()
