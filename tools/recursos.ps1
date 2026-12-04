param([switch]$Descargar)
$ErrorActionPreference = 'Continue'
$root = Split-Path -Parent $PSScriptRoot
$source = 'C:\GitHub\Dashboard-PML-LEY-32416'
$parent = Split-Path -Parent $root
$sibling = Join-Path $parent 'Dashboard-PML-LEY-32416'
$files = @('img/portada/puente-vraem-fondo.png','img/logos/logo-pvdes.png','img/ui/peru-map.svg')
foreach($file in $files){
  $dest = Join-Path $root $file
  if(Test-Path $dest){continue}
  New-Item -ItemType Directory -Path (Split-Path -Parent $dest) -Force | Out-Null
  foreach($src in @($source,$sibling)){
    $candidate = Join-Path $src $file
    if(Test-Path $candidate){Copy-Item $candidate $dest -Force; Write-Host "Copiado: $file"; break}
  }
  if($Descargar -and !(Test-Path $dest)){
    try{Invoke-WebRequest -UseBasicParsing -TimeoutSec 30 -Uri ('https://gms-2026.github.io/Dashboard-PML-LEY-32416/'+$file) -OutFile $dest; Write-Host "Descargado: $file"}catch{Write-Warning "No se pudo descargar $file; se utilizara respaldo remoto."; if(Test-Path $dest){Remove-Item $dest -Force}}
  }
}
if($Descargar){
  foreach($level in @('departamento','provincia','distrito')){
    $file = $level+'_simplificado.geojson'
    $geo = Join-Path $root ('data/'+$file)
    $min = @{departamento=25;provincia=196;distrito=1800}[$level]
    if(Test-Path $geo){ try { $existing = Get-Content -Raw -Encoding UTF8 $geo | ConvertFrom-Json; if($existing.features.Count -ge $min){continue} } catch{}; Remove-Item $geo -Force }
    foreach($src in @($source,$sibling)){
      $candidate = Join-Path $src ('data/'+$file)
      if(Test-Path $candidate){Copy-Item $candidate $geo -Force; break}
    }
    if(Test-Path $geo){continue}
    $alt = @{departamento='departments';provincia='provinces';distrito='districts'}[$level]
    $sources = @('https://raw.githubusercontent.com/Rodasluis/Peru-maps/main/salida/'+$file; 'https://cdn.jsdelivr.net/gh/Rodasluis/Peru-maps@main/salida/'+$file; 'https://raw.githubusercontent.com/Rodasluis/Peru-maps/main/salida/'+$level+'.geojson'; 'https://raw.githubusercontent.com/axelrogg/peru-maps-geojson/master/'+$alt+'.geojson')
    foreach($url in $sources){
      try{
        Invoke-WebRequest -UseBasicParsing -TimeoutSec 90 -Uri $url -OutFile ($geo+'.tmp')
        $j = Get-Content -Raw -Encoding UTF8 ($geo+'.tmp') | ConvertFrom-Json
        if($j.features.Count -lt $min){throw 'Cartografia incompleta'}
        Move-Item ($geo+'.tmp') $geo -Force
        Write-Host ($level+': '+$j.features.Count+' poligonos.'); break
      }catch{Write-Warning ('No se pudo obtener: '+$url);Remove-Item ($geo+'.tmp') -ErrorAction SilentlyContinue}
    }
    if(!(Test-Path $geo)){Write-Warning ('Cartografia '+$level+' no disponible; la comparacion territorial seguira disponible.')}
  }
}
