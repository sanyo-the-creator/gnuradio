import numpy as np
from gnuradio import gr

class blk(gr.basic_block):
    def __init__(self):
        gr.basic_block.__init__(
            self,
            name='Hamming Encoder (7,4)',
            in_sig=[np.byte],
            out_sig=[np.byte]
        )

    def general_work(self, input_items, output_items):
        in0 = input_items[0]
        out = output_items[0]

        n_chunks = min(len(in0) // 4, len(out) // 7)
        for i in range(n_chunks):
            d = in0[i*4 : (i+1)*4]
            p1 = d[0] ^ d[1] ^ d[3]
            p2 = d[0] ^ d[2] ^ d[3]
            p3 = d[1] ^ d[2] ^ d[3]
            out[i*7:(i+1)*7] = [p1, p2, d[0], p3, d[1], d[2], d[3]]

        self.consume(0, n_chunks * 4)
        return n_chunks * 7
