# Auth Refresh Token Fix - "Invalid Refresh Token" Error

## Problem
After login, attempting to use the refresh token resulted in:
- **401 Unauthorized** - "Invalid refresh token"  
- Access token was also failing with **401 Unauthorized**
- Frontend axios interceptor couldn't refresh expired tokens

## Root Cause
**JWT "sub" (subject) claim must be a string**, per JWT RFC standards.

The code was creating tokens with integer user IDs:
```python
access_token = create_access_token(data={"sub": user.id})  # user.id is int
```

When `python-jose` library tried to decode these tokens, it threw:
```
Subject must be a string.
```

This error was being caught by a generic exception handler and converted to "Invalid refresh token".

## Solution
Convert user IDs to strings when creating JWT tokens, and convert back to integers when reading them.

### Files Modified

#### 1. `backend/app/core/security.py`

**`create_access_token()` function:**
```python
def create_access_token(data: dict, expires_delta: Optional[timedelta] = None) -> str:
    """Create a JWT access token"""
    to_encode = data.copy()
    
    # Convert sub to string if it's an integer (JWT standard requires string)
    if "sub" in to_encode and isinstance(to_encode["sub"], int):
        to_encode["sub"] = str(to_encode["sub"])
    
    # ... rest of function
```

**`create_refresh_token()` function:**
```python
def create_refresh_token(data: dict) -> str:
    """Create a JWT refresh token"""
    to_encode = data.copy()
    
    # Convert sub to string if it's an integer (JWT standard requires string)
    if "sub" in to_encode and isinstance(to_encode["sub"], int):
        to_encode["sub"] = str(to_encode["sub"])
    
    # ... rest of function
```

**`get_current_user()` function:**
```python
try:
    payload = decode_token(token)
    user_id_str: str = payload.get("sub")
    token_type: str = payload.get("type")
    
    if user_id_str is None or token_type != "access":
        raise credentials_exception
    
    # Convert user_id from string to int
    user_id = int(user_id_str)
except (JWTError, ValueError):
    raise credentials_exception

user = db.query(User).filter(User.id == user_id).first()
```

#### 2. `backend/app/api/v1/endpoints/auth.py`

**`refresh_token()` endpoint:**
```python
user_id_str = payload.get("sub")
if user_id_str is None:
    raise HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Invalid token payload"
    )

# Convert user_id from string to int
user_id = int(user_id_str)
user = db.query(User).filter(User.id == user_id).first()
```

## Verification

### Test Results
✅ Login returns valid tokens  
✅ Access token authenticates successfully  
✅ Refresh token generates new tokens  
✅ New access token works  
✅ Frontend token refresh flow works  

### JWT Token Structure (After Fix)
```json
{
  "sub": "4",           // ✓ String (was: 4 integer)
  "exp": 1766482531,
  "type": "access"      // or "refresh"
}
```

## Impact
- **Login**: ✅ Working
- **Authentication**: ✅ Working  
- **Token Refresh**: ✅ Working
- **Frontend Auto-Refresh**: ✅ Working

## Testing
To test the complete authentication flow:
```bash
cd backend

# Test login
curl -X POST "http://localhost:8000/api/v1/auth/login" \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "username=user@example.com&password=yourpassword"

# Test with access token
curl -X GET "http://localhost:8000/api/v1/users/me" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"

# Test refresh token
curl -X POST "http://localhost:8000/api/v1/auth/refresh" \
  -H "Content-Type: application/json" \
  -d '{"refresh_token":"YOUR_REFRESH_TOKEN"}'
```

## Related Issues Fixed
1. Registration 500 error (see `BUGFIX_SUMMARY.md`)
2. Database migrations missing
3. Bcrypt compatibility issue
4. SQLAlchemy model loading

## References
- JWT RFC 7519: https://datatracker.ietf.org/doc/html/rfc7519#section-4.1.2
- python-jose documentation: https://python-jose.readthedocs.io/
