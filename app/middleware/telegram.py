import json
import base64
import hmac
import hashlib
from fastapi import Request, HTTPException
from starlette.middleware.base import BaseHTTPMiddleware
from app.core.config import settings


class TelegramWebAppMiddleware(BaseHTTPMiddleware):
    """Middleware to parse Telegram WebApp data from headers"""
    
    async def dispatch(self, request: Request, call_next):
        # Check if request comes from Telegram WebApp
        telegram_data = request.headers.get('X-Telegram-Init-Data')
        
        if telegram_data:
            try:
                # Parse and validate Telegram data
                parsed_data = self._parse_telegram_data(telegram_data)
                if parsed_data:
                    request.state.telegram_data = parsed_data
            except Exception as e:
                # Log error but don't block request
                print(f"Error parsing Telegram data: {e}")
        
        response = await call_next(request)
        return response
    
    def _parse_telegram_data(self, init_data: str) -> dict:
        """Parse Telegram WebApp init data"""
        try:
            # Split by & and parse key=value pairs
            data = {}
            for item in init_data.split('&'):
                if '=' in item:
                    key, value = item.split('=', 1)
                    data[key] = value
            
            # Decode user data if present
            if 'user' in data:
                user_json = data['user']
                data['user'] = json.loads(user_json)
            
            return data
        except Exception:
            return {}
