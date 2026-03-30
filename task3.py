def system_config(**settings):
    print("\nSystem Configuration:")
    for key, value in settings.items():
        print(f"{key}: {value}")

# Example
system_config(mode="debug", version="1.0", theme="dark")