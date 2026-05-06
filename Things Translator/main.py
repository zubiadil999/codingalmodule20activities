# Conceptualizing 'Things Translator'
# It takes an image -> Recognizes Object -> Translates Name


def things_translator(image_input, target_language):
    # Step 1: Image Recognition (Simulated)
    object_detected = "Book"

    # Step 2: Translation Logic (Simulated)
    translations = {"Book": {"Hindi": "Kitaab", "Spanish": "Libro", "French": "Livre"}}

    result = translations[object_detected].get(target_language, "Translation not found")

    print(f"Object: {object_detected}")
    print(f"In {target_language}, it is called: {result}")


# Example Usage
things_translator("image_path_here", "Hindi")
