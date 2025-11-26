"""
Performance Monitoring Utility
Captures CPU, memory, and battery metrics during test execution
"""
import subprocess
import json
import re
import logging
from typing import Dict, Optional
from datetime import datetime
from pathlib import Path

logger = logging.getLogger(__name__)


class PerformanceMonitor:
    """Monitors and captures performance metrics for mobile applications"""
    
    def __init__(self, device_id: str, app_package: str, platform: str = "android"):
        """
        Initialize PerformanceMonitor
        
        Args:
            device_id: Device UDID or serial number
            app_package: Application package name
            platform: Platform name (android/ios)
        """
        self.device_id = device_id
        self.app_package = app_package
        self.platform = platform.lower()
        self.metrics: Dict = {}
        self.start_metrics: Dict = {}
        self.end_metrics: Dict = {}
    
    def start_monitoring(self) -> Dict:
        """
        Start monitoring and capture initial metrics
        
        Returns:
            Dictionary of initial metrics
        """
        logger.info(f"Starting performance monitoring for {self.app_package}")
        self.start_metrics = self._capture_metrics()
        self.start_metrics['timestamp'] = datetime.now().isoformat()
        return self.start_metrics
    
    def stop_monitoring(self) -> Dict:
        """
        Stop monitoring and capture final metrics
        
        Returns:
            Dictionary of final metrics
        """
        logger.info(f"Stopping performance monitoring for {self.app_package}")
        self.end_metrics = self._capture_metrics()
        self.end_metrics['timestamp'] = datetime.now().isoformat()
        
        # Calculate differences
        self.metrics = {
            'start': self.start_metrics,
            'end': self.end_metrics,
            'delta': self._calculate_delta()
        }
        return self.metrics
    
    def _capture_metrics(self) -> Dict:
        """
        Capture current performance metrics
        
        Returns:
            Dictionary of current metrics
        """
        metrics = {}
        
        if self.platform == "android":
            metrics.update(self._capture_android_metrics())
        elif self.platform == "ios":
            metrics.update(self._capture_ios_metrics())
        
        return metrics
    
    def _capture_android_metrics(self) -> Dict:
        """Capture Android-specific metrics using adb"""
        metrics = {}
        
        try:
            # CPU Usage
            cpu_cmd = f'adb -s {self.device_id} shell dumpsys cpuinfo | grep {self.app_package}'
            result = subprocess.run(cpu_cmd, shell=True, capture_output=True, text=True)
            if result.returncode == 0 and result.stdout:
                # Parse CPU percentage
                cpu_match = re.search(r'(\d+\.?\d*)%', result.stdout)
                metrics['cpu_percent'] = float(cpu_match.group(1)) if cpu_match else 0.0
            else:
                metrics['cpu_percent'] = 0.0
            
            # Memory Usage
            mem_cmd = f'adb -s {self.device_id} shell dumpsys meminfo {self.app_package}'
            result = subprocess.run(mem_cmd, shell=True, capture_output=True, text=True)
            if result.returncode == 0:
                # Parse PSS (Proportional Set Size)
                pss_match = re.search(r'TOTAL\s+(\d+)', result.stdout)
                metrics['memory_mb'] = int(pss_match.group(1)) / 1024 if pss_match else 0.0
            else:
                metrics['memory_mb'] = 0.0
            
            # Battery Level
            battery_cmd = f'adb -s {self.device_id} shell dumpsys battery | grep level'
            result = subprocess.run(battery_cmd, shell=True, capture_output=True, text=True)
            if result.returncode == 0:
                level_match = re.search(r'level: (\d+)', result.stdout)
                metrics['battery_level'] = int(level_match.group(1)) if level_match else 100
            else:
                metrics['battery_level'] = 100
                
        except Exception as e:
            logger.warning(f"Error capturing Android metrics: {e}")
            metrics = {'cpu_percent': 0.0, 'memory_mb': 0.0, 'battery_level': 100}
        
        return metrics
    
    def _capture_ios_metrics(self) -> Dict:
        """Capture iOS-specific metrics using instruments"""
        metrics = {}
        
        try:
            # For iOS, we would use instruments or similar tools
            # This is a placeholder implementation
            metrics = {
                'cpu_percent': 0.0,
                'memory_mb': 0.0,
                'battery_level': 100
            }
            logger.info("iOS metrics capture - requires additional setup with instruments")
        except Exception as e:
            logger.warning(f"Error capturing iOS metrics: {e}")
            metrics = {'cpu_percent': 0.0, 'memory_mb': 0.0, 'battery_level': 100}
        
        return metrics
    
    def _calculate_delta(self) -> Dict:
        """
        Calculate difference between start and end metrics
        
        Returns:
            Dictionary of metric differences
        """
        delta = {}
        
        if self.start_metrics and self.end_metrics:
            delta['cpu_percent'] = self.end_metrics.get('cpu_percent', 0) - self.start_metrics.get('cpu_percent', 0)
            delta['memory_mb'] = self.end_metrics.get('memory_mb', 0) - self.start_metrics.get('memory_mb', 0)
            delta['battery_level'] = self.end_metrics.get('battery_level', 100) - self.start_metrics.get('battery_level', 100)
        
        return delta
    
    def get_metrics(self) -> Dict:
        """
        Get all captured metrics
        
        Returns:
            Dictionary of all metrics
        """
        return self.metrics
    
    def save_metrics(self, filepath: str):
        """
        Save metrics to JSON file
        
        Args:
            filepath: Path to save the metrics file
        """
        metrics_path = Path(filepath)
        metrics_path.parent.mkdir(parents=True, exist_ok=True)
        
        with open(metrics_path, 'w') as f:
            json.dump(self.metrics, f, indent=2)
        
        logger.info(f"Performance metrics saved to {filepath}")

