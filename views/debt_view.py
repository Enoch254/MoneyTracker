import flet as ft
from backend.database import DatabaseManager
from backend.security import SecurityManager

def DebtView(page: ft.Page):
    sec = SecurityManager("admin123")
    db = DatabaseManager(security_manager=sec)
    
    transactions = db.get_all_transactions()
    debts = [t for t in transactions if t['type'] == 'DEBT_ALERT']

    debt_controls = []
    if not debts:
        debt_controls.append(
            ft.Container(
                content=ft.Column([
                    ft.Icon(ft.Icons.CHECK_CIRCLE, color=ft.Colors.GREEN, size=64),
                    ft.Text("No Debts Detected!", size=20)
                ], horizontal_alignment=ft.CrossAxisAlignment.CENTER),
                alignment=ft.alignment.center,
                padding=50
            )
        )
    else:
        for d in debts:
            debt_controls.append(
                ft.Card(
                    content=ft.Container(
                        content=ft.Column([
                            ft.Row([
                                ft.Icon(ft.Icons.WARNING, color=ft.Colors.ORANGE),
                                ft.Text("Debt Alert Detected", weight=ft.FontWeight.BOLD, color=ft.Colors.ORANGE)
                            ]),
                            ft.Text(d.get('raw_text', ''), size=14),
                            ft.Text(f"Detected: {d.get('created_at', 'Unknown')}", size=12, color=ft.Colors.GREY_500),
                            ft.OutlinedButton("Mark as Paid", icon=ft.Icons.CHECK)
                        ]),
                        padding=15
                    )
                )
            )

    return ft.View(
        "/debts",
        controls=[
            ft.AppBar(title=ft.Text("Debt Tracker"), center_title=True, bgcolor=ft.Colors.SURFACE_VARIANT),
            ft.Container(
                padding=20,
                content=ft.Column(
                    controls=[
                        ft.Text("Active Alerts", size=20, weight=ft.FontWeight.BOLD),
                        ft.Text("These items were detected from your messages.", size=12, color=ft.Colors.GREY_400),
                        ft.Container(height=20),
                        ft.Column(controls=debt_controls, scroll=ft.ScrollMode.AUTO)
                    ]
                )
            )
        ],
        navigation_bar=ft.NavigationBar(
            selected_index=2,
            destinations=[
                ft.NavigationDestination(icon=ft.Icons.HOME, label="Home"),
                ft.NavigationDestination(icon=ft.Icons.ANALYTICS, label="Analytics"),
                ft.NavigationDestination(icon=ft.Icons.WARNING, label="Debts"),
            ],
            on_change=lambda e: page.go("/") if e.control.selected_index == 0 else (page.go("/analytics") if e.control.selected_index == 1 else None)
        )
    )
