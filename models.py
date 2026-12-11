import torch.nn as nn

class Tokenizer(nn.Module):
    def __init__(
            self,
            *args,
            **kwargs
        ):
        super().__init__(*args, **kwargs)
        
    def forward(self, x):
        pass