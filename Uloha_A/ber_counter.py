import numpy as np
from gnuradio import gr

class blk(gr.sync_block):
    def __init__(self, restart=False):
        gr.sync_block.__init__(
            self,
            name='BER Counter',
            in_sig=[np.byte, np.byte],
            out_sig=[np.float32]
        )
        self.total_bits = 0
        self.error_bits = 0

    def work(self, input_items, output_items):
        in0 = input_items[0]
        in1 = input_items[1]

        diff = np.bitwise_xor(in0, in1)
        errors = np.count_nonzero(diff)

        self.total_bits += len(in0)
        self.error_bits += errors

        if self.total_bits > 0:
            ber = self.error_bits / self.total_bits
            output_items[0][:] = np.log10(ber) if ber > 0 else -7.0
        else:
            output_items[0][:] = -7.0

        return len(output_items[0])
