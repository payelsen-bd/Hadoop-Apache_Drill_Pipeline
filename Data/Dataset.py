import os 
import sys 
import math 

import cv2 

import numpy as np 
import pandas as pd 

import torch 
import torch.utils.data as data 


class BleedingDataset(data.Dataset):
    def __init__(self, train=True, filename='train_images.csv', train_augmen=None):
        super().__init__()

        self.train = train 
        self.filename = filename 
        self.train_aug = train_augmen 

        self.images = pd.read_csv(self.filename)
        self.images.columns = ['No', 'imageName'] 
        self.images = self.images['imageName'].to_list() 

    def __len__(self):
        return len(self.images) 
    
    def PreprocessImage(self, image):
        image = np.float32(image) / 255.0
        return image
                              
    def __getitem__(self, index):
        imageName = self.images[index] 
        labelName = imageName.replace('Images', 'annotations').replace('img', 'ann')
        image = cv2.imread(imageName, cv2.IMREAD_UNCHANGED)[:,:,::-1] 
        mask  = np.uint8(cv2.imread(labelName, 0)/255.0)
        #print(mask.shape, mask.max(), image.shape)

        if self.train_aug:
            aug = self.train_aug(image=image, mask=mask)
            image = aug['image']
            mask = aug['mask']
        else: 
            image = image 
            mask  = mask 

        image = self.PreprocessImage(image)
        image = image.transpose(2, 0, 1) 
        mask  = np.expand_dims(mask, axis=0) 
        image = torch.from_numpy(image).float() 
        mask  = torch.from_numpy(mask).long() 
        return image, mask 




if __name__ == '__main__':
    os.system('cls' if os.name == 'nt' else 'clear') 

    dataset = BleedingDataset() 
    image, mask = dataset[20] 
    print(torch.unique(mask))
    #print(image.max(), image.min(), mask.max(), mask.min(), image.shape, mask.shape, type(mask), type(image))

    image = image.numpy() 
    image = np.uint8(255.0*image.transpose(1, 2, 0)) 
    mask  = mask.numpy() 
    mask  =  np.uint8(255.0*mask.squeeze(0)) 

    cv2.imshow('image', image[:,:,::-1]) 
    cv2.imshow('mask', mask) 
    cv2.waitKey(0) 
    cv2.destroyAllWindows() 

