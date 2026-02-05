"""
Test script for AUTH feature.

This script tests:
1. User registration
2. User login
3. Get current user (protected route)
4. Update user profile

Run with: python3 backend/tests/test_auth.py
"""

import requests
import sys
from datetime import datetime

# Configuration
BASE_URL = "http://localhost:8001"
TEST_EMAIL = f"test_{datetime.now().strftime('%Y%m%d%H%M%S')}@example.com"
TEST_USERNAME = f"testuser_{datetime.now().strftime('%H%M%S')}"
TEST_PASSWORD = "testpassword123"

# Colors for terminal output
GREEN = "\033[92m"
RED = "\033[91m"
YELLOW = "\033[93m"
RESET = "\033[0m"
BOLD = "\033[1m"


def log_success(message):
    print(f"{GREEN}✓ {message}{RESET}")


def log_error(message):
    print(f"{RED}✗ {message}{RESET}")


def log_info(message):
    print(f"{YELLOW}→ {message}{RESET}")


def log_header(message):
    print(f"\n{BOLD}{'='*50}")
    print(f"  {message}")
    print(f"{'='*50}{RESET}\n")


def test_health_check():
    """Test that the API is running."""
    log_header("Test 0: Health Check")
    try:
        response = requests.get(f"{BASE_URL}/health")
        if response.status_code == 200:
            log_success(f"API is healthy: {response.json()}")
            return True
        else:
            log_error(f"Health check failed: {response.status_code}")
            return False
    except requests.exceptions.ConnectionError:
        log_error(f"Cannot connect to API at {BASE_URL}")
        log_info("Make sure the backend is running: python3 -m uvicorn backend.api.main:app --port 8001")
        return False


def test_register():
    """Test user registration."""
    log_header("Test 1: User Registration")
    log_info(f"Registering user: {TEST_EMAIL} / {TEST_USERNAME}")
    
    response = requests.post(
        f"{BASE_URL}/api/auth/register",
        json={
            "email": TEST_EMAIL,
            "username": TEST_USERNAME,
            "password": TEST_PASSWORD
        }
    )
    
    if response.status_code == 201:
        data = response.json()
        if "access_token" in data:
            log_success(f"Registration successful!")
            log_success(f"Token received: {data['access_token'][:50]}...")
            return data["access_token"]
        else:
            log_error(f"No access_token in response: {data}")
            return None
    else:
        log_error(f"Registration failed: {response.status_code}")
        log_error(f"Response: {response.json()}")
        return None


def test_register_duplicate_email(token):
    """Test that duplicate email registration fails."""
    log_header("Test 2: Duplicate Email Registration (should fail)")
    log_info(f"Attempting to register with same email: {TEST_EMAIL}")
    
    response = requests.post(
        f"{BASE_URL}/api/auth/register",
        json={
            "email": TEST_EMAIL,
            "username": "different_username",
            "password": TEST_PASSWORD
        }
    )
    
    if response.status_code == 400:
        log_success(f"Correctly rejected duplicate email: {response.json()['detail']}")
        return True
    else:
        log_error(f"Should have rejected duplicate email: {response.status_code}")
        return False


def test_login():
    """Test user login."""
    log_header("Test 3: User Login")
    log_info(f"Logging in as: {TEST_EMAIL}")
    
    response = requests.post(
        f"{BASE_URL}/api/auth/login",
        json={
            "email": TEST_EMAIL,
            "password": TEST_PASSWORD
        }
    )
    
    if response.status_code == 200:
        data = response.json()
        if "access_token" in data:
            log_success(f"Login successful!")
            log_success(f"Token received: {data['access_token'][:50]}...")
            return data["access_token"]
        else:
            log_error(f"No access_token in response: {data}")
            return None
    else:
        log_error(f"Login failed: {response.status_code}")
        log_error(f"Response: {response.json()}")
        return None


def test_login_wrong_password():
    """Test login with wrong password."""
    log_header("Test 4: Login with Wrong Password (should fail)")
    log_info(f"Attempting login with wrong password")
    
    response = requests.post(
        f"{BASE_URL}/api/auth/login",
        json={
            "email": TEST_EMAIL,
            "password": "wrongpassword"
        }
    )
    
    if response.status_code == 401:
        log_success(f"Correctly rejected wrong password: {response.json()['detail']}")
        return True
    else:
        log_error(f"Should have rejected wrong password: {response.status_code}")
        return False


