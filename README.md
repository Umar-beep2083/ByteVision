# ByteVision: Zero-Day Malware Image Classification 🦠👁️

> **STATUS: IN PROGRESS 🚧**
> The mathematical Hex-to-Grayscale converter and PyTorch CNN architecture have been successfully engineered. The project is currently awaiting dataset integration (such as the Malimg collection) to begin epoch training and validation checks.

---

## 📖 The Paradigm Shift
Traditional malware analysis relies upon heavy dynamic execution in Sandbox environments (which zero-day malware often detects and evades) or static signature hashing (which fails entirely against polymorphic, highly packed, or entirely novel malware variants). Security analysts need a way to detect obfuscated malware purely by looking at its underlying structural DNA.

## 🚀 The ByteVision Approach
**ByteVision** utilizes an incredibly fascinating technique in cybersecurity: converting raw, unexecuted binary files (`.exe`, `.dll`) entirely into 2D Grayscale matrices (images). Because malware families often share code structures and payload injectors at the bytecode level, visual patterns emerge in the grayscale images. We then train a heavyweight PyTorch Convolutional Neural Network (CNN) to "look" at the malware and instantly categorize it into its correct family—without ever executing a single line of malicious code.

## 🧠 Core Engineering Workflow
1. **Byte Ingestion**: A raw malicious binary is loaded into memory via Python.
2. **Spatial Reshaping**: `NumPy` pads the hex data mathematically and shapes it into a calculated 256-width square matrix.
3. **Grayscale Encoding**: `Pillow` (PIL) maps the bytecode values (0-255) as visual luminesce, saving an image pattern.
4. **PyTorch Tensor Inference**: The custom `MalwareCNN` class passes the image tensor through two massive convolutional pooling layers, mapping the visual structure directly to a classified malware family (e.g., *Adialer*, *Fakerean*, *Allaple*).

## 💻 Technical Stack
* **Language**: Python 3.10+
* **Machine Learning**: PyTorch (`torch`, `torch.nn`)
* **Matrix Operations**: NumPy
* **Data Processing**: Pillow (Python Imaging Library)

## 🛣️ Development Roadmap
- [x] Configure Project Directory and Virtual Envs
- [x] Script the byte-to-matrix padding mathematics (`converter.py`)
- [x] Architect the PyTorch Feed-Forward Pipeline (`train.py`)
- [ ] Hook the PyTorch Dataloader into the massive *Malimg* Dataset
- [ ] Train over 50 epochs and utilize a Confusion Matrix to track categorical accuracy
