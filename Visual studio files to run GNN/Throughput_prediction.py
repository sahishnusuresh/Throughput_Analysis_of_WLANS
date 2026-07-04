import argparse
from contextlib import nullcontext
import os

from pathlib import Path

import numpy as np
import pandas as pd


import torch
import torch.nn.functional as F

from torch_geometric.data import DataLoader

from dataset import CAPW19
from model import MetaNet
from model import GAT
from model import GCN
from evaluation import access_point_throughputs
import torch.nn.functional as F



########################################################################################################################
# Weights-and-Biases logging.
########################################################################################################################

#import #wandb
#wandb.init(project="new_dataset")

########################################################################################################################
# Command line arguments.
########################################################################################################################

parser = argparse.ArgumentParser(description='Pre-process and split the raw graphs dataset.')

parser.add_argument('--epochs', default=1000, type=int, help='Number of training epochs.')
parser.add_argument('--batch-size', default=32, type=int, help='Batch size.')
parser.add_argument('--learning-rate', default=0.001, type=float, help='Learning rate.')
parser.add_argument('--weight-decay', default=5e-4, type=float, help='Weight decay.')
parser.add_argument('--log-interval', default=100, type=int, help='Logging interval.')
parser.add_argument('--checkpoint-interval', default=100, type=int, help='Checkpoint interval.')
parser.add_argument('--checkpoint-dir', default='checkpoints', help='Checkpoint directory.')

args = parser.parse_args()

device = torch.device('cpu')
print(f'Using device: {device}')

dataset_test = CAPW19('./datasets/CAPW19/', split='test')

# Dataset loaders.
test_loader = DataLoader(dataset_test, batch_size=1)

num_node_features = dataset_test[0].x.shape[1]
num_edge_features = dataset_test[0].edge_attr.shape[1]
num_hidden = 256


def make_predictions(model_loc, predictions_loc, dataset):
    #network config
    num_node_features = dataset_test[0].x.shape[1]
    
    #initialize model
    model = MetaNet(num_node_features,num_edge_features,num_hidden).to(device)
    
    #initialize optimizer
    optimizer = torch.optim.Adam(model.parameters(), lr=args.learning_rate, weight_decay=args.weight_decay)
    
    #load model
    checkpoint = torch.load(model_loc)
    model.load_state_dict(checkpoint['model_state_dict'])
    optimizer.load_state_dict(checkpoint['optimizer_state_dict'])
    epoch=checkpoint['epoch']
    loss = checkpoint['loss']
    
    #make predictions
    
    #monitor perdictions
    
    losses = []
    rmse= []
    
    #validation(1)
    model.eval()
    for batch in dataset:
        batch = batch.to(device)
        
        #calculate validation losses over all devices
        
        with torch.no_grad():
            out = model(batch)
            
        preds_ap_sta = out.detach().numpy()
        
        #calculate validation losses over stations only
        
        with torch.no_grad():
            out = model(batch)
        
        #extract sta pred and corresponding ap labels
        station_predictions = out[batch.y_mask]
        station_labels = batch.node_ap[batch.y_mask]
        
        #aggregate sta pred per ap and update model preds
        ap_predictions = access_point_throughputs(station_predictions, station_labels).to(device)
        out[~batch.y_mask] = ap_predictions  
        
        preds_sta = out.detach().numpy()
        
        deployment = batch.deployment.detach().numpy()[0]
        scenario = batch.scenario[0]
        
        predict_loc = os.path.join(predictions_loc, scenario)
        os.makedirs(predict_loc, exist_ok=True)
        predict_fn = 'throughput_{}.csv'.format(deployment)
        predict_loc= os.path.join(predict_loc, predict_fn)
        df= pd.DataFrame(data=preds_sta, columns=['thr_pred'])
        df.to_csv(predict_loc, index=False)
    return

loc = r"C:\Capstone\new_predictions\\"
path2=r"C:\Users\punit\source\repos\APRS\Throughput prediction\dense_new_split256_model.pt"
make_predictions(path2,loc,test_loader)

