# Quick Wireshark Check Script
# Run this to verify your Wireshark setup

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Wireshark Configuration Check" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Check if Wireshark is installed
$wiresharkPath = "C:\Program Files\Wireshark\Wireshark.exe"
if (Test-Path $wiresharkPath) {
    Write-Host "✓ Wireshark is installed" -ForegroundColor Green
    $version = (Get-Item $wiresharkPath).VersionInfo.FileVersion
    Write-Host "  Version: $version" -ForegroundColor Gray
} else {
    Write-Host "✗ Wireshark NOT found at standard location" -ForegroundColor Red
    Write-Host "  Expected: $wiresharkPath" -ForegroundColor Gray
}

Write-Host ""

# Check if tshark is available (comes with Wireshark)
$tsharkPath = "C:\Program Files\Wireshark\tshark.exe"
if (Test-Path $tsharkPath) {
    Write-Host "✓ tshark is available" -ForegroundColor Green
} else {
    Write-Host "✗ tshark NOT found" -ForegroundColor Yellow
}

Write-Host ""

# Check for Npcap (the important one!)
$npcapPath = "C:\Windows\System32\Npcap"
if (Test-Path $npcapPath) {
    Write-Host "✓ Npcap is installed (REQUIRED)" -ForegroundColor Green
} else {
    Write-Host "✗ Npcap NOT found" -ForegroundColor Red
    Write-Host "  You need to install/reinstall Wireshark with Npcap!" -ForegroundColor Yellow
}

Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Network Interfaces Check" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# List network interfaces
Write-Host "Available Network Interfaces:" -ForegroundColor Yellow
Get-NetAdapter | Select-Object Name, Status, InterfaceDescription | Format-Table -AutoSize

Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Next Steps:" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "1. If Npcap is installed:" -ForegroundColor Green
Write-Host "   → You're ready! Open Wireshark and look for loopback adapter" -ForegroundColor Gray
Write-Host ""
Write-Host "2. If Npcap is NOT installed:" -ForegroundColor Yellow
Write-Host "   → Reinstall Wireshark from: https://www.wireshark.org/download.html" -ForegroundColor Gray
Write-Host "   → CHECK the box: 'Install Npcap'" -ForegroundColor Gray
Write-Host ""
Write-Host "3. You do NOT need USBPcap for this project!" -ForegroundColor Cyan
Write-Host ""
