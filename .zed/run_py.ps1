# Import root = first folder under the workspace root; keeps ZED_WORKTREE_ROOT itself as fallback.
$wt = $env:ZED_WORKTREE_ROOT
$f = $env:ZED_FILE
if (-not $wt -or -not $f -or -not $f.StartsWith($wt)) {
	$wt = (Get-Location).Path
}
if ($wt -and $f.StartsWith($wt)) {
	$rel = $f.Substring($wt.Length).Trim('\', '/')
	$first = $rel.Split([char[]]@('/', '\'))[0]
	$root = Join-Path $wt $first
	if (-not (Test-Path -LiteralPath $root -PathType Container)) { $root = $wt }
	if ($env:PYTHONPATH) { $env:PYTHONPATH = $root + [IO.Path]::PathSeparator + $wt + [IO.Path]::PathSeparator + $env:PYTHONPATH }
	else { $env:PYTHONPATH = $root + [IO.Path]::PathSeparator + $wt }
}
python $f
exit $LASTEXITCODE
