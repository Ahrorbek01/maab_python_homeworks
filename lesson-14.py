import numpy as np
from PIL import Image


# ==============================
# TASK 1
# Fahrenheit to Celsius conversion using numpy.vectorize
# ==============================

def fahrenheit_to_celsius(F):
    return (F - 32) * 5 / 9


def task1():
    temps_f = np.array([32, 68, 100, 212, 77])
    vectorized_converter = np.vectorize(fahrenheit_to_celsius)
    temps_c = vectorized_converter(temps_f)

    print("Task 1: Fahrenheit to Celsius")
    print("Fahrenheit:", temps_f)
    print("Celsius:", temps_c)
    print("-" * 50)


# ==============================
# TASK 2
# Custom power function using numpy.vectorize
# ==============================

def power_function(number, power):
    return number ** power


def task2():
    numbers = np.array([2, 3, 4, 5])
    powers = np.array([1, 2, 3, 4])

    vectorized_power = np.vectorize(power_function)
    results = vectorized_power(numbers, powers)

    print("Task 2: Custom Power Function")
    print("Numbers:", numbers)
    print("Powers:", powers)
    print("Results:", results)
    print("-" * 50)


# ==============================
# TASK 3
# Solve system of linear equations
# ==============================

def task3():
    A = np.array([
        [4, 5, 6],
        [3, -1, 1],
        [2, 1, -2]
    ])

    b = np.array([7, 4, 5])

    solution = np.linalg.solve(A, b)

    print("Task 3: Solution of system (x, y, z)")
    print("Solution:", solution)
    print("-" * 50)


# ==============================
# TASK 4
# Electrical circuit system
# ==============================

def task4():
    A = np.array([
        [10, -2, 3],
        [-2, 8, -1],
        [3, -1, 6]
    ])

    b = np.array([12, -5, 15])

    solution = np.linalg.solve(A, b)

    print("Task 4: Currents (I1, I2, I3)")
    print("Solution:", solution)
    print("-" * 50)


# ==============================
# IMAGE MANIPULATION SECTION
# ==============================

# 1. Flip Image
def flip_image(img_array):
    flipped_horizontal = np.fliplr(img_array)
    flipped_vertical = np.flipud(img_array)
    return flipped_horizontal, flipped_vertical


# 2. Add Random Noise
def add_noise(img_array, noise_level=30):
    noise = np.random.randint(-noise_level, noise_level, img_array.shape, dtype=np.int16)
    noisy_image = img_array.astype(np.int16) + noise
    noisy_image = np.clip(noisy_image, 0, 255)
    return noisy_image.astype(np.uint8)


# 3. Brighten Channels
def brighten_channels(img_array, value=40):
    brightened = img_array.astype(np.int16)
    brightened[:, :, 0] += value  # Increase Red channel
    brightened = np.clip(brightened, 0, 255)
    return brightened.astype(np.uint8)


# 4. Apply Mask
def apply_mask(img_array, mask_size=100):
    masked = img_array.copy()
    h, w, _ = masked.shape

    center_h = h // 2
    center_w = w // 2

    half = mask_size // 2

    masked[center_h-half:center_h+half,
           center_w-half:center_w+half] = [0, 0, 0]

    return masked


def image_processing():
    print("Image Processing Started...")

    # Read image using PIL
    image = Image.open("images/birds.jpg")
    img_array = np.array(image)

    # Flip
    flipped_h, flipped_v = flip_image(img_array)
    Image.fromarray(flipped_h).save("flipped_horizontal.jpg")
    Image.fromarray(flipped_v).save("flipped_vertical.jpg")

    # Add noise
    noisy_img = add_noise(img_array)
    Image.fromarray(noisy_img).save("noisy_image.jpg")

    # Brighten red channel
    bright_img = brighten_channels(img_array)
    Image.fromarray(bright_img).save("brightened_image.jpg")

    # Apply mask
    masked_img = apply_mask(img_array)
    Image.fromarray(masked_img).save("masked_image.jpg")

    print("Image Processing Completed.")
    print("-" * 50)


# ==============================
# MAIN
# ==============================

if __name__ == "__main__":
    task1()
    task2()
    task3()
    task4()
    image_processing()