# MNIST in 146 bytes

A tiny Python program that looks at a picture of a handwritten digit and says which digit it is.

- **Size:** 146 bytes. That is the whole file, with the trained model inside.
- **Score:** 95.10%. It gets 9,510 of 10,000 test pictures right.

Python and NumPy are not counted in the size.

## Try it

```sh
pip install numpy
python verify.py
```

This downloads the test pictures and prints the size and score.

## Use it

Put a 28×28 picture (white digit, black background, numbers 0 to 255) in `X`. The answer comes out in `p`.

```python
scope = {"X": picture}
exec(open("mnist146.py", "rb").read(), scope)
print(scope["p"])
```

**Do not copy and paste the code from `mnist146.py`.** It has invisible characters that will get lost. Download the file.

## How it works

1. Find the edges and curves in the picture.
2. Turn them into 49 numbers.
3. Use the 49 letters in the code to give each digit, 0 to 9, a score.
4. Pick the digit with the lowest score.

The 49 letters are the model. We found them by trial and error: change some letters, keep what works better, repeat. We used only the training pictures for this.

## Thanks

We built on the ideas and letters of [Miles Cranmer](https://x.com/MilesCranmer/status/2137236204248764563), [Solstice](https://x.com/SolsticeEm73365/status/2137307196853739661), [AjanRaj](https://x.com/ajanraj25/status/2137349217542668606) and [Kane1440](https://github.com/Kane1440/ByteDigits).
