import flet as ft
from backend.security import SecurityManager

def LoginView(page: ft.Page):
    print("Initializing LoginView...", flush=True)
    # Initialize Security Manager (in a real app, this would be global or injected)
    # For demo, we use a hardcoded master password "admin123"
    sec = SecurityManager("admin123")
    
    # Generate a dummy 2FA secret for the demo user if not exists
    # In a real app, this comes from the user's DB record
    demo_secret = "JBSWY3DPEHPK3PXP" 
    
    def login_click(e):
        print("Login button clicked", flush=True)
        try:
            username = user_field.value
            password = pass_field.value
            print(f"Attempting login with user: {username}", flush=True)
            
            if not username or not password:
                print("Missing credentials", flush=True)
                page.snack_bar = ft.SnackBar(ft.Text("Please enter username and password"))
                page.snack_bar.open = True
                page.update()
                return

            # Mock Auth Check
            if username == "admin" and password == "password":
                print("Credentials valid. Showing 2FA dialog...", flush=True)
                # Proceed to 2FA
                show_2fa_dialog()
            else:
                print("Invalid credentials", flush=True)
                page.snack_bar = ft.SnackBar(ft.Text("Invalid Credentials"), bgcolor=ft.Colors.ERROR)
                page.snack_bar.open = True
                page.update()
        except Exception as ex:
            print(f"Error in login_click: {ex}", flush=True)
            import traceback
            traceback.print_exc()

    def verify_2fa_click(e):
        print("Verify 2FA clicked", flush=True)
        code = code_field.value
        print(f"Verifying code: {code}", flush=True)
        if sec.verify_2fa(demo_secret, code):
            print("2FA valid. Navigating to home...", flush=True)
            page.snack_bar = ft.SnackBar(ft.Text("Login Successful!"), bgcolor=ft.Colors.GREEN)
            page.snack_bar.open = True
            page.update()
            page.go("/")
        else:
            page.snack_bar = ft.SnackBar(ft.Text("Invalid 2FA Code"), bgcolor=ft.Colors.ERROR)
            page.snack_bar.open = True
            page.update()

    # 2FA Dialog
    code_field = ft.TextField(label="Enter 2FA Code", text_align=ft.TextAlign.CENTER, width=200)
    
    def show_2fa_dialog():
        dlg = ft.AlertDialog(
            title=ft.Text("Two-Factor Authentication"),
            content=ft.Column([
                ft.Text("Enter the code from your Authenticator App"),
                ft.Text(f"Secret: {demo_secret}", size=12, color=ft.Colors.GREY_500, selectable=True),
                code_field
            ], height=150, tight=True),
            actions=[
                ft.TextButton("Verify", on_click=verify_2fa_click)
            ],
        )
        page.open(dlg)
        # page.dialog = dlg
        # dlg.open = True
        # page.update()

    user_field = ft.TextField(label="Username", prefix_icon=ft.Icons.PERSON)
    pass_field = ft.TextField(label="Password", password=True, can_reveal_password=True, prefix_icon=ft.Icons.KEY)

    return ft.View(
        "/login",
        controls=[
            ft.Container(
                content=ft.Column(
                    controls=[
                        ft.Icon(name=ft.Icons.LOCK_PERSON, size=64, color=ft.Colors.TEAL_300),
                        ft.Text("Welcome Back", size=32, weight=ft.FontWeight.BOLD),
                        ft.Text("Secure Money Tracker", size=16, color=ft.Colors.GREY_400),
                        
                        ft.Container(height=40),
                        
                        user_field,
                        pass_field,
                        
                        ft.Container(height=20),
                        
                        ft.ElevatedButton(
                            text="Login",
                            width=300,
                            height=50,
                            on_click=login_click,
                            style=ft.ButtonStyle(
                                shape=ft.RoundedRectangleBorder(radius=10),
                            )
                        ),
                        
                        ft.TextButton("Use Biometrics (Simulated)", icon=ft.Icons.FINGERPRINT, 
                                    on_click=lambda e: page.go("/")) # Bypass for demo
                    ],
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    alignment=ft.MainAxisAlignment.CENTER,
                ),
                alignment=ft.alignment.center,
                expand=True,
                padding=20
            )
        ]
    )
