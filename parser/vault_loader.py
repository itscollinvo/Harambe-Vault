from pathlib import Path

# ok so this is my vault saved on my filesystem
vault = Path("C:/Users/colli/OneDrive/Documents/Obsidian Vault")

# I should find a way to obtain each .md file in each sub directory. 

md_files = list(vault.rglob('*.md'))

for file in md_files:
    print(file)

print(f"\nTotal md files found: {len(md_files)}")



