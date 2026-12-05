import streamlit as st
import re
import hashlib
import random


if "accounts" not in st.session_state:
    st.session_state.accounts = {}

PASSWORD_SALT = "MySuperSecretBankSalt2026!"
PIN_SALT = "MySuperSecretPinSalt2026!"


def hash_password(password):
    # Combine the user's password with your salt before hashing it
    password = password + PASSWORD_SALT
    return hashlib.sha256(password.encode()).hexdigest()

def hash_pin(pin):
    pin = pin + PIN_SALT
    return hashlib.sha256(pin.encode()).hexdigest()


st.title("Multi User Banking System")

# 1. Initialize session state to remember if the user wants to sign up
if "show_sign_up_form" not in st.session_state:
    st.session_state.show_sign_up_form = False

st.subheader("If you Don't have an Account Create One.")
if st.button("Create an Account"):
    st.session_state.show_sign_up_form = True  # Flip the switch to show the form


# 2. Show the form if the switch is True
if st.session_state.show_sign_up_form:
    with st.form("create_account_form"):
        st.write("Create An Account")

        firstname = st.text_input("First Name (Required)").strip()
        lastname = st.text_input("Last Name (Required)").strip()
        middlename = st.text_input("Middle Name (optional)").strip() # Optional
        username = st.text_input("User Name (Required)").strip()
        phonenumber = st.text_input("Phone Number (Required)").strip()
        
        available_country = [
            "Afghanistan", "Albania", "Algeria", "Andorra", "Angola",
            "Antigua and Barbuda", "Argentina", "Armenia", "Australia", "Austria",
            "Azerbaijan", "Bahamas", "Bahrain", "Bangladesh", "Barbados",
            "Belarus", "Belgium", "Belize", "Benin", "Bhutan",
            "Bolivia", "Bosnia and Herzegovina", "Botswana", "Brazil", "Brunei",
            "Bulgaria", "Burkina Faso", "Burundi", "Cabo Verde", "Cambodia",
            "Cameroon", "Canada", "Central African Republic", "Chad", "Chile",
            "China", "Colombia", "Comoros", "Congo (Congo-Brazzaville)", "Costa Rica",
            "Côte d'Ivoire", "Croatia", "Cuba", "Cyprus", "Czechia",
            "Democratic Republic of the Congo", "Denmark", "Djibouti", "Dominica", "Dominican Republic",
            "Ecuador", "Egypt", "El Salvador", "Equatorial Guinea", "Eritrea",
            "Estonia", "Eswatini", "Ethiopia", "Fiji", "Finland",
            "France", "Gabon", "Gambia", "Georgia", "Germany",
            "Ghana", "Greece", "Grenada", "Guatemala", "Guinea",
            "Guinea-Bissau", "Guyana", "Haiti", "Holy See", "Honduras",
            "Hungary", "Iceland", "India", "Indonesia", "Iran",
            "Iraq", "Ireland", "Israel", "Italy", "Jamaica",
            "Japan", "Jordan", "Kazakhstan", "Kenya", "Kiribati",
            "Kuwait", "Kyrgyzstan", "Laos", "Latvia", "Lebanon",
            "Lesotho", "Liberia", "Libya", "Liechtenstein", "Lithuania",
            "Luxembourg", "Madagascar", "Malawi", "Malaysia", "Maldives",
            "Mali", "Malta", "Marshall Islands", "Mauritania", "Mauritius",
            "Mexico", "Micronesia", "Moldova", "Monaco", "Mongolia",
            "Montenegro", "Morocco", "Mozambique", "Myanmar", "Namibia",
            "Nauru", "Nepal", "Netherlands", "New Zealand", "Nicaragua",
            "Niger", "Nigeria", "North Korea", "North Macedonia", "Norway",
            "Oman", "Pakistan", "Palau", "Palestine State", "Panama",
            "Papua New Guinea", "Paraguay", "Peru", "Philippines", "Poland",
            "Portugal", "Qatar", "Romania", "Russia", "Rwanda",
            "Saint Kitts and Nevis", "Saint Lucia", "Saint Vincent and the Grenadines", "Samoa", "San Marino",
            "Sao Tome and Principe", "Saudi Arabia", "Senegal", "Serbia", "Seychelles",
            "Sierra Leone", "Singapore", "Slovakia", "Slovenia", "Solomon Islands",
            "Somalia", "South Africa", "South Korea", "South Sudan", "Spain",
            "Sri Lanka", "Sudan", "Suriname", "Sweden", "Switzerland",
            "Syria", "Tajikistan", "Tanzania", "Thailand", "Timor-Leste",
            "Togo", "Tonga", "Trinidad and Tobago", "Tunisia", "Turkey",
            "Turkmenistan", "Tuvalu", "Uganda", "Ukraine", "United Arab Emirates",
            "United Kingdom", "United States", "Uruguay", "Uzbekistan", "Vanuatu",
            "Venezuela", "Vietnam", "Yemen", "Zambia", "Zimbabwe"
        ]
        country = st.selectbox("Select A Country : (required)", available_country).strip()
        available_gender = ["Male", "Female", "Rather not say"]
        gender = st.selectbox("Gender  (required)", available_gender).strip()
        
        password = st.text_input("Create A Password  (required)", type="password").strip()
        confirm_password = st.text_input("Confirm Password  (required)", type="password").strip()
        
        pin = st.text_input("Create Your 4 Digit Pin  (required)", max_chars=4, type="password").strip()

        # Form Submit Button
        submitted = st.form_submit_button("Submit Registration")

        if submitted:
            # Check empty fields
            if not firstname or not lastname or not country or not password or not confirm_password or not gender or not username or not phonenumber or not pin:
                st.error("Do not leave required inputs empty.")
                st.stop()
                
            # Validate Password length & rules
            if len(password) < 8:
                st.error("Password needs to be at least 8 characters.")
                st.stop()
            elif not re.search(r"[A-Z]", password):
                st.error("Password needs at least one uppercase letter.")
                st.stop()
            elif not re.search(r"[a-z]", password):
                st.error("Password needs at least one lowercase letter.")
                st.stop()
            elif not re.search(r"[0-9]", password):
                st.error("Password needs at least one number.")
                st.stop()
            elif not re.search(r"[^a-zA-Z0-9\s]", password):
                st.error("Password needs at least one special character.")
                st.stop()
            elif confirm_password != password:
                st.error("Password Confirmation Failed.")
                st.stop()
            elif not pin.isdigit() or len(pin) != 4:
                st.error("PIN should be exactly 4 digits and contain only numbers.")
                st.stop()
            else:
                # Check if username already exists using a clean if statement
                if username in st.session_state.accounts:
                    st.error("Username already taken! Choose another one.")
                else:
                    # Generates a random 10-digit account number
                    account_number = "".join([str(random.randint(0, 9)) for _ in range(10)])

                    # Create the new account dictionary
                    st.session_state.accounts[username] = {
                        "firstname": firstname,
                        "middlename": middlename,
                        "lastname": lastname,
                        "phonenumber": phonenumber,
                        "country": country,
                        "gender": gender,
                        "password": hash_password(password), # Hashed Password!
                        "pin": hash_pin(pin), #Hashed Pin
                        "balance": 10000,
                        "account_no": account_number
                    }                    
                    st.success(f"Account successfully created for {username.title()}!")
                    st.session_state.show_sign_up_form = False
                    st.rerun()

        elif st.button("Cance"):
            st.session_state.show_sign_up_form = False



