# Run Server and Client for Testing
# This PowerShell script runs the server in background and then the client

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "CS 352 Project 1 - Test Runner" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Get the current directory
$projectDir = "d:\Code\Project-1-TCP-Socket-Programming-and-Packet-Capture\assignment1\assignment1"

# Check if files exist
if (-not (Test-Path "$projectDir\server.py")) {
    Write-Host "ERROR: server.py not found!" -ForegroundColor Red
    exit 1
}

if (-not (Test-Path "$projectDir\client.py")) {
    Write-Host "ERROR: client.py not found!" -ForegroundColor Red
    exit 1
}

if (-not (Test-Path "$projectDir\in-proj.txt")) {
    Write-Host "ERROR: in-proj.txt not found!" -ForegroundColor Red
    exit 1
}

Write-Host "Step 1: Starting server in background..." -ForegroundColor Yellow
# Start server in a new PowerShell window
$serverProcess = Start-Process powershell -ArgumentList "-NoExit", "-Command", "cd '$projectDir'; python server.py" -PassThru -WindowStyle Normal

Write-Host "Server started (Process ID: $($serverProcess.Id))" -ForegroundColor Green
Write-Host ""

# Wait for server to initialize
Write-Host "Step 2: Waiting 3 seconds for server to initialize..." -ForegroundColor Yellow
Start-Sleep -Seconds 3

Write-Host "Step 3: Running client..." -ForegroundColor Yellow
Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan

# Run client in current window
Set-Location $projectDir
python client.py

Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Step 4: Checking output file..." -ForegroundColor Yellow

if (Test-Path "$projectDir\out-proj.txt") {
    Write-Host "✓ out-proj.txt created successfully!" -ForegroundColor Green
    Write-Host ""
    Write-Host "Output file contents:" -ForegroundColor Cyan
    Write-Host "--------------------" -ForegroundColor Cyan
    Get-Content "$projectDir\out-proj.txt"
    Write-Host "--------------------" -ForegroundColor Cyan
    Write-Host ""
    
    # Compare with expected
    Write-Host "Expected output:" -ForegroundColor Cyan
    Write-Host "--------------------" -ForegroundColor Cyan
    Write-Host "GNIZAMA SI FORp SIHt ,AVe"
    Write-Host "RAEY NEVIG YNA NI NIW YLDRAH STEj"
    Write-Host "MADa M'i ,NEDe Ni MADAm"
    Write-Host "TROP DNA SSERDDA pi SDEEN TEKCOS A"
    Write-Host "--------------------" -ForegroundColor Cyan
} else {
    Write-Host "✗ out-proj.txt was NOT created!" -ForegroundColor Red
}

Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Testing complete!" -ForegroundColor Green
Write-Host "The server window is still open." -ForegroundColor Yellow
Write-Host "Press any key in the server window to close it." -ForegroundColor Yellow
Write-Host "========================================" -ForegroundColor Cyan
