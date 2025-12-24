import flet as ft
from views.login_view import LoginView
from views.home_view import HomeView
from views.analytics_view import AnalyticsView
from views.debt_view import DebtView

def main(page: ft.Page):
    page.title = "Secure Money Tracker"
    page.theme_mode = ft.ThemeMode.DARK
    page.padding = 0
    page.window_width = 400
    page.window_height = 800
    page.window_resizable = True  # Allow resizing for dev
    
    # Theme configuration for "Friendly & Welcoming" look
    page.theme = ft.Theme(
        color_scheme=ft.ColorScheme(
            primary=ft.Colors.TEAL_300,
            secondary=ft.Colors.PINK_300,
            background=ft.Colors.GREY_900,
            surface=ft.Colors.GREY_800,
        )
    )

    def route_change(route):
        print(f"Route changed to: {page.route}", flush=True)
        page.views.clear()
        
        # Route: Login
        if page.route == "/login":
            print("Loading LoginView...", flush=True)
            try:
                page.views.append(LoginView(page))
                print("LoginView appended.", flush=True)
            except Exception as e:
                print(f"Error loading LoginView: {e}", flush=True)
                import traceback
                traceback.print_exc()
            
        # Route: Home
        elif page.route == "/":
            page.views.append(HomeView(page))
            
        # Route: Analytics
        elif page.route == "/analytics":
            page.views.append(AnalyticsView(page))
            
        # Route: Debts
        elif page.route == "/debts":
            page.views.append(DebtView(page))
            
        page.update()

    def view_pop(view):
        page.views.pop()
        top_view = page.views[-1]
        page.go(top_view.route)

    page.on_route_change = route_change
    page.on_view_pop = view_pop
    
    # Start at login
    page.go("/login")

if __name__ == "__main__":
    print("Starting Money Tracker App...")
    try:
        # Launch in browser to avoid window visibility issues
        ft.app(target=main, view=ft.AppView.WEB_BROWSER)
        print("App finished successfully.")
    except Exception as e:
        print(f"App crashed: {e}")
        import traceback
        traceback.print_exc()
