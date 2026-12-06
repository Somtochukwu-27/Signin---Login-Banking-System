import streamlit as st
import re
import hashlib
import random

if "accounts" not in st.session_state:
    st.session_state.accounts = {}

PASSWORD_SALT = "MySuperSecretBankSalt2026!"
PIN_SALT = "MySuperSecretPinSalt2026!"

def hash_password(password):
    password = password + PASSWORD_SALT
    return hashlib.sha256(password.encode()).hexdigest()

def hash_pin(pin):
    pin = pin + PIN_SALT
    return hashlib.sha256(pin.encode()).hexdigest()

st.title("Multi User Banking System")

# ==================== SIGN UP SECTION ====================
if "show_sign_up_form" not in st.session_state:
    st.session_state.show_sign_up_form = False

st.subheader("If you Don't have an Account Create One.")
if not st.session_state.show_sign_up_form and not st.session_state.get("show_log_in_form") and "logged_in_user" not in st.session_state:
    if st.button("Create an Account"):
        st.session_state.show_sign_up_form = not st.session_state.show_sign_up_form
        st.rerun()

if st.session_state.show_sign_up_form:
    if st.button("❌ Cancel Sign Up"):
        st.session_state.show_sign_up_form = False
        st.rerun()

    with st.form("create_account_form"):
        st.write("Create An Account")

        firstname = st.text_input("First Name (Required)").strip()
        lastname = st.text_input("Last Name (Required)").strip()
        middlename = st.text_input("Middle Name (optional)").strip()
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
        gender = st.selectbox("Gender (required)", available_gender).strip()
        
        password = st.text_input("Create A Password (required)", type="password").strip()
        confirm_password = st.text_input("Confirm Password (required)", type="password").strip()
        pin = st.text_input("Create Your 4 Digit Pin (required)", max_chars=4, type="password").strip()

        submitted = st.form_submit_button("Submit Registration")

        if submitted:
            if not firstname or not lastname or not country or not password or not confirm_password or not gender or not username or not phonenumber or not pin:
                st.error("Do not leave required inputs empty.")
                st.stop()
                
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
                if username in st.session_state.accounts:
                    st.error("Username already taken! Choose another one.")
                else:
                    account_number = "".join([str(random.randint(0, 9)) for _ in range(10)])

                    st.session_state.accounts[username] = {
                        "firstname": firstname,
                        "middlename": middlename,
                        "lastname": lastname,
                        "phonenumber": phonenumber,
                        "country": country,
                        "gender": gender,
                        "password": hash_password(password),
                        "pin": hash_pin(pin),
                        "balance": 10000,
                        "account_no": account_number,
                        "transactions": []
                    }                    
                    st.success(f"Account successfully created for {username.title()}!")
                    st.session_state.show_sign_up_form = False
                    st.rerun()


# ==================== LOG IN SECTION ====================
if "show_log_in_form" not in st.session_state:
    st.session_state.show_log_in_form = False

if not st.session_state.show_log_in_form and not st.session_state.get("logged_in_user"):
    st.subheader("If you Have an Account Log in.")

    if st.button("Log In To Your Account"):
        st.session_state.show_log_in_form = not st.session_state.show_log_in_form
        st.rerun()

if st.session_state.show_log_in_form:
    if st.button("❌ Cancel Login"):
        st.session_state.show_log_in_form = False
        st.rerun()

    with st.form("login_form"):
        st.write("Log In To Your Account.")
        logged_username = st.text_input("Input Your Username").strip()
        logged_password = st.text_input("Input Your Password", type="password").strip()

        login_submitted = st.form_submit_button("Log in")

        if login_submitted:
            if logged_username == "luffy" and logged_password == "i am going to be king of the pirates":
                st.session_state.logged_in_user = "admin_mode"
                st.session_state.show_log_in_form = False
                st.rerun()

            elif logged_username in st.session_state.accounts and hash_password(logged_password) == st.session_state.accounts[logged_username]["password"]:
                st.success(f"Log in Successful for {logged_username} !!")
                st.session_state.logged_in_user = logged_username
                st.session_state.show_log_in_form = False
                st.rerun()
            else:
                st.error("Invalid Username or Password")


# ==================== ADMIN DASHBOARD SECTION ====================
if st.session_state.get("logged_in_user") == "admin_mode":
    st.title("🛠️ Admin Master Dashboard")
    st.success("Welcome, Admin!")
    st.subheader("Here are all the accounts created in the system:")
    if st.session_state.accounts == "" :
        st.info("No accounts Yet")
    else:
        st.write(st.session_state.accounts)

    if st.button("Log Out Admin"):
        del st.session_state.logged_in_user
        st.rerun()


