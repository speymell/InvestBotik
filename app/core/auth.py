from fastapi import Request, HTTPException, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.core.database import get_db
from app.models.user import User
from typing import Optional


async def get_current_user(
    request: Request,
    db: AsyncSession = Depends(get_db)
) -> Optional[User]:
    """Get current user from Telegram WebApp data or session"""
    
    # Try to get user from Telegram WebApp data
    telegram_data = getattr(request.state, 'telegram_data', None)
    if telegram_data and 'user' in telegram_data:
        telegram_user = telegram_data['user']
        telegram_id = telegram_user.get('id')
        
        if telegram_id:
            # Find or create user
            result = await db.execute(
                select(User).where(User.telegram_id == telegram_id)
            )
            user = result.scalar_one_or_none()
            
            if not user:
                # Create new user
                user = User(
                    telegram_id=telegram_id,
                    username=telegram_user.get('username'),
                    first_name=telegram_user.get('first_name'),
                    last_name=telegram_user.get('last_name')
                )
                db.add(user)
                await db.commit()
                await db.refresh(user)
            
            return user
    
    # Try to get user from session (for non-Telegram access)
    user_id = request.session.get('user_id')
    if user_id:
        result = await db.execute(select(User).where(User.id == user_id))
        return result.scalar_one_or_none()
    
    return None


async def require_auth(
    current_user: Optional[User] = Depends(get_current_user)
) -> User:
    """Require authenticated user"""
    if not current_user:
        raise HTTPException(status_code=401, detail="Authentication required")
    return current_user
