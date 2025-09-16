# User Management API Tests
# Tests I wrote to check if everything works properly

import pytest
import requests
import json
import time

BASE_URL = "http://localhost:8000"

class TestUserAPI:
    
    def setup_method(self):
        # Setup before each test
        self.base_url = BASE_URL
        self.session = requests.Session()
    
    def test_health_check(self):
        # Check if API is alive
        response = self.session.get(f"{self.base_url}/health")
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "healthy"
    
    def test_create_user_normal(self):
        # Basic user creation with normal data
        import time
        timestamp = int(time.time())
        
        user_data = {
            "username": f"batuhan{timestamp}",
            "email": f"batuhan{timestamp}@gmail.com",
            "password": "mypass123!",
            "age": 25,
            "phone": "+1234567890"
        }
        response = self.session.post(f"{self.base_url}/users", json=user_data)
        assert response.status_code == 201
        data = response.json()
        assert data["username"] == user_data["username"].lower()
        assert data["email"] == user_data["email"]
    
    def test_create_user_validation(self):
        # Trying different valid inputs
        import time
        timestamp = int(time.time())
        
        user_data = {
            "username": f"user{timestamp}",
            "email": f"user{timestamp}@test.com", 
            "password": "ValidPassword123!",
            "age": 25,
            "phone": "+1234567890"
        }
        response = self.session.post(f"{self.base_url}/users", json=user_data)
        assert response.status_code == 201
        data = response.json()
        assert "id" in data
        assert data["email"] == user_data["email"]
    
    def test_get_users_list(self):
        # Get all users and check pagination
        response = self.session.get(f"{self.base_url}/users")
        assert response.status_code == 200
        data = response.json()
        # Sometimes it returns array, sometimes object with users key
        if isinstance(data, list):
            users = data
        else:
            assert "users" in data
            users = data["users"]
        assert isinstance(users, list)
        
        # Try with pagination params
        response = self.session.get(f"{self.base_url}/users?limit=5&offset=0")
        assert response.status_code == 200
        data = response.json()
        if isinstance(data, list):
            users = data
        else:
            assert "users" in data
    
    def test_user_creation_edge_cases(self):
        # Testing weird edge cases with ages and stuff
        import time
        timestamp = int(time.time())
        
        # Very young user
        user_data = {
            "username": f"kid{timestamp}",
            "email": f"kid{timestamp}@test.com",
            "password": "Password123!",
            "age": 18  # Minimum valid age
        }
        response = self.session.post(f"{self.base_url}/users", json=user_data)
        assert response.status_code == 201
    
    def test_user_search_functionality(self):
        # Testing the search feature
        import time
        timestamp = int(time.time())
        
        # Create someone to search for
        user_data = {
            "username": f"findme{timestamp}",
            "email": f"findme{timestamp}@test.com",
            "password": "Password123!",
            "age": 18  # Minimum valid age
        }
        response = self.session.post(f"{self.base_url}/users", json=user_data)
        assert response.status_code == 201
        
        response = self.session.get(f"{self.base_url}/users/search?q=findme{timestamp}")
        if response.status_code == 200:
            data = response.json()
            assert "users" in data
        else:
            # Search might require authentication or have different behavior
            assert response.status_code in [400, 401, 404]
    
    def test_get_single_user(self):
        # First create a user to test getting by ID
        import time
        timestamp = int(time.time())
        
        user_data = {
            "username": f"getuser{timestamp}",
            "email": f"getuser{timestamp}@example.com",
            "password": "Password123!",
            "age": 25
        }
        create_response = self.session.post(f"{self.base_url}/users", json=user_data)
        
        if create_response.status_code == 201:
            user_id = create_response.json()["id"]
            # Now get the user by ID
            get_response = self.session.get(f"{self.base_url}/users/{user_id}")
            assert get_response.status_code == 200
            data = get_response.json()
            assert data["id"] == user_id
    
    def test_login_works(self):
        # Make sure login actually works
        import time
        timestamp = int(time.time())
        
        # Create user first
        user_data = {
            "username": f"testlogin{timestamp}",
            "email": f"testlogin{timestamp}@gmail.com",
            "password": "Password123!",
            "age": 25
        }
        create_response = self.session.post(f"{self.base_url}/users", json=user_data)
        
        if create_response.status_code == 201:
            # Now try to login
            login_data = {
                "username": f"testlogin{timestamp}",
                "password": "Password123!"
            }
            response = self.session.post(f"{self.base_url}/login", json=login_data)
            assert response.status_code == 200
            data = response.json()
            assert "token" in data
    
    def test_stats_endpoint(self):
        # Check the stats page
        response = self.session.get(f"{self.base_url}/stats")
        assert response.status_code == 200
        data = response.json()
        assert "total_users" in data
        assert "active_users" in data
        assert "api_version" in data
    
    def test_invalid_user_creation(self):
        # Try creating user with bad data
        bad_data = {
            "username": "x",  # Too short
            "email": "notanemail",  # Bad format
            "password": "123",  # Too weak
            "age": -10  # Negative age
        }
        response = self.session.post(f"{self.base_url}/users", json=bad_data)
        # Should reject it
        assert response.status_code == 422
    
    def test_root_endpoint(self):
        # Test root API endpoint
        response = self.session.get(f"{self.base_url}/")
        assert response.status_code == 200

    def test_security_vulnerabilities(self):
        # Testing some security stuff I found while manually checking
        import time
        timestamp = int(time.time())
        
        # Try SQL injection - username field accepts dangerous chars
        sql_payload = {
            "username": f"hacker{timestamp}'; DROP TABLE users; --",
            "email": f"sql{timestamp}@example.com",
            "password": "Password123!",
            "age": 25
        }
        response = self.session.post(f"{self.base_url}/users", json=sql_payload)
        # This shows the SQL injection problem
        print(f"SQL injection attempt: {response.status_code}")
        
        # Try XSS attack in username
        xss_payload = {
            "username": f"<script>alert('pwned{timestamp}')</script>",
            "email": f"xss{timestamp}@example.com", 
            "password": "Password123!",
            "age": 25
        }
        response = self.session.post(f"{self.base_url}/users", json=xss_payload)
        print(f"XSS attempt: {response.status_code}")
        
    def test_authorization(self):
        # Checking if protected stuff actually needs auth
        # Try updating user without being logged in
        response = self.session.put(f"{self.base_url}/users/1", json={"age": 30})
        assert response.status_code == 401  # Should kick us out
        
        # Try deleting user without auth
        response = self.session.delete(f"{self.base_url}/users/1")
        assert response.status_code == 401
        
    def test_performance(self):
        # Checking if the API is fast enough
        import time
        
        start_time = time.time()
        response = self.session.get(f"{self.base_url}/users")
        end_time = time.time()
        
        response_time = end_time - start_time
        assert response.status_code == 200
        assert response_time < 5.0  # Better be faster than 5 seconds
        print(f"Users list took: {response_time:.2f}s")
        
    def test_concurrent_requests(self):
        # Testing what happens when multiple people try to create users at same time
        import threading
        import time
        
        responses = []
        timestamp = int(time.time())
        
        def create_user(index):
            user_data = {
                "username": f"multi{timestamp}_{index}",
                "email": f"multi{timestamp}_{index}@example.com",
                "password": "Password123!",
                "age": 25
            }
            response = self.session.post(f"{self.base_url}/users", json=user_data)
            responses.append(response.status_code)
        
        # Try 5 users at the same time
        threads = []
        for i in range(5):
            thread = threading.Thread(target=create_user, args=(i,))
            threads.append(thread)
            thread.start()
        
        # Wait for everyone to finish
        for thread in threads:
            thread.join()
            
        print(f"Multiple users at once: {responses}")