st.subheader("If you Have an Account Log in.")

# 1. Initialize the login toggle state
if "show_log_in_form" not in st.session_state:
    st.session_state.show_log_in_form = False

if st.button("Log In To Your Account"):
    st.session_state.show_log_in_form = True

# 2. Show the form if the switch is True
if st.session_state.show_log_in_form: 
    with st.form("login_form"):
        st.write("Log In To Your Account.")
        logged_username = st.text_input("Input Your Username").strip()
        logged_password = st.text_input("Input Your Password", type="password").strip()

        login_submitted = st.form_submit_button("Log in")

        if login_submitted:
            # Check if username exists AND the hashed password matches the stored one
            if (logged_username in st.session_state.accounts and hash_password(logged_password) == st.session_state.accounts[logged_username]["password"]):
                st.success(f"Log in Successful for {logged_username} !!")
                
                # Save who is logged in to show their dashboard next!
                st.session_state.logged_in_user = logged_username
                st.session_state.show_log_in_form = False # Hide form after login
                st.rerun()
            else:
                st.error("Invalid Username or Password")

if "logged_in_user" in st.session_state:
    user = st.session_state.accounts[st.session_state.logged_in_user]

    st.title(f"Welcome back, {user['firstname']}! 👋")
    st.write(f"Username: @{st.session_state.logged_in_user}")

    # Display their newly generated 10-digit account number!
    st.info(f"Account Number: {user['account_no']}")
    
    st.metric(label="Available Balance", value=f"${user['balance']:,.2f}")

    if st.button("Log Out"):
        del st.session_state.logged_in_user
        st.rerun()