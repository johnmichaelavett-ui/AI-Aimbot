# Portion of screen to be captured (This forms a square/rectangle around the center of screen)
screenShotHeight = 320
screenShotWidth = 320

# Use "left" or "right" for the mask side depending on where the interfering object is, useful for 3rd player models or large guns
useMask = False
maskSide = "left"
maskWidth = 80
maskHeight = 200

# Autoaim mouse movement amplifier
aaMovementAmp = 0.3

# Person Class Confidence
confidence = 0.5

# Only aim at these detection classes. This model is COCO-trained (80 classes),
# so 0 = person. Anything else detected on screen is noise and is ignored.
aimClasses = [0]

# Ignore detections smaller than this many pixels — kills tiny false positives
# (icons, shadows, blob-shaped noise). Real enemies at play distance are bigger.
minBoxSize = 25

# Only aim when the target is within this radius (pixels) of the crosshair.
# Stops the mouse being pulled toward things way off to the side of the view.
aimConeRadius = 120

# Skip mouse corrections smaller than this — deadzone that stops jitter when
# you're already lined up on target.
aimDeadzone = 2

# What key to press to quit and shutdown the autoaim
aaQuitKey = "Q"

# If you want to aim slightly upwards towards the head
headshot_mode = True

# Displays the Corrections per second in the terminal
cpsDisplay = True

# Set to True if you want to get the visuals
visuals = True

# Smarter selection of people
centerOfScreen = True

# Show a small on-screen AIMBOT: ON/OFF indicator on your own display so you
# can see the toggle state. Local overlay only; does not change aim behavior.
showToggleIndicator = True

# ONNX ONLY - Choose 1 of the 3 below
# 1 - CPU
# 2 - AMD
# 3 - NVIDIA
onnxChoice = 2