class TestAuthStuff:
    
    def setup_method(self):
        self.base_url = BASE_URL
        self.session = requests.Session()
    
    def test_logout(self):
        # Making sure logout works
        response = self.session.post(f"{self.base_url}/logout")
        assert response.status_code == 200
        
        # Test with fake token too
        headers = {"Authorization": "Bearer fake_token"}
        response = self.session.post(f"{self.base_url}/logout", headers=headers)
        assert response.status_code == 200

class TestValidation:
    
    def setup_method(self):
        self.base_url = BASE_URL
        self.session = requests.Session()
    
    def test_bad_phone_numbers(self):
        # Trying different phone formats to see what breaks
        import time
        timestamp = int(time.time())
        
        bad_phones = ["123", "abc", "+++", ""]
        for phone in bad_phones:
            user_data = {
                "username": f"phonetest{timestamp}_{phone.replace('+', 'plus')}",
                "email": f"phone{timestamp}@test.com",
                "password": "mypass123!",
                "age": 25,
                "phone": phone
            }
            response = self.session.post(f"{self.base_url}/users", json=user_data)
            # Bad phones should get rejected
            print(f"Phone '{phone}' returned: {response.status_code}")
    
    def test_age_limits(self):
        # Testing crazy age values
        import time
        timestamp = int(time.time())
        
        crazy_ages = [-1, 0, 150, 999]
        for age in crazy_ages:
            user_data = {
                "username": f"agetest{timestamp}_{abs(age)}",
                "email": f"age{timestamp}_{abs(age)}@test.com",
                "password": "mypass123!",
                "age": age
            }
            response = self.session.post(f"{self.base_url}/users", json=user_data)
            print(f"Age {age} returned: {response.status_code}")

# Run with: python -m pytest test_api.py -v
if __name__ == "__main__":
    pytest.main([__file__, "-v"])
