# rohanarun/Super-1-Compact-Spline

## Resumen

Super-1 Compact-Spline es un modelo de lenguaje de investigación desarrollado por rohanarun que explora una alternativa estructural a las capas MLP densas de un transformer estilo modded-nanogpt. En concreto, sustituye cada matriz densa de la MLP por splines lineales por tramos de soporte compacto con dos nudos adyacentes y escalado bilateral por capa, lo que reduce el número de parámetros del tronco un 13,4 % (112,2 M frente a 123,6 M en el control denso de 12 capas) manteniendo o mejorando la pérdida de validación en FineWeb-10B.

El modelo emplea atención causal densa estándar (con caché KV convencional), RMSNorm, QK-Norm, RoPE, activación ReLU², residual de valor `v0`, skip `x0` con lambdas, logit softcap de 30,0 y entrenamiento con Muon + AdamW. La innovación principal es curar el colapso de base global de los splines B: al restringir cada capa a dos nudos adyacentes, el coseno absoluto medio de la base baja de 0,924 a 0,026 sin penalización de ortogonalidad.

Es relevante ahora porque demuestra, con controles negativos y tres semillas en la escala de ~19 M, que una parametrización funcional de pesos puede superar a un transformer denso de igual profundidad con menos parámetros de tronco. Además, la variante unificada combina splines compactos con un estado recurrente jerárquico de tres escalas temporales y atención de ventana deslizante (W=256), logrando un estado persistente O(1) de 2,89 MB. Es importante señalar que el repositorio de Hugging Face no incluye pesos entrenados `.safetensors`: contiene el paper, los JSON de benchmarks y las figuras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (RMSNorm, QK-Norm, RoPE, ReLU², residual de valor `v0`, skip `x0`, logit softcap 30,0) con MLP de pesos funcionales `CompactSplineLinear` (splines lineales por tramos de soporte compacto, 2 nudos, escalado bilateral) |
| Parametros totales | 112,2 M (variante `super1_112M_L16_k11`, 16 capas); 18,3 M (variante `super1_compact_L11_k7`, 11 capas) |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | 1024 tokens en el estudio de 124 M; 2048 y 4096 en los estudios de contexto largo; ventana deslizante de 256 en la variante unificada |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (entrenado sobre FineWeb, predominantemente inglés) |
| Licencia | MIT |
| Formato de pesos | No se publican pesos entrenados; el repositorio contiene paper, JSON de benchmarks y figuras |

## Arquitectura y entrenamiento

La arquitectura base es un transformer causal denso de tipo `modded-nanogpt`. La modificación central es `CompactSplineLinear`, que reemplaza los pesos densos de la MLP por una combinación de dos funciones base de spline B de soporte compacto con dos nudos adyacentes por capa, más un escalado de coordenadas bilateral por capa (`W_eff = diag(gamma_in) @ (w0 * B[k0] + w1 * B[k1]) @ diag(gamma_out)`). Esta expresión se precontrae una vez por capa, de modo que no añade FLOPs por token en la inferencia. El número de bases es configurable (`num_bases=7` en la variante de 19 M, `K=11` en la de 112 M) y los grupos de spline también (`num_groups=16`).

El entrenamiento se realizó sobre `HuggingFaceFW/fineweb` en una única época sin repetición, con optimizador Muon + AdamW. Los estudios principales son: 124 M de parámetros con 100 M de tokens en una NVIDIA L4 (`d=768`, `seq=1024`, semilla 73, n=1); ~19 M con 1,02 M y 3,07 M de tokens en tres semillas (`d=256`, `seq=512`); y contexto largo de 2K y 4K con 3,28 M de tokens. La variante unificada añade un estado recurrente jerárquico de tres escalas (`h_fast → h_seg → h_doc`, EMA causal FFT en FP32 exacto y paralelo) y atención de ventana deslizante de 256, lo que da un estado persistente constante de 2,89 MB independientemente de la longitud de contexto.

## Capacidades

