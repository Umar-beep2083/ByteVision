import torchvision.transforms as transforms
from torchvision.datasets import ImageFolder
from torch.utils.data import DataLoader, random_split

def load_malware_images(data_dir, batch_size=32):
    """
    Binds PyTorch tensors to folders containing Grayscale Executable Conversions.
    """
    transform = transforms.Compose([
        transforms.Grayscale(num_output_channels=1),
        transforms.Resize((256, 256)),
        transforms.ToTensor(),
        transforms.Normalize(mean=[0.5], std=[0.5])
    ])
    
    # dataset = ImageFolder(root=data_dir, transform=transform)
    print("DataLoader pipeline initialized. Waiting for raw file architecture.")
