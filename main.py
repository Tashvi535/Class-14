import cv2
import numpy as np
import matplotlib.pyplot as plt

def apply_filter(image, filter_type):
	filtered_image=image.copy()
	if filter_type=="red_tint":
		filtered_image[:,:, 1]=0  #green 0
		filtered_image[:,:,0]=0  #blue 0
	elif filter_type=="green_tint":
		filtered_image[:,:,0]=0  #blue 0
		filtered_image[:,:,2]=0  #red 0
	elif filter_type=="blue_tint":
		filtered_image[:,:,1]=0  #green 0
		filtered_image[:,:,2]=0  #red 0
	elif filter_type=="sobel":
		gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
		sobelx = cv2.Sobel(gray_image, cv2.CV_64F, 1, 0, ksize=3)
		sobely = cv2.Sobel(gray_image, cv2.CV_64F, 0, 1, ksize=3)
		combined_sobel = cv2.bitwise_or(sobelx.astype('uint8'), sobely.astype('uint8'))
		filtered_image = cv2.cvtColor(combined_sobel, cv2.COLOR_GRAY2BGR)
	elif filter_type=="canny":
		gray_image=cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
		edges=cv2.Canny(gray_image, 100, 200)
		filtered_image=cv2.cvtColor(edges, cv2.COLOR_GRAY2BGR)
	return filtered_image

def show_image(image, title="Image"):
	image_rgb=cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
	plt.imshow(image_rgb)
	plt.title(title)
	plt.axis('off')
	plt.show()

image_path='example.jpg'
image=cv2.imread(image_path)
if image is None:
	print("Error image not found")
else:
	filter_type="original"
	print("Press the following keys to apply filters: ")
	print("r - Red Tint")
	print("g - Green Tint")
	print("b - Blue Tint")
	print("s - Sobel Edge Detection")
	print("c - Canny Edge Detection")
	print("q - Quit")

	while True:
		filtered_image=apply_filter(image, filter_type)
		show_image(filtered_image, title=filter_type.capitalize() + " filter")
		key = input("Enter a key (r/g/b/s/c/q): ").strip().lower()
		if key=='r':
			filter_type="red_tint"
		elif key=='g':
			filter_type="green_tint"
		elif key=='b':
			filter_type="blue_tint"
		elif key=='s':
			filter_type="sobel"
		elif key=='c':
			filter_type="canny"
		elif key=='q':
			print("Exiting")
			break
		else:
			print("Invalid key")
