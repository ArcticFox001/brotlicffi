"""Regression for issue #167. Run with: python test/test.py"""
import random

import brotlicffi


def test_encoder_backpressure():
    if not __debug__:
        raise RuntimeError('Run this test without -O or -OO.')

    rng = random.Random(20201216)
    data = bytes(rng.getrandbits(8) for _ in range(2 * 1024 * 1024))
    encoder = brotlicffi.Compressor(quality=11, lgwin=22)
    step = 16 * 1024
    for offset in range(0, len(data), step):
        print('Call:', offset // step + 1, flush=True)
        encoder.process(data[offset:offset + step])

    encoder.finish()
    print('Finished')


if __name__ == '__main__':
    test_encoder_backpressure()
