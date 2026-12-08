import streamlit as st
import sqlite3 as sql
import json as js
import re
import hashlib
import random
import pandas as pd

DB_FILE = "bank.db"
conn = sql.connect(DB_FILE)
cursor = conn.cursor()
cursor.execute(
    '''
    CREATE TABLE IF NOT EXISTS accounts(
        username TEXT PRIMARY KEY,
        firstname TEXT,
        middlename TEXT,
        lastname TEXT,
        phonenumber TEXT,
        country TEXT,
        gender TEXT,
        password TEXT,
        pin TEXT,
        balance REAL,
        account_no TEXT,
        transactions TEXT
    )
    '''
)

conn.commit()
conn.close()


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
if not st.session_state.show_sign_up_form and not st.session_state.get("show_log_in_form") and not st.session_state.get("logged_in_user"):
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
                # Open database connection to check if username already exists
                conn = sql.connect(DB_FILE)
                cursor = conn.cursor()
                cursor.execute("SELECT username FROM accounts WHERE username = ?", (username,))
                existing_user = cursor.fetchone()

                if existing_user:
                    st.error("Username already taken! Choose another one.")
                    conn.close()
                else:
                    account_number = "".join([str(random.randint(0, 9)) for _ in range(10)])

                    # Insert the new account directly into SQLite
                    cursor.execute('''
                        INSERT INTO accounts (username, firstname, middlename, lastname, phonenumber, country, gender, password, pin, balance, account_no, transactions)
                        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                    ''', (username, firstname, middlename, lastname, phonenumber, country, gender, hash_password(password), hash_pin(pin), 10000.0, account_number, "[]"))
                    
                    conn.commit()
                    conn.close()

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
            # Admin Check
            if logged_username == "luffy" and logged_password == "i am going to be king of the pirates":
                st.session_state.logged_in_user = "admin_mode"
                st.session_state.show_log_in_form = False
                st.rerun()

            else:
                hashed_login_pw = hash_password(logged_password)
                
                # Check SQLite database for the user
                conn = sql.connect(DB_FILE)
                cursor = conn.cursor()
                cursor.execute("SELECT * FROM accounts WHERE username = ? AND password = ?", (logged_username, hashed_login_pw))
                user_row = cursor.fetchone()
                conn.close()

                if user_row:
                    st.success(f"Log in Successful for {logged_username} !!")
                    st.session_state.logged_in_user = logged_username
                    st.session_state.show_log_in_form = False
                    st.rerun()
                else:
                    st.error("Invalid Username or Password")

# ==================== ADMIN DASHBOARD ====================
if "logged_in_user" not in st.session_state:
    st.session_state.logged_in_user = False
if st.session_state.logged_in_user == "admin_mode":
    st.subheader("👑 Admin Dashboard (Luffy Mode)")
    if st.button("Log Out Admin"):
        st.session_state.logged_in_user = False
        st.rerun()

    conn = sql.connect(DB_FILE)
    df = pd.read_sql_query("SELECT username, firstname, lastname, phonenumber, country, balance, account_no FROM accounts", conn)
    conn.close()

    st.write(f"Total Registered Users: {len(df)}")
    st.dataframe(df)


