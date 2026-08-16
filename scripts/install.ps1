[CmdletBinding()]
param(
    [Parameter(ValueFromRemainingArguments = $true)]
    [string[]]$InstallerArgs
)

$ErrorActionPreference = "Stop"
$scriptPath = Join-Path $PSScriptRoot "install.py"

if (Get-Command python -ErrorAction SilentlyContinue) {
    & python $scriptPath @InstallerArgs
} elseif (Get-Command py -ErrorAction SilentlyContinue) {
    & py -3 $scriptPath @InstallerArgs
} elseif (Get-Command python3 -ErrorAction SilentlyContinue) {
    & python3 $scriptPath @InstallerArgs
} else {
    throw "Python 3 was not found on PATH."
}

exit $LASTEXITCODE
