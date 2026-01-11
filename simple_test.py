#!/usr/bin/env python3
"""
Simple GitHub Authentication Test
"""

import requests
import getpass

def test_github_auth():
    print("🔍 GitHub Authentication Test")
    print("=" * 30)
    print()
    
    username = input("Enter your GitHub username: ")
    token = getpass.getpass("Enter your Personal Access Token: ")
    
    print("\nTesting authentication...")
    
    try:
        # Test GitHub API access
        headers = {
            'Authorization': f'token {token}',
            'Accept': 'application/vnd.github.v3+json'
        }
        
        response = requests.get('https://api.github.com/user', headers=headers)
        
        if response.status_code == 200:
            user_data = response.json()
            print(f"✅ Authentication successful!")
            print(f"👤 Logged in as: {user_data['login']}")
            print(f"📧 Email: {user_data.get('email', 'Not public')}")
            print(f"🔗 Profile: {user_data['html_url']}")
            
            # Test if repo exists
            repo_url = f"https://api.github.com/repos/{username}/karoun-mobile-assistant"
            repo_response = requests.get(repo_url, headers=headers)
            
            if repo_response.status_code == 200:
                print(f"✅ Repository exists: https://github.com/{username}/karoun-mobile-assistant")
            elif repo_response.status_code == 404:
                print(f"⚠️ Repository doesn't exist yet. You need to create it first:")
                print(f"   Go to: https://github.com/new")
                print(f"   Name: karoun-mobile-assistant")
            else:
                print(f"❓ Repository status unclear (HTTP {repo_response.status_code})")
            
            return True
            
        elif response.status_code == 401:
            print("❌ Authentication failed!")
            print("   - Check your Personal Access Token")
            print("   - Make sure it has 'repo' scope")
            print("   - Token might be expired")
            return False
            
        else:
            print(f"❌ Unexpected error (HTTP {response.status_code})")
            print(f"   Response: {response.text}")
            return False
            
    except requests.exceptions.RequestException as e:
        print(f"❌ Network error: {e}")
        return False
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

if __name__ == "__main__":
    test_github_auth()
    input("\nPress Enter to continue...")