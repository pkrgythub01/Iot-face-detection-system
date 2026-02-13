"""
IoT Controller Module
Controls GPIO devices (locks, LEDs, buzzer) on Raspberry Pi
"""

import time
from typing import Optional


class IoTController:
    """GPIO controller for IoT devices"""
    
    def __init__(self, config):
        """
        Initialize IoT controller
        
        Args:
            config: GPIO configuration dictionary
        """
        self.config = config
        self.enabled = config.get('enabled', True)
        
        if not self.enabled:
            print("⚠ GPIO control disabled in configuration")
            self.GPIO = None
            return
        
        self.pin_mode = config.get('pin_mode', 'BCM')
        self.pins = config.get('pins', {})
        self.lock_duration = config.get('lock_duration', 5)
        
        # Try to import RPi.GPIO
        try:
            import RPi.GPIO as GPIO
            self.GPIO = GPIO
            self._setup_gpio()
            print("✓ IoT controller initialized")
        except ImportError:
            print("⚠ RPi.GPIO not available. Running in simulation mode.")
            self.GPIO = None
        except Exception as e:
            print(f"⚠ Failed to initialize GPIO: {e}")
            self.GPIO = None
    
    def _setup_gpio(self):
        """Setup GPIO pins"""
        if not self.GPIO:
            return
        
        try:
            # Set pin numbering mode
            if self.pin_mode == 'BCM':
                self.GPIO.setmode(self.GPIO.BCM)
            else:
                self.GPIO.setmode(self.GPIO.BOARD)
            
            # Disable warnings
            self.GPIO.setwarnings(False)
            
            # Setup output pins
            if 'lock' in self.pins:
                self.GPIO.setup(self.pins['lock'], self.GPIO.OUT, initial=self.GPIO.LOW)
            
            if 'led_green' in self.pins:
                self.GPIO.setup(self.pins['led_green'], self.GPIO.OUT, initial=self.GPIO.LOW)
            
            if 'led_red' in self.pins:
                self.GPIO.setup(self.pins['led_red'], self.GPIO.OUT, initial=self.GPIO.LOW)
            
            if 'buzzer' in self.pins:
                self.GPIO.setup(self.pins['buzzer'], self.GPIO.OUT, initial=self.GPIO.LOW)
            
            print(f"✓ GPIO pins configured (mode: {self.pin_mode})")
        
        except Exception as e:
            print(f"Error setting up GPIO: {e}")
            self.GPIO = None
    
    def grant_access(self):
        """Execute actions for authorized access"""
        print("🟢 GRANTING ACCESS")
        
        if self.GPIO:
            # Turn on green LED
            self._set_pin('led_green', True)
            
            # Turn off red LED
            self._set_pin('led_red', False)
            
            # Unlock door
            self._unlock_door()
            
            # Short beep
            self._beep(count=1, duration=0.1)
            
            # Keep green LED on for lock duration
            time.sleep(self.lock_duration)
            
            # Lock door
            self._lock_door()
            
            # Turn off green LED
            self._set_pin('led_green', False)
        else:
            # Simulation mode
            print("  [SIM] Green LED ON")
            print(f"  [SIM] Door UNLOCKED for {self.lock_duration}s")
            print("  [SIM] Beep!")
            time.sleep(0.5)
            print("  [SIM] Door LOCKED")
            print("  [SIM] Green LED OFF")
    
    def deny_access(self):
        """Execute actions for unauthorized access"""
        print("🔴 DENYING ACCESS")
        
        if self.GPIO:
            # Turn on red LED
            self._set_pin('led_red', True)
            
            # Turn off green LED
            self._set_pin('led_green', False)
            
            # Alert beeps
            self._beep(count=3, duration=0.2, interval=0.2)
            
            # Keep red LED on for 2 seconds
            time.sleep(2.0)
            
            # Turn off red LED
            self._set_pin('led_red', False)
        else:
            # Simulation mode
            print("  [SIM] Red LED ON")
            print("  [SIM] Alert beeps!")
            time.sleep(0.5)
            print("  [SIM] Red LED OFF")
    
    def _unlock_door(self):
        """Unlock electromagnetic lock"""
        if self.GPIO and 'lock' in self.pins:
            self.GPIO.output(self.pins['lock'], self.GPIO.HIGH)
            print("  → Door unlocked")
        else:
            print("  [SIM] Door unlocked")
    
    def _lock_door(self):
        """Lock electromagnetic lock"""
        if self.GPIO and 'lock' in self.pins:
            self.GPIO.output(self.pins['lock'], self.GPIO.LOW)
            print("  → Door locked")
        else:
            print("  [SIM] Door locked")
    
    def _set_pin(self, pin_name: str, state: bool):
        """
        Set pin state
        
        Args:
            pin_name: Name of the pin (e.g., 'led_green')
            state: True for HIGH, False for LOW
        """
        if self.GPIO and pin_name in self.pins:
            pin = self.pins[pin_name]
            self.GPIO.output(pin, self.GPIO.HIGH if state else self.GPIO.LOW)
    
    def _beep(self, count: int = 1, duration: float = 0.1, interval: float = 0.1):
        """
        Activate buzzer
        
        Args:
            count: Number of beeps
            duration: Duration of each beep in seconds
            interval: Interval between beeps in seconds
        """
        if self.GPIO and 'buzzer' in self.pins:
            buzzer_pin = self.pins['buzzer']
            
            for i in range(count):
                self.GPIO.output(buzzer_pin, self.GPIO.HIGH)
                time.sleep(duration)
                self.GPIO.output(buzzer_pin, self.GPIO.LOW)
                
                if i < count - 1:  # Don't wait after last beep
                    time.sleep(interval)
    
    def test_devices(self):
        """Test all connected devices"""
        print("\n" + "="*60)
        print("TESTING IoT DEVICES")
        print("="*60 + "\n")
        
        if not self.GPIO:
            print("⚠ GPIO not available. Running in simulation mode.\n")
        
        # Test green LED
        print("Testing Green LED...")
        self._set_pin('led_green', True)
        time.sleep(1)
        self._set_pin('led_green', False)
        print("✓ Green LED test complete\n")
        
        # Test red LED
        print("Testing Red LED...")
        self._set_pin('led_red', True)
        time.sleep(1)
        self._set_pin('led_red', False)
        print("✓ Red LED test complete\n")
        
        # Test buzzer
        print("Testing Buzzer...")
        self._beep(count=2, duration=0.2, interval=0.3)
        print("✓ Buzzer test complete\n")
        
        # Test lock
        print("Testing Lock...")
        self._unlock_door()
        time.sleep(2)
        self._lock_door()
        print("✓ Lock test complete\n")
        
        print("="*60)
        print("ALL TESTS COMPLETE")
        print("="*60 + "\n")
    
    def cleanup(self):
        """Cleanup GPIO resources"""
        if self.GPIO:
            try:
                # Ensure all pins are LOW
                for pin_name, pin in self.pins.items():
                    self.GPIO.output(pin, self.GPIO.LOW)
                
                # Cleanup GPIO
                self.GPIO.cleanup()
                print("✓ GPIO cleanup complete")
            except Exception as e:
                print(f"Error during GPIO cleanup: {e}")
    
    def __del__(self):
        """Destructor to ensure GPIO cleanup"""
        if self.enabled:
            self.cleanup()