- Modelado de lenguaje causal y generación de texto (preentrenamiento, sin ajuste instructivo documentado).
- Razonamiento y matemáticas: no se han documentado capacidades específicas más allá de la pérdida de modelado.
- Generación de código: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no documentadas; el corpus de entrenamiento es FineWeb.
- Capacidad especial: pesos funcionales mediante splines de soporte compacto con dos nudos, y en la variante unificada estado recurrente jerárquico O(1) con atención de ventana deslizante.
- Contexto largo: evaluado hasta 4096 tokens en los estudios de contexto largo.

## Casos de uso

- Investigación en parametrizaciones funcionales de pesos: el modelo sirve como referencia reproducible para estudiar si sustituir matrices densas por bases de spline reduce parámetros sin degradar la pérdida, gracias a los controles negativos y las tres semillas publicadas.
- Estudio de colapso de base en splines B: permite reproducir la métrica `mean_basis_abs_cos` (0,924 → 0,026) y analizar cómo la restricción a dos nudos adyacentes evita la degeneración de la base.
- Experimentos de eficiencia de estado en contexto largo: la variante unificada con estado persistente de 2,89 MB es adecuada para medir el coste de memoria de la caché KV frente a un estado recurrente O(1) en secuencias de 4K, 32K y 100K.
- Línea base para preentrenamiento a pequeña escala: con 18,3 M de parámetros y 5,43 M de parámetros de tronco, es viable entrenar en una sola GPU consumer o en una L4 para validar hipótesis de arquitectura antes de escalar.
- Ablaciones de atención: la comparación entre atención completa y ventana deslizante de 256 con y sin jerarquía recurrente permite aislar el efecto de cada componente sobre la perplejidad.
- Referencia metodológica para evaluación estricta: los JSON de benchmarks con entrenamiento de una época sin repetición y controles negativos sirven como plantilla de protocolo para evitar comparaciones sesgadas por repetición de datos.

## Benchmarks y rendimiento

Resultados publicados en la model card (FineWeb-10B, una época sin repetición):

| Estudio | Modelo | Parametros totales / tronco | Val CE | Test CE | Notas |
|---|---|---:|---:|---:|---|
| 124 M, 100 M tokens (`d=768`, `seq=1024`, L4, n=1) | `sota_124M_L12` (12L denso) | 123,6 M / 84,9 M | 3,8780 | 3,8563 | 35.733 tok/s |
| 124 M, 100 M tokens (control denso de igual profundidad) | `sota_112M_L16_pmatch` (16L denso) | 112,2 M / 73,5 M | 3,8781 | 3,8576 | La profundidad sola no aporta ganancia |
| 124 M, 100 M tokens (Super-1) | `super1_112M_L16_k11` (16L, K=11) | 112,2 M / 73,5 M (−13,4 % tronco) | 3,8512 | 3,8326 | −0,027 Val / −0,024 Test; \|cos\|=0,026 |
| ~19 M, 1,02 M tokens (`d=256`, `seq=512`, 3 semillas) | `super1_compact_L11_k7` vs. 8L/11L denso | 18,3 M / 5,43 M (−13,7 % vs. 8L) | 6,4969 | 6,3238 | 3/3 victorias emparejadas |
| ~19 M, 3,07 M tokens (`d=256`, `seq=512`, seed=73) | `super1_compact_L11_k7` vs. 8L/11L denso | 18,3 M / 5,43 M (−13,7 % vs. 8L) | 6,0060 | 5,8641 | Margen doble: −0,077 vs. 8L |
| Contexto largo 2K / 4K (`d=256`, 3,28 M tokens, L4) | `super1_L11_k7` vs. 8L/11L denso | 18,3 M / 5,43 M (−13,7 % vs. 8L) | 6,2288 / 6,3106 | 6,0951 / 6,1701 | Supera a ambos y más rápido que 11L denso |
| Piloto unificado Super-1, 4K (`d=256`, 3,28 M tokens, seed=73) | Estado jerárquico 3 escalas + SWA-256 + splines | No disponible / −8,8 % tronco | 6,0376 | 5,9040 | −0,306 Val / −0,298 Test frente a 8L con atención completa (6,3439 / 6,2021); −0,0105 Val frente a ablación sin jerarquía |

