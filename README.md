# Speaking Sleuth

A browser-based grammar correction game for English learners. Players correct eight speaking-style errors, can reveal a hint for each question, and earn one ice cream for each accepted answer. The game runs in a browser and does not store student names or answers between visits.

## Play locally

1. Install Python 3.10 or newer.
2. From this project directory, install the app dependency:

   ```bash
   python3 -m pip install -r requirements.txt
   ```

3. Start the browser app:

   ```bash
   python3 -m streamlit run app.py
   ```

4. Open the local URL printed in the terminal.

The original terminal version remains available with `python3 main.py`.

## Deploy on Streamlit Community Cloud

1. Push `app.py`, `main.py`, and `requirements.txt` to a GitHub repository.
2. Sign in to [Streamlit Community Cloud](https://share.streamlit.io/) and create an app from that repository.
3. Select the repository branch and set the app file path to `app.py`.
4. Deploy, then share the app URL with students.

No secrets, database, or external services are required.