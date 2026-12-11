param(
    [string]$PythonPath,
    [string]$Environment
)

$ports = @{
    development = 5000
    staging     = 5001
    production  = 5002
}

$port = $ports[$Environment]

if (-not $port) {
    Write-Error "Invalid environment: $Environment"
    exit 1
}

$deployDir = Join-Path $PWD "deployments\$Environment"

Write-Host "Starting $Environment application..."
Write-Host "Port: $port"

$env:APP_ENV = $Environment

$process = Start-Process `
    -FilePath $PythonPath `
    -ArgumentList "app.py" `
    -WorkingDirectory $deployDir `
    -PassThru `
    -WindowStyle Hidden

try {
    $healthy = $false

    for ($i = 1; $i -le 15; $i++) {
        Start-Sleep -Seconds 2

        try {
            $response = Invoke-RestMethod `
                -Uri "http://127.0.0.1:$port/health" `
                -TimeoutSec 3

            if ($response.status -eq "healthy" -and
                $response.environment -eq $Environment) {

                Write-Host "Health check successful!"
                Write-Host "Environment: $Environment"
                Write-Host "Status: $($response.status)"

                $healthy = $true
                break
            }
        }
        catch {
            Write-Host "Waiting for application... Attempt $i"
        }

        if ($process.HasExited) {
            throw "Application stopped unexpectedly."
        }
    }

    if (-not $healthy) {
        throw "Health check failed for $Environment."
    }
}
finally {
    if (-not $process.HasExited) {
        Stop-Process -Id $process.Id -Force
        Write-Host "Test application stopped."
    }
}
