import flet as ft
from backend.database import DatabaseManager
from backend.security import SecurityManager

def AnalyticsView(page: ft.Page):
    sec = SecurityManager("admin123")
    db = DatabaseManager(security_manager=sec)
    
    transactions = db.get_all_transactions()
    
    income = sum(t['amount'] for t in transactions if t['type'] == 'INCOME')
    expense = sum(t['amount'] for t in transactions if t['type'] == 'EXPENSE')
    
    # Avoid division by zero
    total = income + expense
    if total == 0:
        income_pct = 50
        expense_pct = 50
    else:
        income_pct = (income / total) * 100
        expense_pct = (expense / total) * 100

    chart = ft.PieChart(
        sections=[
            ft.PieChartSection(
                income_pct,
                title=f"{income_pct:.0f}%",
                title_style=ft.TextStyle(size=16, color=ft.Colors.WHITE, weight=ft.FontWeight.BOLD),
                color=ft.Colors.TEAL_300,
                radius=100,
            ),
            ft.PieChartSection(
                expense_pct,
                title=f"{expense_pct:.0f}%",
                title_style=ft.TextStyle(size=16, color=ft.Colors.WHITE, weight=ft.FontWeight.BOLD),
                color=ft.Colors.PINK_300,
                radius=100,
            ),
        ],
        sections_space=0,
        center_space_radius=40,
        expand=True,
    )

    return ft.View(
        "/analytics",
        controls=[
            ft.AppBar(title=ft.Text("Analytics"), center_title=True, bgcolor=ft.Colors.SURFACE_VARIANT),
            ft.Container(
                padding=20,
                content=ft.Column(
                    controls=[
                        ft.Text("Income vs Expense", size=20, weight=ft.FontWeight.BOLD),
                        ft.Container(height=300, content=chart),
                        ft.Row(
                            controls=[
                                ft.Container(width=16, height=16, bgcolor=ft.Colors.TEAL_300),
                                ft.Text("Income"),
                                ft.Container(width=16, height=16, bgcolor=ft.Colors.PINK_300),
                                ft.Text("Expense"),
                            ],
                            alignment=ft.MainAxisAlignment.CENTER,
                        ),
                        ft.Divider(),
                        ft.Text(f"Total Income: Ksh {income:,.2f}", color=ft.Colors.TEAL_300),
                        ft.Text(f"Total Expense: Ksh {expense:,.2f}", color=ft.Colors.PINK_300),
                    ],
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER
                )
            )
        ],
        navigation_bar=ft.NavigationBar(
            selected_index=1,
            destinations=[
                ft.NavigationDestination(icon=ft.Icons.HOME, label="Home"),
                ft.NavigationDestination(icon=ft.Icons.ANALYTICS, label="Analytics"),
                ft.NavigationDestination(icon=ft.Icons.WARNING, label="Debts"),
            ],
            on_change=lambda e: page.go("/") if e.control.selected_index == 0 else (page.go("/debts") if e.control.selected_index == 2 else None)
        )
    )