def test_get_me(token):
    """Test getting current user profile."""
    log_header("Test 5: Get Current User Profile")
    log_info("Fetching user profile with token")
    
    response = requests.get(
        f"{BASE_URL}/api/auth/me",
        headers={"Authorization": f"Bearer {token}"}
    )
    
    if response.status_code == 200:
        data = response.json()
        log_success(f"Profile retrieved successfully!")
        log_success(f"  - ID: {data['id']}")
        log_success(f"  - Email: {data['email']}")
        log_success(f"  - Username: {data['username']}")
        log_success(f"  - Chips: {data['chips_balance']}")
        
        # Verify initial chips balance
        if data['chips_balance'] == 10000:
            log_success(f"  - Initial chips balance correct (10,000)")
        else:
            log_error(f"  - Expected 10,000 chips, got {data['chips_balance']}")
            return False
        return True
    else:
        log_error(f"Failed to get profile: {response.status_code}")
        log_error(f"Response: {response.json()}")
        return False


def test_get_me_no_token():
    """Test accessing protected route without token."""
    log_header("Test 6: Access Protected Route Without Token (should fail)")
    log_info("Attempting to access /api/auth/me without token")
    
    response = requests.get(f"{BASE_URL}/api/auth/me")
    
    if response.status_code == 401:
        log_success(f"Correctly rejected unauthorized access")
        return True
    else:
        log_error(f"Should have rejected unauthorized access: {response.status_code}")
        return False


def test_update_profile(token):
    """Test updating user profile."""
    log_header("Test 7: Update User Profile")
    new_username = f"updated_{TEST_USERNAME}"
    log_info(f"Updating username to: {new_username}")
    
    response = requests.patch(
        f"{BASE_URL}/api/auth/me",
        headers={"Authorization": f"Bearer {token}"},
        json={"username": new_username}
    )
    
    if response.status_code == 200:
        data = response.json()
        if data['username'] == new_username:
            log_success(f"Profile updated successfully!")
            log_success(f"  - New username: {data['username']}")
            return True
        else:
            log_error(f"Username not updated: {data['username']}")
            return False
    else:
        log_error(f"Failed to update profile: {response.status_code}")
        log_error(f"Response: {response.json()}")
        return False


def main():
    print(f"\n{BOLD}{'#'*60}")
    print(f"#  AUTH FEATURE TEST SUITE")
    print(f"#  Testing: Registration, Login, Profile")
    print(f"{'#'*60}{RESET}\n")
    
    results = []
    
    # Test 0: Health check
    if not test_health_check():
        log_error("\nAPI is not running. Aborting tests.")
        sys.exit(1)
    results.append(("Health Check", True))
    
    # Test 1: Register
    token = test_register()
    results.append(("Registration", token is not None))
    
    if not token:
        log_error("\nRegistration failed. Aborting remaining tests.")
        sys.exit(1)
    
    # Test 2: Duplicate email
    results.append(("Duplicate Email Rejection", test_register_duplicate_email(token)))
    
    # Test 3: Login
    login_token = test_login()
    results.append(("Login", login_token is not None))
    
    # Test 4: Wrong password
    results.append(("Wrong Password Rejection", test_login_wrong_password()))
    
    # Test 5: Get profile
    results.append(("Get Profile", test_get_me(login_token or token)))
    
    # Test 6: No token
    results.append(("Unauthorized Access Rejection", test_get_me_no_token()))
    
    # Test 7: Update profile
    results.append(("Update Profile", test_update_profile(login_token or token)))
    
    # Summary
    log_header("TEST SUMMARY")
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    for name, result in results:
        if result:
            log_success(f"{name}")
        else:
            log_error(f"{name}")
    
    print(f"\n{BOLD}Results: {passed}/{total} tests passed{RESET}")
    
    if passed == total:
        print(f"\n{GREEN}{BOLD}✓ ALL TESTS PASSED!{RESET}\n")
        return 0
    else:
        print(f"\n{RED}{BOLD}✗ SOME TESTS FAILED{RESET}\n")
        return 1


if __name__ == "__main__":
    sys.exit(main())
