import numpy as np
import skimage
import matplotlib.pyplot as plt
import matplotlib.image as mpimg
import os
import scipy.misc as sm


# converts the rgb image to a greyscale image,
# and returns it
def rgb2gray(rgb):
    r, g, b = rgb[:, :, 0], rgb[:, :, 1], rgb[:, :, 2]
    gray = 0.2989 * r + 0.5870 * g + 0.1140 * b
    return gray


# collects the images from the specified location,
# converts them to greyscale using the function rgb2gray
# and returns
def load_data(dir_name='faces_imgs'):
    imgs = []
    for filename in os.listdir(dir_name):
        if os.path.isfile(dir_name + '/' + filename):
            img = mpimg.imread(dir_name + '/' + filename)
            img = rgb2gray(img)
            imgs.append(img)
    return imgs


# display the image in it's current state
def visualize(images, image_format=None, gray=False):
    plt.figure(figsize=(20, 40))
    for i, img in enumerate(images):
        if img.shape[0] == 3:
            img = img.transpose(1, 2, 0)
        plt_idx = i + 1
        plt.subplot(2, 2, plt_idx)
        plt.imshow(img, image_format)
    plt.show()
