from utils.user_service import get_user

def main():
    user = get_user(x=42)
    print(user)
    
if __name__ == "__main__":
    main()