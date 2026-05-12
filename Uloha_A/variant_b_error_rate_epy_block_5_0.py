import numpy as np
from gnuradio import gr

class blk(gr.sync_block):
    def __init__(self, restart=False):
        gr.sync_block.__init__(self, name='SER', in_sig=[np.byte, np.byte], out_sig=[np.float32])
        self.total_symbols = 0
        self.error_symbols = 0

    def work(self, input_items, output_items):
        self.error_symbols += np.count_nonzero(input_items[0] != input_items[1])
        self.total_symbols += len(input_items[0])
        res = self.error_symbols / self.total_symbols if self.total_symbols > 0 else 0
        output_items[0][:] = np.log10(res) if res > 0 else -7.0
        return len(output_items[0])