# ==================== REGULAR USER DASHBOARD ====================
if st.session_state.logged_in_user and st.session_state.logged_in_user != "admin_mode":
    current_user = st.session_state.logged_in_user
    
    # Fetch user data directly from database
    conn = sql.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute("SELECT firstname, lastname, balance, account_no, pin, transactions FROM accounts WHERE username = ?", (current_user,))
    user_data = cursor.fetchone()
    conn.close()

    if user_data:
        firstname, lastname, balance, account_no, stored_pin, transactions_json = user_data
        transactions_list = js.loads(transactions_json) if transactions_json else []

        st.success(f"Welcome back, {firstname.title()} {lastname.title()}!")
        st.write(f"**Account Number:** {account_no}")
        st.write(f"**Current Balance:** ${balance:,.2f}")

        if st.button("Log Out"):
            st.session_state.logged_in_user = False
            st.rerun()

        tab1, tab2, tab3 = st.tabs(["Deposit", "Withdraw", "Transfer"])

        # --- DEPOSIT TAB ---
        with tab1:
            st.subheader("Deposit Funds")
            dep_amount = st.number_input("Amount to Deposit", min_value=50.0, step=100.0, key="dep_amt")
            dep_pin = st.text_input("Enter 4-Digit PIN", max_chars=4, type="password", key="dep_pin").strip()
            
            if st.button("Confirm Deposit"):
                if hash_pin(dep_pin) != stored_pin:
                    st.error("Incorrect PIN.")
                else:
                    new_balance = balance + dep_amount
                    transactions_list.append(f"Deposited ${dep_amount:,.2f}")
                    
                    conn = sql.connect(DB_FILE)
                    cursor = conn.cursor()
                    cursor.execute("UPDATE accounts SET balance = ?, transactions = ? WHERE username = ?", (new_balance, js.dumps(transactions_list), current_user))
                    conn.commit()
                    conn.close()
                    
                    st.success(f"Successfully deposited ${dep_amount:,.2f}!")
                    st.rerun()

        # --- WITHDRAW TAB ---
        with tab2:
            st.subheader("Withdraw Funds")
            wit_amount = st.number_input("Amount to Withdraw", min_value=50.0, step=100.0, key="wit_amt")
            wit_pin = st.text_input("Enter 4-Digit PIN", max_chars=4, type="password", key="wit_pin").strip()
            
            if st.button("Confirm Withdrawal"):
                if hash_pin(wit_pin) != stored_pin:
                    st.error("Incorrect PIN.")
                elif wit_amount > balance:
                    st.error("Insufficient funds.")
                else:
                    new_balance = balance - wit_amount
                    transactions_list.append(f"Withdrew ${wit_amount:,.2f}")
                    
                    conn = sql.connect(DB_FILE)
                    cursor = conn.cursor()
                    cursor.execute("UPDATE accounts SET balance = ?, transactions = ? WHERE username = ?", (new_balance, js.dumps(transactions_list), current_user))
                    conn.commit()
                    conn.close()
                    
                    st.success(f"Successfully withdrew ${wit_amount:,.2f}!")
                    st.rerun()

        # --- TRANSFER TAB ---
        with tab3:
            st.subheader("Transfer Funds")
            rec_acc = st.text_input("Recipient Account Number").strip()
            tra_amount = st.number_input("Amount to Transfer", min_value=50.0, step=100.0, key="tra_amt")
            tra_pin = st.text_input("Enter 4-Digit PIN", max_chars=4, type="password", key="tra_pin").strip()
            
            if st.button("Confirm Transfer"):
                if hash_pin(tra_pin) != stored_pin:
                    st.error("Incorrect PIN.")
                elif tra_amount > balance:
                    st.error("Insufficient funds.")
                elif rec_acc == account_no:
                    st.error("You cannot transfer money to yourself.")
                else:
                    conn = sql.connect(DB_FILE)
                    cursor = conn.cursor()
                    cursor.execute("SELECT username, balance, transactions FROM accounts WHERE account_no = ?", (rec_acc,))
                    recipient_row = cursor.fetchone()
                    
                    if not recipient_row:
                        st.error("Recipient account number not found.")
                        conn.close()
                    else:
                        rec_username, rec_balance, rec_trans_json = recipient_row
                        rec_trans_list = js.loads(rec_trans_json) if rec_trans_json else []
                        
                        new_sender_balance = balance - tra_amount
                        transactions_list.append(f"Transferred ${tra_amount:,.2f} to {rec_acc}")
                        
                        new_rec_balance = rec_balance + tra_amount
                        rec_trans_list.append(f"Received ${tra_amount:,.2f} from {account_no}")
                        
                        cursor.execute("UPDATE accounts SET balance = ?, transactions = ? WHERE username = ?", 
                                       (new_sender_balance, js.dumps(transactions_list), current_user))
                        cursor.execute("UPDATE accounts SET balance = ?, transactions = ? WHERE username = ?", 
                                       (new_rec_balance, js.dumps(rec_trans_list), rec_username))
                        
                        conn.commit()
                        conn.close()
                        
                        st.success(f"Successfully transferred ${tra_amount:,.2f}!")
                        st.rerun()

        # --- TRANSACTION HISTORY ---
        st.subheader("Transaction History")
        if transactions_list:
            st.write(list(reversed(transactions_list)))
        else:
            st.info("No transactions yet.")