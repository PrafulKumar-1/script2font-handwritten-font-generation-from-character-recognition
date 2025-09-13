import numpy as np
from PIL import Image, ImageFont, ImageDraw
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score

# Synthetic handwritten character data (limited for demonstration)
# Each character is represented as a 28x28 grayscale image (flattened to a 784-element vector)
# Characters: '0', '1', '2'
# Data format: (image_data, label)
synthetic_data = [
    (np.random.randint(0, 256, size=(28, 28)), '0'),
    (np.random.randint(0, 256, size=(28, 28)), '0'),
    (np.random.randint(0, 256, size=(28, 28)), '1'),
    (np.random.randint(0, 256, size=(28, 28)), '1'),
    (np.random.randint(0, 256, size=(28, 28)), '2'),
    (np.random.randint(0, 256, size=(28, 28)), '2'),
]

# Preprocess the data
images = np.array([img.flatten() for img, _ in synthetic_data])
labels = np.array([label for _, label in synthetic_data])

# Split data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(images, labels, test_size=0.2, random_state=42)

# Train a simple KNN classifier
knn = KNeighborsClassifier(n_neighbors=3)
knn.fit(X_train, y_train)

# Evaluate the classifier
y_pred = knn.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)
print(f"Accuracy: {accuracy}")

# Function to predict a character and generate an image
def generate_character_image(character, model, image_size=(28, 28)):
    # Create a blank image
    img = Image.new('L', image_size, color=255)  # White background
    d = ImageDraw.Draw(img)
    font_size = 20
    font = ImageFont.truetype("arial.ttf", font_size) # Requires arial.ttf to be present
    text_width, text_height = d.textsize(character, font=font)
    position = ((image_size[0] - text_width) / 2, (image_size[1] - text_height) / 2)
    d.text(position, character, fill=0, font=font) # Black text

    # Convert the image to a numpy array and flatten it
    img_array = np.array(img).flatten()

    # Predict the character using the model (if needed)
    predicted_character = model.predict([img_array])[0] if model else character

    # Return the image
    return img

# Generate images for '0', '1', and '2'
char_images = {}
for char in ['0', '1', '2']:
    char_images[char] = generate_character_image(char, knn)

# Display the generated images
fig, axes = plt.subplots(1, 3, figsize=(8, 3))
for i, char in enumerate(['0', '1', '2']):
    axes[i].imshow(char_images[char], cmap='gray')
    axes[i].set_title(f"Character: {char}")
    axes[i].axis('off')

plt.tight_layout()
plt.show()

# Basic font generation (Illustrative - does not create a functional font file)
# This section demonstrates how the recognized characters could be used.
print("Font Generation (Illustrative):")
for char, img_array in char_images.items():
    print(f"Character '{char}': Image data shape - {img_array.shape}")
print("Note: This script does not create a functional font file (.ttf, .otf).")
print("      It demonstrates the character recognition and image generation aspects.")