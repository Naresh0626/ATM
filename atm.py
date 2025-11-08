import streamlit as st
from datetime import datetime

if 'balance' not in st.session_state:
    st.session_state.balance = 10000.00
if 'pin' not in st.session_state:
    st.session_state.pin = "1234"
if 'logged_in' not in st.session_state:
    st.session_state.logged_in = False
if 'transactions' not in st.session_state:
    st.session_state.transactions = []


def add_transaction(transaction_type, amount):
    st.session_state.transactions.append({
        'type': transaction_type,
        'amount': amount,
        'balance': st.session_state.balance,
        'timestamp': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    })


def logout():
    st.session_state.logged_in = False


# Custom CSS
st.markdown("""
    <style>
    .big-font {
        font-size: 24px !important;
        font-weight: bold;
        color: #1f77b4;
    }
    .balance-display {
        font-size: 32px;
        font-weight: bold;
        color: #2ca02c;
        text-align: center;
        padding: 20px;
        background-color: #f0f2f6;
        border-radius: 10px;
        margin: 20px 0;
    }
    </style>
    """, unsafe_allow_html=True)

# App title
st.title("🏧 ATM System")

# Login screen
if not st.session_state.logged_in:
    st.markdown("### Welcome! Please enter your PIN")

    pin_input = st.text_input("Enter 4-digit PIN:", type="password", max_chars=4)

    col1, col2, col3 = st.columns([1, 1, 1])
    with col2:
        if st.button("Login", use_container_width=True):
            if pin_input == st.session_state.pin:
                st.session_state.logged_in = True
                st.success("Login successful!")
                st.rerun()
            else:
                st.error("Incorrect PIN. Try again. (Hint: 1234)")

    st.info("💡 Default PIN: 1234")

# Main ATM interface
else:
    # Header with logout
    col1, col2 = st.columns([3, 1])
    with col1:
        st.markdown("### ATM Menu")
    with col2:
        if st.button("Logout", use_container_width=True):
            logout()
            st.rerun()

    # Display balance
    st.markdown(f'<div class="balance-display">Current Balance: ₹{st.session_state.balance:,.2f}</div>',
                unsafe_allow_html=True)

    # Main menu tabs
    tab1, tab2, tab3, tab4, tab5 = st.tabs(["💰 Withdraw", "💳 Deposit", "🔄 Transfer", "📊 History", "⚙️ Settings"])

    # Withdraw tab
    with tab1:
        st.subheader("Withdraw Cash")

        col1, col2, col3 = st.columns(3)
        with col1:
            if st.button("₹500", use_container_width=True):
                if st.session_state.balance >= 500:
                    st.session_state.balance -= 500
                    add_transaction("Withdrawal", 500)
                    st.success("₹500 withdrawn successfully!")
                    st.rerun()
                else:
                    st.error("Insufficient balance!")

        with col2:
            if st.button("₹1000", use_container_width=True):
                if st.session_state.balance >= 1000:
                    st.session_state.balance -= 1000
                    add_transaction("Withdrawal", 1000)
                    st.success("₹1000 withdrawn successfully!")
                    st.rerun()
                else:
                    st.error("Insufficient balance!")

        with col3:
            if st.button("₹2000", use_container_width=True):
                if st.session_state.balance >= 2000:
                    st.session_state.balance -= 2000
                    add_transaction("Withdrawal", 2000)
                    st.success("₹2000 withdrawn successfully!")
                    st.rerun()
                else:
                    st.error("Insufficient balance!")

        st.markdown("---")
        custom_amount = st.number_input("Custom Amount:", min_value=100, max_value=50000, step=100, value=100)
        if st.button("Withdraw Custom Amount", use_container_width=True):
            if custom_amount > st.session_state.balance:
                st.error("Insufficient balance!")
            elif custom_amount < 100:
                st.error("Minimum withdrawal amount is ₹100")
            else:
                st.session_state.balance -= custom_amount
                add_transaction("Withdrawal", custom_amount)
                st.success(f"₹{custom_amount:,.2f} withdrawn successfully!")
                st.rerun()

    # Deposit tab
    with tab2:
        st.subheader("Deposit Cash")
        deposit_amount = st.number_input("Enter amount to deposit:", min_value=100, max_value=100000, step=100,
                                         value=100)
        if st.button("Deposit", use_container_width=True):
            st.session_state.balance += deposit_amount
            add_transaction("Deposit", deposit_amount)
            st.success(f"₹{deposit_amount:,.2f} deposited successfully!")
            st.rerun()

    # Transfer tab
    with tab3:
        st.subheader("Transfer Money")
        account_number = st.text_input("Account Number:")
        transfer_amount = st.number_input("Transfer Amount:", min_value=1, max_value=50000, step=100, value=100)

        if st.button("Transfer", use_container_width=True):
            if not account_number:
                st.error("Please enter account number!")
            elif transfer_amount > st.session_state.balance:
                st.error("Insufficient balance!")
            else:
                st.session_state.balance -= transfer_amount
                add_transaction(f"Transfer to {account_number}", transfer_amount)
                st.success(f"₹{transfer_amount:,.2f} transferred to account {account_number} successfully!")
                st.rerun()

    # Transaction history tab
    with tab4:
        st.subheader("Transaction History")
        if st.session_state.transactions:
            for i, txn in enumerate(reversed(st.session_state.transactions[-10:])):
                with st.expander(f"{txn['timestamp']} - {txn['type']}"):
                    st.write(f"**Amount:** ₹{txn['amount']:,.2f}")
                    st.write(f"**Balance After:** ₹{txn['balance']:,.2f}")
        else:
            st.info("No transactions yet.")

    # Settings tab
    with tab5:
        st.subheader("Change PIN")
        current_pin = st.text_input("Current PIN:", type="password", max_chars=4, key="current")
        new_pin = st.text_input("New PIN:", type="password", max_chars=4, key="new")
        confirm_pin = st.text_input("Confirm New PIN:", type="password", max_chars=4, key="confirm")

        if st.button("Change PIN", use_container_width=True):
            if current_pin != st.session_state.pin:
                st.error("Current PIN is incorrect!")
            elif len(new_pin) != 4 or not new_pin.isdigit():
                st.error("PIN must be 4 digits!")
            elif new_pin != confirm_pin:
                st.error("New PIN and confirmation do not match!")
            else:
                st.session_state.pin = new_pin
                st.success("PIN changed successfully!")
                st.rerun()