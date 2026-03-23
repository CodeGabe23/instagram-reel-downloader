# pip install instaloader
import instaloader
import sys

def download_reel(url: str):
    L = instaloader.Instaloader(
        download_pictures=False,
        download_videos=True,
        download_video_thumbnails=False,
        save_metadata=False,
        post_metadata_txt_pattern=""
    )

    shortcode = url.rstrip("/").split("/")[-1]
    post = instaloader.Post.from_shortcode(L.context, shortcode)

    # Download to current directory (relative path)
    L.download_post(post, target="reels")

if __name__ == "__main__":
    while True:
        url = input("Enter Instagram Reels URL: ").strip()
        if not url:
            sys.exit("No URL provided.")
        download_reel(url)
        print("Download complete.")
