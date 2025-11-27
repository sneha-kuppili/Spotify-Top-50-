"""
This module has reusable plotting functions to analyze Spotify track data.
"""

import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd


def plot_feature_by_genre(df, feature, track_col='track_name', genre_col='main_genre', 
                          genre_colors=None, figsize=(14, 6)):
    
    if genre_colors is None:
        unique_genres = df[genre_col].unique()
        colors_palette = sns.color_palette("husl", len(unique_genres))
        genre_colors = dict(zip(unique_genres, colors_palette))
    
    
    colors = df[genre_col].map(genre_colors)
    
    
    fig, ax = plt.subplots(figsize=figsize)
    ax.scatter(range(len(df)), df[feature], c=colors, s=80, alpha=0.7)
    
    # Set labels and title
    ax.set_xticks(range(len(df)))
    ax.set_xticklabels(df[track_col], rotation=45, ha='right')
    ax.set_ylabel(feature.capitalize())
    ax.set_xlabel("Track Name")
    ax.set_title(f"{feature.capitalize()} of Tracks by Genre")
    
    
    handles = [plt.Line2D([0], [0], marker='o', linestyle='', 
                         color=genre_colors[g], label=g, markersize=8) 
               for g in genre_colors]
    ax.legend(handles=handles, title="Genre")
    
    plt.tight_layout()
    
    return fig, ax



## Helped utilized github copilot in order to modularize the code and make the jupyter notebook cleaner. Had some bugs with importing it to the EDA checkpoint notebook, so asked Github copilot how to add a python module to my notebook. 