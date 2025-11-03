# ============================================================
# Script PowerShell: Subir proyecto a GitHub
# Autor: Fer (Webconceptos EIRL)
# Descripción: Automatiza la inicialización, commit y push
# ============================================================

# === CONFIGURACIÓN ===
$projectPath = "D:\PortfolioChatbotAI\PortfolioChatbotAI"
$repoURL      = "https://github.com/webconceptos/PortafolioPersonal-ChatBot.git"  
$commitMsg    = Read-Host "Mensaje del commit (por defecto: 'Actualización automática')"
if ([string]::IsNullOrWhiteSpace($commitMsg)) { $commitMsg = "Actualización automática" }

# === IR A LA CARPETA DEL PROYECTO ===
Set-Location $projectPath

# === INICIALIZAR GIT SI NO EXISTE ===
if (-not (Test-Path ".git")) {
    Write-Host "`n🚀 Inicializando nuevo repositorio..." -ForegroundColor Cyan
    git init
    git branch -M main
    git remote add origin $repoURL
} else {
    Write-Host "`n✅ Repositorio Git ya existente." -ForegroundColor Green
}

# === AGREGAR Y HACER COMMIT ===
Write-Host "`n📦 Agregando cambios al stage..." -ForegroundColor Yellow
git add .

Write-Host "`n🧾 Realizando commit..." -ForegroundColor Yellow
git commit -m $commitMsg

# === HACER PUSH AL REMOTO ===
Write-Host "`n🌐 Subiendo cambios a GitHub..." -ForegroundColor Cyan
git push -u origin main

# === MENSAJE FINAL ===
Write-Host "`n✅ Proyecto actualizado exitosamente en GitHub." -ForegroundColor Green
Write-Host "🌍 URL del repositorio: $repoURL`n"
