import os
import urllib.request
import warnings
from multiprocessing import Pool

import numpy as np

URL = "https://storage.googleapis.com/tensorflow/tf-keras-datasets/mnist.npz"


def guess(image):
    warnings.filterwarnings("ignore")
    scope = {"X": image}
    exec(open("mnist146.py", "rb").read(), scope)
    return int(scope["p"])


if __name__ == "__main__":
    if not os.path.exists("mnist.npz"):
        print("Downloading MNIST...")
        urllib.request.urlretrieve(URL, "mnist.npz")
    data = np.load("mnist.npz")
    images, answers = data["x_test"], data["y_test"]
    with Pool() as pool:
        guesses = pool.map(guess, images, chunksize=100)
    right = sum(g == a for g, a in zip(guesses, answers))
    print("Size:", os.path.getsize("mnist146.py"), "bytes")
    print(f"Right: {right} of {len(answers)} ({100 * right / len(answers):.2f}%)")
