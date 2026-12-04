import os
import re
import glob
import shutil

def main():
    widgets_dir = "app/src/main/assets/widgets"
    for heavy in ["50-koi.owl", "60-owl.owl", "45-terminal.owl"]:
        p = os.path.join(widgets_dir, heavy)
        if os.path.exists(p):
            os.remove(p)

    themes_dir = "app/src/main/assets/themes"
    if os.path.isdir(themes_dir):
        for item in os.listdir(themes_dir):
            if item != "light-cloud-glass":
                target = os.path.join(themes_dir, item)
                if os.path.isdir(target):
                    shutil.rmtree(target)
                else:
                    os.remove(target)

    omarchy_list = "app/src/main/assets/omarchy-files.txt"
    light_cloud_dir = os.path.join(themes_dir, "light-cloud-glass")
    if os.path.exists(omarchy_list) and os.path.isdir(light_cloud_dir):
        entries = []
        for root, _, files in os.walk(light_cloud_dir):
            for fname in sorted(files):
                full_path = os.path.join(root, fname)
                rel_path = os.path.relpath(full_path, "app/src/main/assets").replace("\\", "/")
                size = os.path.getsize(full_path)
                entries.append(f"{size}\t{rel_path}\n")
        if entries:
            with open(omarchy_list, "w", encoding="utf-8") as f:
                f.writelines(entries)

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

    setup_files = (
        glob.glob("app/src/main/kotlin/dev/omalauncher/ui/settings/*.kt")
        + glob.glob("app/src/main/kotlin/dev/omalauncher/ui/home/*.kt")
    )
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
