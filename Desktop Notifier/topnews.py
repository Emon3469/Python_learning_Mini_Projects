import requests
import xml.etree.ElementTree as ET

RSS_FEED_URL = "https://www.thedailystar.net/frontpage/rss.xml"

def loadRSS():
    '''
     utility function to load RSS feed
    '''
    try:
        resp = requests.get(RSS_FEED_URL, timeout=10)
        resp.raise_for_status()
        return resp.content
    except requests.RequestException as e:
        print(f"Error loading RSS feed: {e}")
        return None

def parseXML(rss):
    '''
    utility function to parse XML format rss feed
    '''
    if rss is None:
        return []
        
    try:
        root = ET.fromstring(rss)
        newsitems = []

        for item in root.findall('./channel/item'):
            news = {}

            for child in item:
                if child.tag == '{https://video.search.yahoo.com/mrss}':
                    news['media'] = child.attrib.get('url', '')
                else:
                    news[child.tag] = child.text if child.text else ''
            newsitems.append(news)

        return newsitems
    except ET.ParseError as e:
        print(f"Error parsing XML: {e}")
        return []

def topStories():
    '''
    main function to generate and return news items
    '''
    rss = loadRSS()
    newsitems = parseXML(rss)
    return newsitems