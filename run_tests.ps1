param([string]$Name = "run")

$stamp = Get-Date -Format "yyyy-MM-dd_HH-mm-ss"

# Запускаем тесты: отчёты в reports, лог консоли — в logs
pytest --alluredir="allure-results\$Name-$stamp" `
       --html="reports\pytest-report-$Name-$stamp.html" `
       --self-contained-html 2>&1 | Tee-Object -FilePath "logs\run-$Name-$stamp.log"

Write-Host ""
Write-Host "Отчёты сохранены:"
Write-Host "  reports\pytest-report-$Name-$stamp.html"
Write-Host "  allure-results\$Name-$stamp"
Write-Host "  logs\run-$Name-$stamp.log"