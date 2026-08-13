# Evidence

## Raw measurements

The raw runner writes [`outputs/raw_claims.json`](../../../outputs/raw_claims.json). The canonical run reports:

| Measurement | Values |
| --- | --- |
| Lloyd fixed fraction (`d=50,200,1000`) | `0.300, 0.967, 1.000` |
| Hartigan accuracy (`d=50,200,1000`) | `0.640, 0.690, 0.982` |
| Lloyd accuracy (`d=50,200,1000`) | `0.618, 0.563, 0.573` |
| Lloyd non-fixed fraction (`d=50,100,200,500,1000`) | `0.625, 0.175, 0.000, 0.000, 0.000` |
| Hartigan misclassification (`d=50,200,1000`) | `0.376, 0.280, 0.076` |
| One-sample persistence | high noise `1.000`; low noise `0.000` |
| Lloyd label changes (`d=50,200,1000`) | `0.055, 0.000, 0.000` |

## Source boundary

The paper snapshot is [`docs/paper.txt`](../../../docs/paper.txt). No official experiment code or real-data files are bundled, so the finite measurements come only from [`repro/src/core.py`](../../../repro/src/core.py) and [`repro/src/verify.py`](../../../repro/src/verify.py).
