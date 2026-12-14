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

foreach ($size in 11) {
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
        $transform = [Windows.Graphics.Imaging.BitmapTransform,Windows.Foundation,ContentType=WindowsRuntime]::new()
        $transform.ScaledWidth = 1120
        $transform.ScaledHeight = 160
        $transform.InterpolationMode = [Windows.Graphics.Imaging.BitmapInterpolationMode,Windows.Foundation,ContentType=WindowsRuntime]::Linear
        $orientation = [Windows.Graphics.Imaging.ExifOrientationMode,Windows.Foundation,ContentType=WindowsRuntime]::IgnoreExifOrientation
        $color = [Windows.Graphics.Imaging.ColorManagementMode,Windows.Foundation,ContentType=WindowsRuntime]::DoNotColorManage
        # Alternate 1x and 2x decodes of the same PNG, drawn once above.
        foreach ($iteration in 0..11) {
            $scale = 1 + $iteration % 2
            $run = 1 + [int][math]::Floor($iteration / 2)
            $stream.Seek(0)
            $timer = [System.Diagnostics.Stopwatch]::StartNew()
            $decoder = Receive-OcrOperation ($decoderType::CreateAsync($stream)) $decoderType
            if ($scale -eq 1) {
                $bitmap = Receive-OcrOperation ($decoder.GetSoftwareBitmapAsync()) $bitmapType
            } else {
                $op = $decoder.GetSoftwareBitmapAsync(
                    $decoder.BitmapPixelFormat, $decoder.BitmapAlphaMode,
                    $transform, $orientation, $color)
                $bitmap = Receive-OcrOperation $op $bitmapType
            }
            try {
                $decoded = $timer.Elapsed.TotalMilliseconds
                $result = Receive-OcrOperation ($engine.RecognizeAsync($bitmap)) $resultType
                $timer.Stop()
                $text = $result.Text.Trim()
                [pscustomobject]@{
                    FontPx = $size
                    Scale = $scale
                    Width = $bitmap.PixelWidth
                    Height = $bitmap.PixelHeight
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
