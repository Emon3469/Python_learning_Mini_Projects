import time
from plyer import notification
from topnews import topStories

def main():
    try:
        newsitems = topStories()
        
        if not newsitems:
            print("No news items found.")
            return
            
        print(f"Found {len(newsitems)} news items. Starting notifications...")
        
        for i, newsitem in enumerate(newsitems, 1):
            print(f"Showing notification {i}/{len(newsitems)}: {newsitem.get('title', 'No title')}")
            
            notification.notify(
                title=newsitem.get('title', 'News Update'),
                message=newsitem.get('description', 'No description available'),
                app_name="News Notifier",
                timeout=10
            )
            
            if i < len(newsitems):  # Don't sleep after the last notification
                time.sleep(15)
                
        print("All notifications sent successfully!")
        
    except KeyboardInterrupt:
        print("\nNotification service stopped by user.")
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    main()
    