# Throughput Analysis of WLANs using Graph Neural Networks

Predicting WLAN (Wireless Local Area Network) throughput using Graph Neural Networks trained on data from [Komondor](https://github.com/wn-upf/Komondor), an open-source wireless network simulator. Networks are modeled as graphs of Access Points (APs) and Stations (STAs), and a MetaLayer-based GNN is trained to predict per-node throughput across dense deployments.

Network performance varies significantly depending on router configurations, network topologies, and interference patterns. This project explores how GNNs can capture these relationships to deliver fast, accurate throughput predictions without running full simulations.

## Results

- **72% accuracy** on throughput prediction across dense deployments (up to 14 APs)
- Dataset of **100+ Komondor simulations** capturing airtime, RSSI, SINR, interference patterns, and node interactions — approximately 3× larger than prior datasets
- Significantly faster predictions than running full Komondor simulations

## Project Structure

```
├── Visual studio files to run GNN/
│   ├── model.py                  # GNN architectures (MetaNet, GCN, GAT)
│   ├── dataset.py                # PyTorch Geometric dataset loader
│   ├── train_model.py            # Training loop with checkpointing
│   ├── Throughput_prediction.py  # Load saved model and predict throughput
│   └── evaluation.py             # RMSE scoring utilities
├── neelan's team generated dataset/   # Train/test CSVs + Komondor outputs
├── nidi's team generated dataset/     # Train/test CSVs + Komondor outputs
├── komondor throughput values for previous dataset AP 14/
├── input file for running netbeans.csv
├── python file to add z axis.py
├── python file to calculate MAPE and accuracy.py
├── matlab file to calculate MAE and RMSE.m
└── Procedure.txt                 # Step-by-step pipeline guide
```

## Pipeline

1. Define parameter limits (x, y, z, number of BSS) in `input file for running netbeans.csv`
2. Run NetBeans to generate deployment CSVs
3. Run `python file to add z axis.py` to add the Z-axis column to each CSV
4. Feed the complete input dataset to Komondor for simulation
5. Place outputs into `train/`, `test/`, and `valid/` subfolders
6. Train the GNN:
   ```bash
   python train_model.py --epochs 500 --batch-size 32 --learning-rate 0.001
   ```
7. Predict throughput on test data:
   ```bash
   python Throughput_prediction.py
   ```
8. Evaluate with `matlab file to calculate MAE and RMSE.m` and `python file to calculate MAPE and accuracy.py`

## Model Architecture

The primary model is a **MetaLayer-based GNN** (`MetaNet` in `model.py`) using PyTorch Geometric:

- **EdgeModel**: MLP over concatenated source node, destination node, and edge features
- **NodeModel**: Two-stage MLP with scatter-mean aggregation over incoming edge features
- **Two MetaLayer passes**: input layer → ReLU → output layer → per-node throughput prediction

Additional architectures included for comparison: GCN (Graph Convolutional Network) and GAT (Graph Attention Network).

## Graph Representation

Each WLAN deployment is represented as a graph where:

- **Nodes**: Access Points and Stations with features — 3D coordinates, AP/STA role, channel bonding config, RSSI, SINR, airtime, node interactions
- **Edges**: Inter-node connections with features — Euclidean distance, RSSI, interference patterns

## Dependencies

```
torch
torch-geometric
torch-scatter
numpy
scikit-learn
pandas
```

Install with:
```bash
pip install torch torch-geometric torch-scatter numpy scikit-learn pandas
```

## About

Undergraduate capstone project at PES University, Bangalore (Aug 2022 – Jan 2023).
