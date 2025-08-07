def rewrite_text(original_text, tone):
    # Basic tone rewriting using prompt logic
    if tone == "Neutral":
        return original_text  # No change
    elif tone == "Suspenseful":
        return f"With a creeping sense of uncertainty, {original_text}"
    elif tone == "Inspiring":
        return f"Let this uplift your soul – {original_text}"
    else:
        return original_text
