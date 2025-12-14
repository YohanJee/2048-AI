import matplotlib.pyplot as plt

sahc_max_tiles = [512, 256, 128, 512, 256, 256, 256, 512, 256, 128, 128, 128, 512, 512, 256, 512, 512, 256, 512, 512]

mcts_max_tiles = [1024, 512, 512, 256, 1024, 256, 512, 256, 512, 512, 256, 1024, 512, 512, 1024, 256, 512, 512, 512, 256]

plt.figure(figsize=(8,6))

plt.boxplot([sahc_max_tiles, mcts_max_tiles], labels=['SAHC', 'MCTS'])
plt.ylabel('Maximum Tile')
plt.title('Distribution of Maximum Tiles Over 20 Runs')
plt.grid(axis='y', linestyle='--', alpha=0.7)

plt.savefig('max_tile_distribution.png', dpi=300)
plt.show()