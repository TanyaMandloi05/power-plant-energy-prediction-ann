import torch
import torch.nn as nn
class ANN(nn.Module):
    
    def __init__(self, input_size):
       
        super().__init__()

        self.model = nn.Sequential(
            nn.Linear(input_size, 6),
            nn.ReLU(),

            nn.Linear(6, 6),
            nn.ReLU(),
            nn.Linear(6, 1)
    )
    def forward(self, x):
        return self.model(x)