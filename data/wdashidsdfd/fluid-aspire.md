# wdashidsdfd/Fluid-ASPIRE

## Resumen

Fluid-ASPIRE es un framework de programación de pesos en espacio de pesos (weight-space programming) orientado a la simulación de dinámica de fluidos computacional (CFD) y gestión térmica. Lo desarrolla el usuario wdashidsdfd y se publica bajo licencia MIT. El modelo se presenta como una familia que agrupa dos variantes: Aero-ASPIRE (aerodinámica de perfiles alares) y Thermo-ASPIRE (refrigeración líquida de chips), cubriendo un total de siete pistas industriales en 2D y 3D.

La propuesta técnica central es un mecanismo de absorción de pesos en forma cerrada basado en el complemento de Schur, que según el autor no añade parámetros nuevos (`+0 Params`) y opera en tiempos de milisegundos (71-116 ms). El backbone es un U-FNO (UNet Fourier Neural Operator) con transformadas de Fourier complejas, y la cabeza de lectura emplea DCT-II ortonormal no periódica en 2D/3D con descomposición de Cholesky en el dominio real.

El modelo es relevante para investigadores que trabajan en operadores neuronales aplicados a CFD, ya que propone una vía de adaptación rápida a nuevos regímenes físicos sin reentrenamiento completo, con métricas de error muy bajas reportadas en escenarios fuera de distribución (OOD). El repositorio ocupa 3,5 GB e incluye datasets, checkpoints y un paquete de reproducción autocontenido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-FNO (UNet Fourier Neural Operator) con cabeza DCT-II y complemento de Schur |
| Parametros totales | no disponible (el autor indica `+0 Params` en la fase de absorción) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; resolución de malla 160×320 a 256×512 en 2D y 32×32×96 a 48×48×96 en 3D) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de física, no lingüístico) |
| Licencia | MIT |
| Formato de pesos | `.pt` (PyTorch) |

## Arquitectura y entrenamiento

El backbone es un U-FNO, es decir, una UNet con capas de Fourier Neural Operator que operan sobre campos complejos. Sobre esta base, la contribución del autor es una "cabeza de lectura" (readout head) basada en DCT-II ortonormal no periódica en 2D y 3D, combinada con una descomposición de Cholesky del complemento de Schur en el dominio real. Esta cabeza se resuelve en forma cerrada, sin gradientes, lo que explica el coste de 71-116 ms por absorción y la ausencia de parámetros nuevos.

El autor describe tres conjuntos de pesos "Bilevel Meta-DCT" además de siete checkpoints campeones por pista. El entrenamiento se realizó presumiblemente sobre los datasets incluidos en el repositorio (1,26 GB en archivos `.pt`), aunque la model card no detalla el número de tokens, la composición del dataset ni si hubo etapas de RLHF o DPO (no aplicables en este dominio). La innovación destacable es el uso del complemento de Schur como mecanismo de absorción de pesos en espacio de pesos, una técnica poco habitual en operadores neuronales para CFD.

## Capacidades

- Predicción de campos de velocidad (`u`), presión (`p`), temperatura (`T`) y temperatura máxima (`Tmax`) en dominios 2D y 3D.
- Cálculo de coeficientes aerodinámicos: sustentación (`CL`) y resistencia (`CD`) en perfiles alares y configuraciones de flap.
- Simulación de refrigeración líquida de chips en 2D y de microcanales en 3D, incluyendo caída de presión (`ΔP`).
- Adaptación rápida a nuevos regímenes físicos mediante absorción en espacio de pesos sin reentrenamiento (zero-shot sobre escenarios Hard-OOD).
- Cobertura de siete pistas industriales: chip cooling 2D, microcanal 3D, perfil alar Re=500, flap de tres elementos Re=1000, LES turbulento Re=5000, ala en flecha 3D y flap de alta sustentación 3D.
- No soporta tool calling, function calling, agentes ni capacidades multilingües (no es un modelo de lenguaje).
- No dispone de modo de razonamiento explícito ni etiquetas think.

## Casos de uso

- Diseño térmico de chips: Thermo-ASPIRE predice campos de temperatura y caída de presión en microcanales 3D (32×32×96) con error de `Tmax` de 0,37 °C, adecuado para iterar geometrías de disipadores antes de validar con CFD completo.
- Optimización aerodinámica de perfiles alares: Aero-ASPIRE evalúa `CL` y `CD` en configuraciones de flap de tres elementos Re=1000 con error de `CL` de 0,47 %, lo que permite explorar familias de geometrías en milisegundos.
- Análisis de alas en flecha 3D: con error de `u` de 0,62 % y `p` de 1,47 % en mallas 48×48×96, sirve para estudios paramétricos preliminares de aeronaves.
- Simulación de turbulencia LES Re=5000: el modelo reproduce campos de velocidad y presión en mallas 256×512 con error de `u` de 0,45 %, útil para cribado rápido de configuraciones antes de LES de alta fidelidad.
- Refrigeración líquida de centros de datos: la pista chip2d permite estimar `u`, `Tmax` y `ΔP` en régimen Hard-OOD sin datos de verdad, con errores por debajo del 0,5 %.
- Investigación en operadores neuronales: el paquete de reproducción (`schur_wsp/`) permite ejecutar la absorción de Schur en 30 s-2 min por pista, lo que facilita estudios comparativos de weight-space programming.
- Prototipado de gemelos digitales térmicos: la latencia de 71-116 ms por absorción hace viable integrar el modelo en bucles de control o monitorización casi en tiempo real.

