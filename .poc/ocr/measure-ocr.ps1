#Requires -Version 5.1
# Local synthetic PNG only. No file input, persisted image or network request.
Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName System.Drawing
Add-Type -AssemblyName System.Runtime.WindowsRuntime
$ocrType = [Windows.Media.Ocr.OcrEngine, Windows.Foundation, ContentType=WindowsRuntime]
$resultType = [Windows.Media.Ocr.OcrResult, Windows.Foundation, ContentType=WindowsRuntime]
$decoderType = [Windows.Graphics.Imaging.BitmapDecoder, Windows.Foundation, ContentType=WindowsRuntime]
$bitmapType = [Windows.Graphics.Imaging.SoftwareBitmap, Windows.Foundation, ContentType=WindowsRuntime]
$language = [Windows.Globalization.Language, Windows.Globalization, ContentType=WindowsRuntime]::new('en-US')
$asTask = [System.WindowsRuntimeSystemExtensions].GetMethods() | Where-Object {
    $_.Name -eq 'AsTask' -and $_.IsGenericMethod -and
    $_.GetParameters().Count -eq 1 -and
    $_.GetParameters()[0].ParameterType.Name -eq 'IAsyncOperation`1'
}

function Receive-OcrOperation {
    param($Operation, [type]$ResultType)
    $task = $asTask.MakeGenericMethod($ResultType).Invoke($null, @($Operation))
    return $task.GetAwaiter().GetResult()
}

$engine = $ocrType::TryCreateFromLanguage($language)
if ($null -eq $engine) { throw 'Local en-US recognizer unavailable.' }
$expected = 'ERR-48213'
$message = "Error $expected Connection failed"

foreach ($size in 24, 16, 11) {
    $image = [System.Drawing.Bitmap]::new(560, 80)
    $canvas = [System.Drawing.Graphics]::FromImage($image)
    $font = [System.Drawing.Font]::new('Segoe UI', $size, [System.Drawing.GraphicsUnit]::Pixel)
    $png = [System.IO.MemoryStream]::new()
    $stream = $null
    try {
        $canvas.Clear([System.Drawing.Color]::White)
        $canvas.TextRenderingHint = [System.Drawing.Text.TextRenderingHint]::AntiAliasGridFit
        $canvas.DrawString($message, $font, [System.Drawing.Brushes]::Black, 12, 20)
        $image.Save($png, [System.Drawing.Imaging.ImageFormat]::Png)
        $stream = [System.IO.WindowsRuntimeStreamExtensions]::AsRandomAccessStream($png)
        foreach ($run in 1..6) {
            $stream.Seek(0)
            $timer = [System.Diagnostics.Stopwatch]::StartNew()
            $decoder = Receive-OcrOperation ($decoderType::CreateAsync($stream)) $decoderType
            $bitmap = Receive-OcrOperation ($decoder.GetSoftwareBitmapAsync()) $bitmapType
            try {
                $decoded = $timer.Elapsed.TotalMilliseconds
                $result = Receive-OcrOperation ($engine.RecognizeAsync($bitmap)) $resultType
                $timer.Stop()
                $text = $result.Text.Trim()
                [pscustomobject]@{
                    FontPx = $size
                    Run = $run
                    DecodedMs = [math]::Round($decoded, 3)
                    OcrMs = [math]::Round($timer.Elapsed.TotalMilliseconds - $decoded, 3)
                    TotalMs = [math]::Round($timer.Elapsed.TotalMilliseconds, 3)
                    Text = $text
                    ExactCode = ($text -split '\s+') -ccontains $expected
                    ExactLine = $text -ceq $message
                }
            } finally { $bitmap.Dispose() }
        }
    } finally {
        if ($null -ne $stream) { $stream.Dispose() }
        $png.Dispose()
        $font.Dispose()
        $canvas.Dispose()
        $image.Dispose()
    }
}
