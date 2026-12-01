import os
import re
import glob

def main():
    widgets_dir = "app/src/main/assets/widgets"
    for heavy in ["50-koi.owl", "60-owl.owl", "45-terminal.owl"]:
        p = os.path.join(widgets_dir, heavy)
        if os.path.exists(p):
            os.remove(p)

    omarchy_list = "app/src/main/assets/omarchy-files.txt"
    if os.path.exists(omarchy_list):
        with open(omarchy_list, "w", encoding="utf-8") as f:
            f.write("themes/light-cloud-glass/colors.toml\n")
            f.write("themes/light-cloud-glass/alacritty.toml\n")
            f.write("themes/light-cloud-glass/backgrounds/cloud.jpg\n")

    theme_files = glob.glob("app/src/main/kotlin/dev/omalauncher/theme/*.kt")
    for tf in theme_files:
        with open(tf, "r", encoding="utf-8") as f:
            content = f.read()
        orig = content
        content = re.sub(r'DEFAULT_THEME\s*=\s*"[^"]+"', 'DEFAULT_THEME = "light-cloud-glass"', content)
        content = re.sub(r'defaultTheme\s*=\s*"[^"]+"', 'defaultTheme = "light-cloud-glass"', content)
        if content != orig:
            with open(tf, "w", encoding="utf-8") as f:
                f.write(content)

    setup_files = glob.glob("app/src/main/kotlin/dev/omalauncher/ui/settings/*.kt") + glob.glob("app/src/main/kotlin/dev/omalauncher/ui/home/*.kt")
    for sf in setup_files:
        with open(sf, "r", encoding="utf-8") as f:
            content = f.read()
        orig = content
        content = re.sub(r'"tokyo-night"', '"light-cloud-glass"', content)
        content = re.sub(r'"catppuccin"', '"light-cloud-glass"', content)
        if content != orig:
            with open(sf, "w", encoding="utf-8") as f:
                f.write(content)

if __name__ == "__main__":
    main()