## Benchmarks y rendimiento

Datos reportados por el autor sobre una RTX PRO 5000 de 72 GB, todos con `+0` parámetros en inferencia:

| Pista | Baseline (Geo-FNO/Transolver/Base) | Fluid-ASPIRE | Tiempo de absorción |
|---|---|---|---|
| Chip cooling 2D (24 Hard-OOD, sin verdad) | `u` 27,17 % / `Tmax` 41,16 °C / `ΔP` 30,89 % | `u` 0,43 % / `Tmax` 0,18 °C / `ΔP` 0,23 % | 72,3 ms |
| Microcanal 3D (32×32×96, sin verdad) | `u` 21,08 % / `Tmax` 7,55 °C | `u` 1,79 % / `T` 1,58 % / `Tmax` 0,37 °C | 95,9 ms |
| Perfil alar Re=500 (160×320) | `u` 4,99 % / `p` 13,59 % | `u` 0,21 % / `p` 0,73 % | 71,7 ms |
| Flap de tres elementos Re=1000 (192×384) | `u` 18,88 % / `CL` 60,41 % | `u` 0,58 % / `CL` 0,47 % / `CD` 0,24 % | 81,2 ms |
| LES turbulento Re=5000 (256×512) | `u` 10,52 % / `p` 28,70 % | `u` 0,45 % / `p` 1,01 % / `CD` 1,20 % | 75,6 ms |
| Ala en flecha 3D (48×48×96, sin verdad) | `u` 3,49 % / `p` 12,62 % | `u` 0,62 % / `p` 1,47 % | 116,6 ms |
| Flap de alta sustentación 3D (48×48×96, sin verdad) | `u` 7,81 % / `p` 26,70 % | `u` 1,30 % / `p` 3,80 % | 113,1 ms |

No se han publicado resultados de benchmarks estándar de NLP (MMLU, HumanEval, GSM8K) en la información disponible, ya que el modelo no es lingüístico.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio incluye checkpoints que suman 6,9 GB y datasets de 1,26 GB, por lo que se requiere al menos una GPU con capacidad para cargar los pesos `.pt` de cada pista individual.
- GPU de referencia usada por el autor: RTX PRO 5000 de 72 GB (Hangzhou).
- No hay datos publicados sobre si cabe en GPU de consumo (RTX 4090, 3090, etc.); por el tamaño de los checkpoints es plausible, pero no está confirmado.
- Opciones de despliegue: scripts PyTorch propios (`schur_wsp/run_wave6_aspire_v4_eb_loo_meta_dct.py`, `schur_v6_dual_eb_loo.py`, `schur_v7_pareto_eb_loo.py`, `run_wave7_aspire_v4_3d_eb_loo.py`). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 71-116 ms por absorción según pista (2D más rápida que 3D). Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / malla | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fluid-ASPIRE | U-FNO + Schur WSP | `+0` en absorción (backbone no especificado) | 160×320 a 256×512 (2D); 32×32×96 a 48×48×96 (3D) | MIT | Hugging Face |
| Geo-FNO | Fourier Neural Operator | no disponible | mallas 2D/3D variables | no disponible | paper/repo |
| Transolver | Transformer para PDEs | no disponible | mallas 2D/3D variables | no disponible | paper/repo |
| Base (U-FNO sin absorción) | U-FNO | no disponible | igual que Fluid-ASPIRE | no disponible | incluido en el repo |

La comparativa se limita a los baselines citados por el propio autor (Geo-FNO, Transolver, Base); no se dispone de datos independientes de otros operadores neuronales comparables en las mismas pistas.

## Limitaciones y advertencias

- Modelo de nicho: solo cubre las siete pistas de fluidos y térmica descritas; no es un modelo de propósito general ni lingüístico.
- Los resultados provienen exclusivamente del autor; no hay validación independiente ni revisión por pares de los benchmarks reportados.
- El repositorio tiene 0 descargas y 0 likes, lo que indica ausencia de adopción o verificación por la comunidad.
- La model card está mayoritariamente en chino; la documentación en inglés es limitada.
- Riesgo de sobreajuste a las condiciones de entrenamiento: aunque se reportan escenarios Hard-OOD, no se detalla la distribución exacta de los datos de entrenamiento.
- No se especifican sesgos, pero al ser un modelo físico-matemático el riesgo principal es la extrapolación fuera del régimen de Re o de geometría cubiertos.
- Licencia MIT permite uso comercial, pero la ausencia de garantías y de validación externa desaconseja su uso en producción crítica sin verificación propia.
- No hay información sobre robustness frente a mallas no estructuradas o condiciones de contorno no vistas.
- El paquete de reproducción depende de PyTorch, NumPy, SciPy, Matplotlib y Pillow; no se documentan versiones mínimas.

## Enlaces

- Hugging Face: https://huggingface.co/wdashidsdfd/Fluid-ASPIRE
- Paquete de reproducción: incluido en el repo como `Fluid_ASPIRE_Repro_Package.zip`
- Paper, blog, repositorio independiente o demo: no disponible en la información proporcionada.
