

### Critical Step for First-Time Setup
Because of how the script is currently written, you must follow these steps to avoid overwriting your saved data:

1. **First Run:** Run the script normally to generate your encryption key file and initial password vault:
   ```bash
   python password_manager.py
   ```
2. **Subsequent Runs:** Open `password_manager.py` in your text editor and **comment out** the setup lines in the `main()` function like this so it doesn't overwrite your data:

   ```python
   # COMMENT THESE OUT AFTER RUNNING THE SCRIPT ONCE:
   # pm.create_key("mykey.key")
   # pm.create_password_file("passwords.txt", passwords)
   
   # KEEP THESE LINES ACTIVE:
   pm.load_key("mykey.key")
   pm.load_password_file("passwords.txt")
   ```
3. Run the script again to add or view passwords safely!
