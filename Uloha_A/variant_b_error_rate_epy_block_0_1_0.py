import numpy as np
from gnuradio import gr

class blk(gr.sync_block):
    def __init__(self, restart=False):
        gr.sync_block.__init__(self, name='BER', in_sig=[np.byte, np.byte], out_sig=[np.float32])
        self.total_bits = 0
        self.error_bits = 0

    def work(self, input_items, output_items):
        in0, in1 = input_items[0], input_items[1]
        diff = np.bitwise_xor(in0, in1)
        self.error_bits += np.unpackbits(diff.astype(np.uint8)).sum()
        self.total_bits += len(in0) * 8
        res = self.error_bits / self.total_bits if self.total_bits > 0 else 0
        output_items[0][:] = np.log10(res) if res > 0 else -7.0
        return len(output_items[0])
