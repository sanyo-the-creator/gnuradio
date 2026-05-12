import numpy as np
from gnuradio import gr

class blk(gr.sync_block):
    def __init__(self, restart=False, frame_len=100):
        gr.sync_block.__init__(
            self,
            name='FER Counter',
            in_sig=[np.byte, np.byte],
            out_sig=[np.float32]
        )
        self.frame_len = frame_len
        self.total_frames = 0
        self.error_frames = 0

    def work(self, input_items, output_items):
        n = len(input_items[0])
        num_frames = n // self.frame_len

        for i in range(num_frames):
            start = i * self.frame_len
            end = start + self.frame_len
            if not np.array_equal(input_items[0][start:end], input_items[1][start:end]):
                self.error_frames += 1
            self.total_frames += 1

        if self.total_frames > 0:
            fer = self.error_frames / self.total_frames
            output_items[0][:] = np.log10(fer) if fer > 0 else -7.0
        else:
            output_items[0][:] = -7.0

        return n
