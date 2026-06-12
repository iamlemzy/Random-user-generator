import requests
api_key = "1YJY-WXNF-R8TD-MD94"

def generate_random_user():
    url = f"https://randomuser.me/api/"

    try:
        response = requests.get(url)
        response.raise_for_status()

        data = response.json()

        user = data["results"][0]

        first_name = user["name"]["first"]
        last_name = user["name"]["last"]
        email = user["email"]
        country = user["location"]["country"]
        city = user["location"]["city"]

        print("\n RANDON USER GENERATOR(LEMZY'S)")

        print(f"Name: {first_name} {last_name}")
       
        print(f"Email: {email}")
      
        print(f"Country: {country}")

    except requests.exceptions.RequestException as error:
        print("Unable to fetch user information:", error)
generate_random_user()