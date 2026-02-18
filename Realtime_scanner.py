import yfinance as yf
import pandas as pd
from datetime import datetime

# 1. उन स्टॉक्स की लिस्ट जिन्हें आप ट्रैक करना चाहते हैं
tickers = ['RELIANCE.NS', 'TCS.NS', 'INFY.NS', 'HDFCBANK.NS', 'ICICIBANK.NS', 'TATAMOTORS.NS']

def get_market_status():
    results = []
    
    for symbol in tickers:
        # progress=False डालने से वो अजीब दिखने वाली लाइनें नहीं आएँगी
        data = yf.download(symbol, period='2d', interval='1d', progress=False)
        
        if not data.empty and len(data) >= 2:
            # लेटेस्ट डेटा निकालना (Last 2 days)
            # .item() का उपयोग किया है ताकि सिर्फ वैल्यू आए, फालतू का टेक्स्ट नहीं
            prev_close = data['Close'].iloc[0].item()
            current_price = data['Close'].iloc[-1].item()
            
            percent_change = ((current_price - prev_close) / prev_close) * 100
            
            # स्टेटस तय करना
            status = "🟢 NORMAL"
            if percent_change <= -5:
                status = "🛑 MAJOR CRASH"
            elif percent_change <= -3:
                status = "⚠️ CRASH ALERT"
            elif percent_change > 2:
                status = "🚀 BULLISH"

            results.append({
                'Stock': symbol,
                'Price (INR)': round(current_price, 2),
                'Change %': round(percent_change, 2),
                'Status': status
            })

  #change data table 
    df = pd.DataFrame(results)
    return df

# कोड चलाएं और टेबल देखें
print(f"Market Scan Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
report = get_market_status()

# for Colab understandable repo 
report
