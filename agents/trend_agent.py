from pytrends.request import TrendReq

def get_trending_topic():
    pytrends = TrendReq()
    trends = pytrends.trending_searches()

    topic = trends.iloc[0][0]

    return topic