from bing_image_downloader import downloader

topics = [
    "Cristiano Ronaldo",
    "Natalie Dormer",
]

for t in topics:
    downloader.download(t, limit=30, output_dir="~/wallpapers", adult_filter_off=True, force_replace=False, timeout=60)
