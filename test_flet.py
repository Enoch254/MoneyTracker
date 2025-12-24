import flet as ft
import sys

print("Python started", flush=True)

def main(page: ft.Page):
    print("Flet main started", flush=True)
    page.add(ft.Text("Hello, Flet!"))
    print("Text added", flush=True)

if __name__ == "__main__":
    print("Calling ft.app", flush=True)
    try:
        ft.app(target=main)
        print("ft.app finished", flush=True)
    except Exception as e:
        print(f"Error: {e}", flush=True)
