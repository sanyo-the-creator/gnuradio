import numpy as np
from gnuradio import gr

class blk(gr.basic_block):
    def __init__(self):
        gr.basic_block.__init__(
            self,
            name='Hamming Decoder (7,4)',
            in_sig=[np.byte],
            out_sig=[np.byte]
        )

    def general_work(self, input_items, output_items):
        in0 = input_items[0]
        out = output_items[0]

        n_chunks = min(len(in0) // 7, len(out) // 4)
        for i in range(n_chunks):
            w = list(in0[i*7 : (i+1)*7])
            s1 = w[0] ^ w[2] ^ w[4] ^ w[6]
            s2 = w[1] ^ w[2] ^ w[5] ^ w[6]
            s3 = w[3] ^ w[4] ^ w[5] ^ w[6]

            syndrome = s1 + (s2 << 1) + (s3 << 2)

            if syndrome != 0 and syndrome <= 7:
                w[syndrome-1] = 1 - w[syndrome-1]

            out[i*4:(i+1)*4] = [w[2], w[4], w[5], w[6]]

        self.consume(0, n_chunks * 7)
        return n_chunks * 4
