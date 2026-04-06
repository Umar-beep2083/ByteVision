import torch
import torch.nn as nn
import torch.optim as optim
from torch.utils.data import DataLoader

class MalwareCNN(nn.Module):
    def __init__(self, num_classes=5):
        super(MalwareCNN, self).__init__()
        self.features = nn.Sequential(
            nn.Conv2d(1, 32, kernel_size=3, padding=1),
            nn.ReLU(),
            nn.MaxPool2d(2),
            nn.Conv2d(32, 64, kernel_size=3, padding=1),
            nn.ReLU(),
            nn.MaxPool2d(2),
        )
        self.classifier = nn.Sequential(
            nn.Linear(64 * 64 * 64, 512), # Assuming 256x256 input
            nn.ReLU(),
            nn.Dropout(0.3),
            nn.Linear(512, num_classes)
        )

    def forward(self, x):
        x = self.features(x)
        x = x.view(x.size(0), -1)
        x = self.classifier(x)
        return x

if __name__ == '__main__':
    print("[*] Model architecture defined. Waiting for Malimg Dataset to begin training loop...")
