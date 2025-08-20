import streamlit as st
import requests
import pandas as pd

BASE_URL = "http://localhost:8000/users"

st.markdown(
    "<h1 style='text-align: center; color: #4CAF50;'>User Management App</h1>", 
    unsafe_allow_html=True
)

# Get users

st.subheader(" Get all User")
if st.button("Get Users"):
    response = requests.get(BASE_URL)
    if response.status_code == 200:
        users = response.json()
        if users:  # check if list is not empty
            st.success("✅ Users fetched successfully!")
            
            # Convert to DataFrame for table view
            df = pd.DataFrame(users)
            st.dataframe(df)   # shows a nice scrollable table
        else:
            st.warning("⚠️ No users found in the database.")
    else:
        st.error("❌ Failed to fetch users.")


# Add user

st.subheader("Add User")
name = st.text_input("Name")
email = st.text_input("Email")

if st.button("Add User"):
    response = requests.post(BASE_URL, json={"name": name, "email": email})

    if response.status_code in [200, 201]:
        user_data = response.json()
        user_info = user_data.get("user", {})   # ✅ This has the name/email

        st.success(f"User '{user_info.get('name')}' added successfully! 🎉")

        # Show user details
        st.write("### 👤 User Details")
        st.table([user_info])
    else:
        st.error("❌ Failed to add user. Please try again.")



# Update user

st.subheader("Update User")
user_id_to_update = st.number_input("Enter User ID to update", min_value=1, step=1)
new_name = st.text_input("New Name (leave blank to skip)")
new_email = st.text_input("New Email (leave blank to skip)")

if st.button("Update User"):
    updated_data = {}

    if new_name.strip():
        updated_data["name"] = new_name.strip()
    if new_email.strip():
        updated_data["email"] = new_email.strip()

    if updated_data:   # ✅ only send request if not empty
        try:
            response = requests.put(
                f"{BASE_URL}/{user_id_to_update}",
                json=updated_data
            )

            if response.status_code == 200:
                res_json = response.json()
                st.success(res_json["msg"])
                st.table([res_json["user"]])
            else:
                st.error(f"❌ Failed to update user. Error: {response.text}")
        except Exception as e:
            st.error(f"⚠️ Exception: {e}")
    else:
        st.warning("⚠️ Please enter at least one field to update.")



# Delete User

st.subheader("Delete User")
user_id_to_delete = st.number_input("Enter User ID to delete", min_value=1, step=1)
if st.button("Delete User"):
    response = requests.delete(f"{BASE_URL}/{user_id_to_delete}")
    if response.status_code == 200:
        st.success(response.json()["msg"])
    else:
        st.error("❌ Failed to delete user.")

