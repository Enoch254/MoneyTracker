import flet as ft
from backend.database import DatabaseManager
from backend.security import SecurityManager
from backend.sms_engine import SMSParser

def HomeView(page: ft.Page):
    # Initialize Backend
    sec = SecurityManager("admin123")
    db = DatabaseManager(security_manager=sec)
    parser = SMSParser()
    
    # Mock Data Injection (for demo purposes, since we can't read real SMS)
    # In a real app, this would be a background service
    sample_sms = [
        "MPESA Confirmed. You have received Ksh5,000.00 from JOHN DOE on 1/12/25 at 10:00 AM",
        "MPESA Confirmed. Ksh450.00 sent to UBER KENYA on 1/12/25 at 11:30 AM",
        "MPESA Confirmed. Ksh2,500.00 sent to KPLC PREPAID for account 123456 on 1/12/25 at 12:00 PM",
        "Dear Customer, your loan balance of Ksh1,200 is overdue. Please pay immediately."
    ]
    
    # Process mock data if DB is empty
    if not db.get_all_transactions():
        for sms in sample_sms:
            data = parser.parse_message(sms)
            if data:
                db.add_transaction(data)

    def logout_click(e):
        page.go("/login")

    # Fetch Data
    transactions = db.get_all_transactions()
    
    # Calculate Balance
    balance = 0
    for t in transactions:
        if t['type'] == 'INCOME':
            balance += t['amount']
        elif t['type'] == 'EXPENSE':
            balance -= t['amount']

    # Build Transaction List
    tx_controls = []
    for t in transactions:
        icon = ft.Icons.ARROW_DOWNWARD if t['type'] == 'INCOME' else ft.Icons.ARROW_UPWARD
        color = ft.Colors.GREEN if t['type'] == 'INCOME' else ft.Colors.RED
        
        if t['type'] == 'DEBT_ALERT':
            icon = ft.Icons.WARNING
            color = ft.Colors.ORANGE
            title = "Debt Alert"
            subtitle = t['raw_text'][:30] + "..."
            amount_text = "Action Req"
        else:
            title = t.get('party', 'Unknown')
            subtitle = t.get('category', 'General')
            amount_text = f"{'+' if t['type'] == 'INCOME' else '-'} {t.get('amount', 0):,.2f}"

        tx_controls.append(
            ft.ListTile(
                leading=ft.Icon(icon, color=color),
                title=ft.Text(title, weight=ft.FontWeight.BOLD),
                subtitle=ft.Text(subtitle),
                trailing=ft.Text(amount_text, color=color, weight=ft.FontWeight.BOLD),
            )
        )

    return ft.View(
        "/",
        controls=[
            ft.AppBar(
                title=ft.Text("Dashboard"),
                center_title=True,
                bgcolor=ft.Colors.SURFACE_VARIANT,
                actions=[
                    ft.IconButton(ft.Icons.LOGOUT, on_click=logout_click)
                ]
            ),
            ft.Container(
                padding=20,
                content=ft.Column(
                    controls=[
                        ft.Card(
                            content=ft.Container(
                                content=ft.Column(
                                    [
                                        ft.Text("Total Balance", size=16),
                                        ft.Text(f"Ksh {balance:,.2f}", size=32, weight=ft.FontWeight.BOLD, color=ft.Colors.TEAL_300),
                                    ]
                                ),
                                padding=20,
                            )
                        ),
                        ft.Text("Recent Transactions", size=20, weight=ft.FontWeight.BOLD),
                        ft.Column(
                            controls=tx_controls,
                            scroll=ft.ScrollMode.AUTO,
                            height=400 # Limit height for scrolling
                        )
                    ]
                )
            )
        ],
        navigation_bar=ft.NavigationBar(
            destinations=[
                ft.NavigationDestination(icon=ft.Icons.HOME, label="Home"),
                ft.NavigationDestination(icon=ft.Icons.ANALYTICS, label="Analytics"),
                ft.NavigationDestination(icon=ft.Icons.WARNING, label="Debts"),
            ]
        )
    )
