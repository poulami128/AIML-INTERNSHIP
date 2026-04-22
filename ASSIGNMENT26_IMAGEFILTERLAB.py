import cv2

# Load image
img = cv2.imread("sample.jpg")

# Convert to grayscale
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# Apply blur
blur = cv2.GaussianBlur(img, (7, 7), 0)

# Edge detection
edges = cv2.Canny(img, 100, 200)

# Show images
cv2.imshow("Original Image", img)
cv2.imshow("Grayscale", gray)
cv2.imshow("Blurred", blur)
cv2.imshow("Edges", edges)

cv2.waitKey(0)
cv2.destroyAllWindows()