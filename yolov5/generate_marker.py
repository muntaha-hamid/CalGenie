import cv2
import cv2.aruco as aruco
import os

# Show current working directory
print("Saving in folder:", os.getcwd())

# Select dictionary
aruco_dict = aruco.getPredefinedDictionary(aruco.DICT_4X4_50)

# Generate marker
marker = aruco.generateImageMarker(aruco_dict, 0, 500)

# Save image
filename = "aruco_marker.png"
cv2.imwrite(filename, marker)

print("Marker saved as:", os.path.abspath(filename))