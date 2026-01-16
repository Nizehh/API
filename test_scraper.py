from scrapers.amazon import AmazonScraper

scraper = AmazonScraper()

url = "https://www.amazon.com.br/Monitor-LG-UltraGear-DisplayPort-FreeSyncTM/dp/B0D8DPT7ZY/ref=pd_ci_mcx_mh_mcx_views_2_image?pd_rd_w=ol3d2&content-id=amzn1.sym.a320eae0-51a8-4a52-97b2-1acbb47e29c8%3Aamzn1.symc.c3d5766d-b606-46b8-ab07-1d9d1da0638a&pf_rd_p=a320eae0-51a8-4a52-97b2-1acbb47e29c8&pf_rd_r=ES0XRTC04RRQ1QGN28KW&pd_rd_wg=0M0B8&pd_rd_r=bb92090e-22d5-4a62-96a1-08e0ffed3324&pd_rd_i=B0D8DPT7ZY"  # EXEMPLO REAL

data = scraper.scrape(url)
print(data)
