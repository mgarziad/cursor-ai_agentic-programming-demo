from utils.user_service import get_user_by_id   # inline import
def main():
    user = get_user_by_id(1)
    print(user)

if __name__ == "__main__":
    main()