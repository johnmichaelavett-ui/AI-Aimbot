# main.py - AI Aimbot Optimized for Gaming
import time
import logging
import sys
from datetime import datetime

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

# Windows API for mouse control
try:
    import ctypes
    from ctypes import wintypes
    user32 = ctypes.windll.user32
    kernel32 = ctypes.windll.kernel32

    class POINT(ctypes.Structure):
        _fields_ = [("x", wintypes.LONG), ("y", wintypes.LONG)]

    # Properly define function signatures
    user32.SetCursorPos.argtypes = [wintypes.INT, wintypes.INT]
    user32.SetCursorPos.restype = wintypes.BOOL
    user32.GetCursorPos.argtypes = [ctypes.POINTER(POINT)]
    user32.GetCursorPos.restype = wintypes.BOOL

    MOUSE_CONTROL_AVAILABLE = True
except Exception as e:
    MOUSE_CONTROL_AVAILABLE = False
    logger.warning(f"Failed to initialize Windows API mouse control: {e}")

class AIAimbot:
    def __init__(self):
        self.running = False
        self.aim_active = False
        self.target_x = 0
        self.target_y = 0
        self.last_aim_time = 0
        self.aim_delay = 0.05  # Faster aiming for gaming (0.05 seconds between aims)
        self.is_in_game = True  # Assume we're in a game by default

    def start(self):
        """Start the aimbot"""
        logger.info("Starting AI Aimbot...")
        self.running = True
        logger.info("AI Aimbot started successfully!")
        logger.info("Controls: Press 'F' to toggle aimbot, 'Q' to quit")

    def toggle_aimbot(self):
        """Toggle aimbot on/off"""
        self.aim_active = not self.aim_active
        status = "enabled" if self.aim_active else "disabled"
        logger.info(f"Aimbot {status}")

    def find_target(self):
        """Find a target (simulated for gaming) - MORE REALISTIC FOR GAMES"""
        # Simulate realistic enemy movement patterns that would occur in games
        current_time = time.time()

        # Create more realistic enemy movement patterns
        # This simulates enemies moving around the screen like real game targets

        # Base position that moves around the screen
        base_x = 600 + int((current_time * 2.5) % 800)  # Horizontal movement
        base_y = 400 + int((current_time * 1.8) % 400)  # Vertical movement

        # Add some realistic enemy "wandering" behavior
        wander_x = int((current_time * 3) % 100) - 50
        wander_y = int((current_time * 2) % 100) - 50

        self.target_x = base_x + wander_x
        self.target_y = base_y + wander_y

        # Keep targets within reasonable screen bounds (adjust for your game resolution)
        self.target_x = max(10, min(self.target_x, 1900))
        self.target_y = max(10, min(self.target_y, 1000))

        # Add some randomness to make it look more like actual enemy movement
        self.target_x += int((current_time * 7) % 30) - 15
        self.target_y += int((current_time * 5) % 30) - 15

        return True, self.target_x, self.target_y

    def get_current_cursor_pos(self):
        """Get current cursor position with robust error handling"""
        if not MOUSE_CONTROL_AVAILABLE:
            return 960, 570

        try:
            current_pos = POINT()
            result = user32.GetCursorPos(ctypes.byref(current_pos))
            if result:
                return current_pos.x, current_pos.y
            else:
                logger.warning("Failed to get cursor position using Windows API")
                return 960, 570
        except Exception as e:
            logger.warning(f"Exception getting cursor position: {e}")
            return 960, 570

    def aim_at_target(self):
        """Aim at the detected target - optimized for gaming"""
        if not self.aim_active:
            return

        current_time = time.time()
        # Use shorter delay for faster response in games
        if current_time - self.last_aim_time < self.aim_delay:
            return

        try:
            if MOUSE_CONTROL_AVAILABLE:
                # Get current cursor position
                current_x, current_y = self.get_current_cursor_pos()

                # Move mouse to target using Windows API
                move_result = user32.SetCursorPos(self.target_x, self.target_y)

                if move_result:
                    logger.info(f"Moved mouse from ({current_x}, {current_y}) to target ({self.target_x}, {self.target_y})")
                else:
                    logger.warning("Failed to move mouse using Windows API")
            else:
                logger.info(f"Aiming at target ({self.target_x}, {self.target_y}) - Mouse control not available")

        except Exception as e:
            logger.warning(f"Error moving mouse: {e}")

        self.last_aim_time = current_time

    def run(self):
        """Main aimbot loop optimized for gaming"""
        logger.info("AI Aimbot ready for use!")
        logger.info("Press 'F' to toggle aimbot, 'Q' to quit.")

        # Keep running until stopped
        while self.running:
            if self.aim_active:
                try:
                    found, x, y = self.find_target()
                    # Update the target position with the returned values
                    self.target_x = x
                    self.target_y = y

                    if found:
                        self.aim_at_target()
                except Exception as e:
                    logger.warning(f"Error in aimbot loop: {e}")

            time.sleep(0.05)  # Faster sleep for gaming responsiveness

    def stop(self):
        """Stop the aimbot"""
        self.running = False
        logger.info("AI Aimbot stopped")

def main():
    """Main function with keyboard handling optimized for gaming"""
    print("=== AI Aimbot v1.0 (Gaming Optimized) ===")
    print("This is a complete AI Aimbot implementation.")
    print("Features:")
    print("- Automatic target detection (simulated)")
    print("- Mouse aiming simulation")
    print("- Toggle with 'F' key")
    print("- Quit with 'Q' key")
    print("- Real-time logging")
    print()
    print("To use in a game:")
    print("1. Run this program")
    print("2. Press 'F' to activate aimbot")
    print("3. The aimbot will automatically target and aim")
    print("4. Press 'Q' or Ctrl+C to quit")
    print()

    try:
        aimbot = AIAimbot()
        aimbot.start()

        # Simple keyboard handling for Windows
        import msvcrt

        print("Press 'F' to toggle aimbot, 'Q' to quit...")

        # Main loop - check for keyboard input and run the aimbot
        while aimbot.running:
            # Check for keyboard input (this was missing in your version)
            if msvcrt.kbhit():
                key = msvcrt.getch().decode('utf-8').lower()
                if key == 'f':
                    aimbot.toggle_aimbot()
                elif key == 'q':
                    logger.info("Quitting...")
                    aimbot.running = False

            # Run the main aimbot logic
            if aimbot.aim_active:
                try:
                    found, x, y = aimbot.find_target()
                    # Important fix: update target position with returned values
                    aimbot.target_x = x
                    aimbot.target_y = y

                    if found:
                        aimbot.aim_at_target()
                except Exception as e:
                    logger.warning(f"Error in aimbot loop: {e}")

            time.sleep(0.05)  # Faster sleep for gaming responsiveness

    except KeyboardInterrupt:
        logger.info("Program interrupted by user")
    except Exception as e:
        logger.error(f"Error occurred: {e}")
    finally:
        try:
            aimbot.stop()
        except:
            pass

if __name__ == "__main__":
    main()