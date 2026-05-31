from config import(
    RAPIDAPI_KEY,
    RAPIDAPI_HOST,
    AI_MODEL,
    RAPIDAPI_BASE_URL
)
import requests
import json



def get_ai_response(user_message: str) -> str:
    try:
        payload = {
            "model": AI_MODEL,
            "messages": [
                {
                    "role": "user",
                    "content": user_message
                }
            ]
        }
        headers = {
            "x-rapidapi-key": RAPIDAPI_KEY,
            "x-rapidapi-host": RAPIDAPI_HOST,
            "Content-Type": "application/json"
        }
        
        response = requests.post(RAPIDAPI_BASE_URL, json=payload, headers=headers,timeout=(10,30))
        
        # بررسی کد وضعیت
        if response.status_code == 200:
            try:
                data = response.json()
                # استخراج answer
                return data["choices"][0]["message"]["content"]
            except (KeyError,json.JSONDecodeError):
                return "پاسخ غیرمنتظره از سرور..."
        elif response.status_code == 401:
            return "کلید API معتبر نیست..."
        elif response.status_code == 429:
            return "تعداد درخواست زیاد..."
        elif response.status_code >= 500:
            return "سرور موقتاً در دسترس نیست..."
        elif response.status_code == 451:
            return "⚠️ سرویس هوش مصنوعی به دلیل محدودیت‌های جغرافیایی در دسترس نیست. لطفاً از فیلترشکن استفاده کنید."
        else:
            # سایر خطاهای ۴۰۰ یا غیرمنتظره
            return f"خطای سرور (کد {response.status_code})..."
            
    except requests.exceptions.Timeout:
        return "زمان اتصال تمام شد..."
    except requests.exceptions.ConnectionError:
        return "خطا در اتصال به سرور..."
    except requests.exceptions.RequestException:
        return "خطای شبکه..."
    except Exception:
        return "یک خطای ناشناخته رخ داد..."