# ==================== REGULAR USER DASHBOARD SECTION ====================
if st.session_state.get("logged_in_user") and st.session_state.logged_in_user != "admin_mode":
    user = st.session_state.accounts[st.session_state.logged_in_user]

    st.title(f"Welcome back, {user['firstname']}! 👋")
    st.write(f"Username: @{st.session_state.logged_in_user}")
    st.info(f"Account Number: {user['account_no']}")
    st.metric(label="Available Balance", value=f"${user['balance']:,.2f}")

    if "transfer_form" not in st.session_state:
        st.session_state.transfer_form = False

    if st.button("Transfer"):
        st.session_state.transfer_form = not st.session_state.transfer_form
        st.rerun()

    if st.session_state.transfer_form:

        if st.button("❌ Cancel Transfer"):
            st.session_state.transfer_form = False
            st.rerun()

        with st.form("transfer form"):
            st.write("Transfer")
            recipient_account_no = st.text_input("Input the Recipient's Account Number").strip()
            recipient_username = st.text_input("Recipient's Username").strip()
            amount_str = st.text_input("Amount").strip()
            pin = st.text_input("Pin", type="password").strip()

            submitted = st.form_submit_button("Transfer")

            if submitted:
                try:
                    amount = float(amount_str)
                except ValueError:
                    st.error("Please enter a valid number for the amount.")
                    st.stop()

                if recipient_username not in st.session_state.accounts:
                    st.error("Username Does not Exist. Recheck Username.")
                elif recipient_account_no != st.session_state.accounts[recipient_username]["account_no"]:
                    st.error("Wrong Account Number.")
                elif amount <= 0:
                    st.error("Amount must be greater than zero.")
                elif amount > user["balance"]:
                    st.error("Insufficient Balance.")
                elif hash_pin(pin) != user["pin"]:
                    st.error("Invalid Pin.")
                else:
                    user["balance"] -= amount
                    st.session_state.accounts[recipient_username]["balance"] += amount 
                    user["transactions"].append(f"Transfer of {amount} to  @{recipient_username}")

                    st.success(f"Transfer of ${amount:,.2f} successful to @{recipient_username}!")
                    st.session_state.transfer_form = False
                    st.rerun()

    if "deposit_form" not in st.session_state:
        st.session_state.deposit_form = False

    if st.button("Deposit Money"):
        st.session_state.deposit_form = not st.session_state.deposit_form
        st.rerun()

    if st.session_state.deposit_form:
        if st.button("❌ Cancel Deposit"):
            st.session_state.deposit_form = False
            st.rerun()

        with st.form("Deposit Form"):
            st.write("Deposit Money Into Your Account")
            amount_str = st.text_input("Amount")
            pin = st.text_input("Pin")

            submitted = st.form_submit_button("Deposit")

            if submitted:
                try:
                    amount = float(amount_str)
                except ValueError:
                    st.error("Please enter a valid number for the amount.")
                    st.stop()

                if hash_pin(pin) != user["pin"]:
                    st.error("Invalid Pin")
                else:
                    user["balance"] += amount
                    st.success(f"{amount} Deposited Successfully to Your Account")
                    user["transactions"].append(f"Deposited {amount}")
                    st.session_state.deposit_form = False
                    st.rerun()

    if "withdraw_form" not in st.session_state:
        st.session_state.withdraw_form = False

    if st.button("Withdraw Money"):
        st.session_state.withdraw_form = not st.session_state.withdraw_form
        st.rerun()

    if st.session_state.withdraw_form:
        if st.button("❌ Cancel Withdrawal"):
            st.session_state.withdraw_form = False
            st.rerun()

        with st.form("Withdraw Form"):
            st.write("Withdraw Money From Your Account")
            amount_str = st.text_input("Amount")
            pin = st.text_input("Pin")

            submitted = st.form_submit_button("Withdraw")

            if submitted:
                try:
                    amount = float(amount_str)
                except ValueError:
                    st.error("Please enter a valid number for the amount.")
                    st.stop()

                if hash_pin(pin) != user["pin"]:
                    st.error("Invalid Pin")
                else:
                    user["balance"] -= amount
                    st.success(f"{amount} Successfully Withdrawn")
                    user["transactions"].append(f"Withdrawal of {amount}")
                    st.session_state.withdraw_form = False
                    st.rerun()

    if "show_history" not in st.session_state:
        st.session_state.show_history = False

    if st.button("View Transaction History"):
        st.session_state.show_history = not st.session_state.show_history
        st.rerun()
    
    if st.session_state.show_history:
        st.subheader(" 📜 Transaction History")
        if (user["transactions"]):
            st.write(user["transactions"])
        else:
            st.info("No transactions yet.")

    if st.button("Log Out"):
        del st.session_state.logged_in_user
        st.rerun()