Control negativo: al añadir Causal Short-Conv (k=4) y skips U-Net a ambos modelos de 11 capas (3 semillas, `d=256`, 3,28 M tokens), el denso 11L supera a `super1_L11_k7` en ~0,012 nats (5,8865 frente a 5,8989 Test CE).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Por tamaño, la variante de 18,3 M de parámetros ocupa del orden de decenas de MB en FP32 (unos 73 MB para 18,3 M parámetros a 4 bytes), y la de 112,2 M alrededor de 450 MB en FP32 o ~224 MB en BF16.
- GPU recomendadas: los experimentos se ejecutaron en NVIDIA L4; las variantes de ~19 M y 112 M caben con holgura en cualquier GPU consumer moderna.
- Cabe en GPU consumer: sí, tanto la variante de 18,3 M como la de 112,2 M en RTX 3090, RTX 4090 o superiores.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; el código de referencia es `modeling_super1.py` con PyTorch (`Super1Config`, `Super1LM`).
- Latencia y throughput: 35.733 tok/s para `sota_124M_L12` en NVIDIA L4; no se publica throughput de las variantes Super-1, aunque la model card indica que la variante de contexto largo es más rápida que el denso de 11 capas.

## Comparativa con modelos similares

| Modelo | Parametros totales / tronco | Contexto | Val CE / Test CE (124 M, 100 M tok) | Licencia | Disponibilidad de pesos |
|---|---|---:|---:|---|---|
| `sota_124M_L12` (modded-nanogpt denso, 12L) | 123,6 M / 84,9 M | 1024 | 3,8780 / 3,8563 | No disponible | No disponible |
| `sota_112M_L16_pmatch` (denso, 16L) | 112,2 M / 73,5 M | 1024 | 3,8781 / 3,8576 | No disponible | No disponible |
| `super1_112M_L16_k11` (Super-1) | 112,2 M / 73,5 M | 1024 | 3,8512 / 3,8326 | MIT | No publicados |
| `super1_compact_L11_k7` (Super-1, ~19 M) | 18,3 M / 5,43 M | 512–4096 | 6,4969 / 6,3238 (1,02 M tok) | MIT | No publicados |

La comparación directa es con los controles densos del mismo estudio. No se dispone de comparación con modelos externos de la misma categoría (por ejemplo, GPT-2 pequeño o Pythia-160M) en la información proporcionada.

## Limitaciones y advertencias

- No se publican pesos entrenados: el repositorio contiene paper, JSON de benchmarks y figuras; no hay `.safetensors` ni otro formato de pesos descargable.
- El resultado a 124 M se obtuvo con una sola semilla (`seed=73`, n=1) en NVIDIA L4; la confirmación multi-semilla a 124 M, los entrenamientos de 500 M–1 B+ tokens y el entrenamiento multi-GPU a escala de 1 B son trabajo futuro.
- El control negativo muestra que, al añadir Causal Short-Conv y skips U-Net, el transformer denso supera a Super-1 en ~0,012 nats, por lo que la ventaja no es universal frente a todas las modificaciones arquitectónicas.
- No hay ajuste instructivo, RLHF ni DPO documentados: el modelo es de preentrenamiento y no está orientado a uso conversacional directo.
- No se documentan capacidades multilingües; el corpus es FineWeb, predominantemente en inglés.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible.
- La licencia MIT permite uso comercial, pero al no haber pesos publicados no es posible desplegar el modelo en producción tal como se distribuye.
- La variante unificada con estado recurrente jerárquico y SWA-256 se evaluó solo a ~19 M de parámetros y 4K de contexto; su comportamiento a mayor escala no está verificado.

## Enlaces

- Hugging Face: https://huggingface.co/rohanarun/Super-1-Compact-Spline
- Repositorio de código y evidencia: https://github.com/rohanarun/Super-1
- Paper (referenciado en la model card): `super1_compact_spline.pdf` dentro del repositorio de Hugging Face
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb
