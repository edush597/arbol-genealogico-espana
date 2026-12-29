# Lee una pagina de periodico con el lector de texto de Windows y guarda cada palabra con su sitio en la imagen.
# Uso: powershell -File localizar-en-imagen.ps1 salida.json pagina1.jpg pagina2.jpg ...
param([string]$Salida, [Parameter(ValueFromRemainingArguments=$true)][string[]]$Imagenes)
Add-Type -AssemblyName System.Runtime.WindowsRuntime
$null = [Windows.Media.Ocr.OcrEngine,Windows.Foundation,ContentType=WindowsRuntime]
$null = [Windows.Graphics.Imaging.BitmapDecoder,Windows.Foundation,ContentType=WindowsRuntime]
$null = [Windows.Storage.StorageFile,Windows.Storage,ContentType=WindowsRuntime]
$null = [Windows.Globalization.Language,Windows.Foundation,ContentType=WindowsRuntime]
$asTask = ([System.WindowsRuntimeSystemExtensions].GetMethods() | Where-Object { $_.Name -eq 'AsTask' -and $_.GetParameters().Count -eq 1 -and $_.GetParameters()[0].ParameterType.Name -eq 'IAsyncOperation`1' })[0]
function Wait-Op($op, $tipo) { $t = $asTask.MakeGenericMethod($tipo).Invoke($null, @($op)); $t.Wait(-1) | Out-Null; $t.Result }
$motor = [Windows.Media.Ocr.OcrEngine]::TryCreateFromUserProfileLanguages()
$todo = @{}
foreach ($i in $Imagenes) {
  $f = Wait-Op ([Windows.Storage.StorageFile]::GetFileFromPathAsync((Resolve-Path $i).Path)) ([Windows.Storage.StorageFile])
  $s = Wait-Op ($f.OpenAsync([Windows.Storage.FileAccessMode]::Read)) ([Windows.Storage.Streams.IRandomAccessStream])
  $d = Wait-Op ([Windows.Graphics.Imaging.BitmapDecoder]::CreateAsync($s)) ([Windows.Graphics.Imaging.BitmapDecoder])
  $b = Wait-Op ($d.GetSoftwareBitmapAsync()) ([Windows.Graphics.Imaging.SoftwareBitmap])
  $r = Wait-Op ($motor.RecognizeAsync($b)) ([Windows.Media.Ocr.OcrResult])
  $todo[[IO.Path]::GetFileName($i)] = @($r.Lines | ForEach-Object { $_.Words | ForEach-Object { ,@($_.Text, [int]$_.BoundingRect.X, [int]$_.BoundingRect.Y, [int]$_.BoundingRect.Width, [int]$_.BoundingRect.Height) } })
  $s.Dispose()
}
[IO.File]::WriteAllText($Salida, ($todo | ConvertTo-Json -Depth 5 -Compress), [Text.UTF8Encoding]::new($false))
"$($motor.RecognizerLanguage.LanguageTag): $($todo.Count) paginas"
