test_settings = {'language': 'shona'}
setting = ('THEME', 'dark')
settings = {'theme': 'light'}

def add_setting(settings, setting):
    key, value = setting
    if key.lower() in settings:
        return f"Setting '{key.lower()}' already exists! Cannot add a new setting with this name."
    else:
        settings[key.lower()] = value.lower()
        return f"Setting '{key.lower()}' added with value '{value.lower()}' successfully!"

def update_setting(settings, setting):
    key, value = setting
    if key.lower() in settings:
        settings[key.lower()] = value.lower()
        return f"Setting '{key.lower()}' updated to '{value.lower()}' successfully!"
    else:
        return f"Setting '{key.lower()}' does not exist! Cannot update a non-existing setting."

def delete_setting(settings, setting):
    key = setting
    if key.lower() in settings:
        settings.pop(key.lower())
        return f"Setting '{key.lower()}' deleted successfully!"
    else:
        return 'Setting not found!'

def view_settings(settings):
    if not settings:
        return 'No settings available.'
    else:
        result = 'Current User Settings:\n'
        for key, value in settings.items():
            result += f"{key.capitalize()}: {value}\n"
        return result