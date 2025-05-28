import streamlit as st
import random

def otp_gen(length=6):
    numbers = '0123456789'
    otp = ''
    for i in range(length):
        otp += random.choice(numbers)
    return otp

# Initialize session state
if 'page' not in st.session_state:
    st.session_state.page = 'login'
if 'generated_otp' not in st.session_state:
    st.session_state.generated_otp = None
if 'attempts' not in st.session_state:
    st.session_state.attempts = 0

st.title('Login with OTP Verification')

# --- Page Logic ---
if st.session_state.page == 'login':
    st.subheader('Login')
    username = st.text_input('Username')
    password = st.text_input('Password', type='password')

    if st.button('Next'):
        # In a real app, you would verify username/password here
        # For this example, we just proceed to OTP generation
        st.session_state.generated_otp = otp_gen()
        st.session_state.attempts = 0 # Reset attempts for new OTP
        st.session_state.page = 'otp_verification'
        st.rerun()
elif st.session_state.page == 'otp_verification':
    st.subheader('Verify OTP')
    st.write(f'Generated OTP: {st.session_state.generated_otp}') # For demonstration
    user_otp = st.text_input('Enter OTP')

    if st.button('Verify OTP'):
        if user_otp == st.session_state.generated_otp:
            st.session_state.page = 'success'
            st.rerun()
        else:
            st.session_state.attempts += 1
            if st.session_state.attempts < 2:
                st.error(f'Invalid OTP. You have {2 - st.session_state.attempts} attempt(s) remaining.')
            else:
                st.error('Invalid OTP. No attempts remaining.')
                st.session_state.page = 'regenerate_otp'
                st.rerun()
elif st.session_state.page == 'success':
    st.subheader('Login Successful!')
    st.success('You have successfully logged in.')
elif st.session_state.page == 'regenerate_otp':
    st.subheader('Regenerate OTP')
    st.warning('You have failed to verify the OTP twice. Please regenerate a new OTP.')
    if st.button('Regenerate OTP'):
        st.session_state.generated_otp = otp_gen()
        st.session_state.attempts = 0
        st.session_state.page = 'otp_verification'
        st.rerun()

# I will add the page content here in subsequent edits 