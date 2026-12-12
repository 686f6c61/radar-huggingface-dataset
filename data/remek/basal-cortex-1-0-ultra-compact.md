# Remek/basal-cortex-1.0-ultra-compact

## Resumen

`basal-cortex-1.0-ultra-compact` es un modelo derivado de `google/gemma-4-31B-it` (Apache-2.0) desarrollado por Remek, orientado a la toma de decisiones estructuradas sin generación de tokens libres. No es un modelo conversacional: su salida es una decisión tipada (elección entre hasta 255 opciones, sí/no, puntuación ordinal, etiquetado múltiple o acción con control de riesgo) en inglés y polaco. Se distribuye empaquetado en una cuantización física de 4,50 bits por peso (formato `Had.16.3 + A_16`), lo que reduce la huella en VRAM a 20,56 GiB listos para GPU.

El modelo emplea una arquitectura de transformer recurrente con profundidad en bucle (recurrent-depth / looped transformer): un bucle adaptativo de dos pasadas (`T=2`, umbral `τ = 0,88`) sobre una estructura `15 + 30×T + 15` capas, con atención de conjunto de trabajo sobre tokens activos y lectura dispersa de códigos de opción. Sobre el Gemma-4 base se añaden adaptadores `Pass2LoRA` y puertas de bucle, que se mantienen en 16 bits mientras las proyecciones internas del decodificador y la tabla de vocabulario quedan en la cuantización de 4,5 bpp.

Su relevancia actual es la combinación de un modelo de 31B de parámetros con una huella de despliegue apta para una sola GPU de 24 GB (Ampere, Ada, Hopper o Blackwell), manteniendo el 87,02 % de precisión en el Enterprise Decision Suite de 6.000 tareas y el 76,39 % en el General Suite de 21 benchmarks (83.227 tareas). Requiere exclusivamente el motor propietario `basal-engine >= 3.0.5`; no es compatible con vLLM, llama.cpp ni Ollama.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer recurrente con profundidad en bucle (looped transformer, recurrent-depth), estructura `15 + 30×T + 15`, bucle adaptativo de 2 pasadas |
| Parámetros totales | 16.783.397.180 |
| Parámetros activos | no disponible (no es MoE según la información proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4,50 bpp en formato físico `Had.16.3 + A_16` (root-lattice) para proyecciones internas y vocabulario; capas frontera 0 y 59, puertas de bucle y adaptadores `Pass2LoRA` en 16 bits; modos de servicio `--mode fast` y `--mode fp8` |
| Idiomas soportados | inglés (en), polaco (pl) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato físico `Had.16.3 + A_16`, 4,50 bpp) |
| Modelo base | google/gemma-4-31B-it |
| Librería / motor | `basal` / `basal-engine >= 3.0.5` (exclusivo) |
| Pipeline | text-classification |
| Tamaño del repositorio | 19,6 GB |
| VRAM lista en GPU | 20,56 GiB (pico 30,77 GiB a c=16) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-31B-it` y sustituye el decodificador estándar por un transformer recurrente con profundidad en bucle: un bloque de 30 capas se ejecuta repetidamente según un bucle adaptativo de dos pasadas (`T=2`) controlado por un umbral de confianza `τ = 0,88`, dentro de una estructura global de `15 + 30×T + 15` capas. La inferencia usa atención de conjunto de trabajo sobre tokens activos y una lectura dispersa de códigos de opción, de modo que el modelo no genera texto token a token sino que emite una decisión tipada directamente.

La cuantización es una innovación destacable: los pesos se almacenan en formato físico `Had.16.3 + A_16` de 4,50 bpp con rotación de activaciones Hadamard fusionada en Tensor Cores, GEMM `W4A16` con coalescencia L2, proyecciones QKV fusionadas y atención global bidireccional sin máscara. Esto permite cargar el modelo sin picos transitorios de memoria en 16 bits. Sobre el modelo base se añaden adaptadores `Pass2LoRA` y puertas de bucle en 16 bits. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. El modelo incluye una calibración conformal certificada (Clopper-Pearson) en `CALIBRATION.json` para el control de riesgo en decisiones de tipo `act`.

## Capacidades

- Toma de decisiones estructuradas tipadas: elección (`choice` hasta 255 opciones), binaria (`noul` sí/no), ordinal (`score`), multietiqueta (`multi`) y acción con control de riesgo (`act`).
- Decisión sin generación de tokens: salida directa de la etiqueta u opción, lo que reduce latencia y elimina riesgo de texto libre.
- Bucle adaptativo de dos pasadas con umbral de confianza para escalar cómputo en casos ambiguos.
- Calibración conformal para decisiones con control de riesgo estadístico.
- Capacidades multilingües limitadas a inglés y polaco.
- Clasificación de texto como pipeline declarado.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extenso en la información disponible.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo puede clasificar una incidencia entre hasta 255 categorías predefinidas (`choice`) en una sola pasada, con latencia p50 de 202,6 ms en peticiones cortas, adecuado para sistemas de triaje de alto volumen.
- Moderación de contenido binaria: usar la decisión `noul` (sí/no) con calibración conformal para aplicar umbrales de riesgo auditables en pipelines de revisión automatizada.
- Scoring ordinal de riesgo: emplear la salida `score` para asignar niveles ordenados (por ejemplo, criticidad de un cliente o severidad de un incidente) sin generar explicaciones libres.
- Etiquetado múltiple de documentos: la decisión `multi` permite asignar varias etiquetas simultáneas a un mismo texto, útil en clasificación de contratos o expedientes en inglés o polaco.
- Decisión de acción automatizada con control de riesgo: la salida `act` con calibración Clopper-Pearson permite activar o no una acción (por ejemplo, aprobar un pago o escalar un caso) con garantías estadísticas de error.
- Despliegue en edge o en una sola GPU de 24 GB: al caber en 20,56 GiB de VRAM, permite servir el modelo en estaciones de trabajo con RTX 4090 o A10G sin infraestructura multi-GPU, con 6,9 decisiones por segundo a concurrencia 16.
- Clasificación en tiempo real en entornos con presupuesto de memoria estricto: el arranque sin picos de 16 bits y el formato preempaquetado facilitan el escalado horizontal en contenedores con límite de 24 GiB.

## Benchmarks y rendimiento

Resultados medidos con `basal-engine 3.0.5` según la model card:

| Benchmark | Tareas | Resultado |
|---|---|---|
| Enterprise Decision Suite | 6.000 | 87,02 % |
| Enterprise Core Track | no disponible | 90,36 % |
| 21-Benchmark General Suite | 83.227 | 76,39 % |
| Throughput (c=16) | — | 6,9 dec/s |
| Latencia p50 (petición corta) | — | 202,6 ms |
| Latencia p50 (global) | — | 1.038,5 ms |
| Latencia p95 | — | 2.097,8 ms |

Comparativa de la línea `basal-cortex-1.0` (mismas condiciones de motor):

| Modelo | Precisión y modo | Tamaño repo | Enterprise (6.000) | Core Track | General Suite | Throughput c=16 | VRAM lista |
|---|---|---|---|---|---|---|---|
| basal-cortex-1.0-max (12B) | 16-bit Adaptive Loop | 24,5 GB | 78,73 % | 84,25 % | 71,63 % | 14,8 dec/s | 34,4 GiB |
| basal-cortex-1.0-edge (12B Edge) | Edge Adaptive Loop fp8 | 26,6 GB | 78,59 % | 84,07 % | 71,32 % | 11,0 dec/s | 13,3 GiB |
| basal-cortex-1.0-expert (26B MoE) | 16-bit Adaptive Loop | 50,8 GB | 81,66 % | 85,15 % | 73,97 % | 18,8 dec/s | 48,8 GiB |
| basal-cortex-1.0-expert-edge (26B MoE Edge) | Edge Adaptive Loop fp8 | 51,0 GB | 81,27 % | 84,85 % | 73,76 % | 24,4 dec/s | 35,1 GiB |
| basal-cortex-1.0-ultra (31B) | 16-bit Adaptive Loop | 62,3 GB | 88,02 % | 91,42 % | 77,13 % | 5,9 dec/s | 84,9 GiB |
| basal-cortex-1.0-ultra-edge (31B Edge) | Edge Adaptive Loop fp8 | 68,2 GB | 88,13 % | 91,24 % | 77,19 % | 4,4 dec/s | 31,2 GiB |
| basal-cortex-1.0-ultra-compact (31B Compact) | 4,5-bpw Compact Loop | 19,6 GB | 87,02 % | 90,36 % | 76,39 % | 6,9 dec/s | 20,6 GiB |

## Requisitos de hardware

- VRAM lista en GPU: 20,56 GiB; pico medido a concurrencia 16: 30,77 GiB.
- Verificado bajo un techo estricto de 24,0 GiB de memoria de hardware.
- GPU compatibles: arquitecturas `sm_80+` (Ampere, Ada, Hopper, Blackwell). Por ejemplo, RTX 4090 (24 GB), RTX A10G, L4, A100, H100, RTX PRO 6000 Blackwell. Las medidas de la model card se tomaron en 1× NVIDIA RTX PRO 6000 Blackwell Max-Q (96 GB).
- Cabe en GPU de consumo con 24 GB de VRAM, como la RTX 4090, siempre que se respete el motor y el modo de servicio.
- Despliegue exclusivamente mediante `basal-engine >= 3.0.5` en GPU NVIDIA, con `--mode fast` (por defecto en CUDA) o `--mode fp8`. No es compatible con vLLM, llama.cpp, Ollama ni TGI según la información disponible.
- Throughput: 6,9 decisiones/s a c=16; latencia p50 de 202,6 ms en peticiones cortas y 1.038,5 ms global; p95 de 2.097,8 ms. Medido con 1.848 peticiones y 13.423 decisiones sin errores a c=16.
- La calibración conformal (`CALIBRATION.json`) se carga automáticamente sin variables de entorno.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enterprise (6.000) | General Suite | Licencia | Despliegue |
|---|---|---|---|---|---|---|
| basal-cortex-1.0-ultra-compact | 16,78 B | no disponible | 87,02 % | 76,39 % | Apache-2.0 | basal-engine, 24 GB GPU |
| basal-cortex-1.0-ultra | 31B (base) | no disponible | 88,02 % | 77,13 % | Apache-2.0 | basal-engine, 84,9 GiB VRAM |
| basal-cortex-1.0-ultra-edge | 31B Edge | no disponible | 88,13 % | 77,19 % | Apache-2.0 | basal-engine fp8, 31,2 GiB VRAM |
| basal-cortex-1.0-expert | 26B MoE | no disponible | 81,66 % | 73,97 % | Apache-2.0 | basal-engine, 48,8 GiB VRAM |

Frente a `basal-cortex-1.0-ultra`, la versión compact pierde 1,00 puntos en Enterprise y 0,74 en General Suite, pero reduce la VRAM de 84,9 a 20,6 GiB y el tamaño de descarga de 62,3 a 19,6 GB, además de mejorar el throughput de 5,9 a 6,9 dec/s. Frente a `ultra-edge` (fp8), la compact es más pequeña en VRAM (20,6 frente a 31,2 GiB) y más rápida (6,9 frente a 4,4 dec/s), con una precisión ligeramente inferior. No se dispone de comparación con modelos externos a la familia en la información proporcionada.

## Limitaciones y advertencias

- El modelo no es un generador de texto libre: solo emite decisiones tipadas. No sirve para chat, redacción, resumen ni generación de código.
- Idiomas limitados a inglés y polaco; no hay soporte declarado de castellano.
- Dependencia total de `basal-engine >= 3.0.5` en GPU NVIDIA `sm_80+`; no funciona con motores estándar del ecosistema (vLLM, llama.cpp, Ollama, TGI).
- No se documenta la longitud de contexto soportada, lo que impide planificar entradas largas con garantías.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación externa de la comunidad.
- Riesgo de alucinación no evaluado en la información disponible; al ser un clasificador de decisiones, el riesgo se traslada a errores de clasificación, mitigables con la calibración conformal incluida.
- Sesgos conocidos no documentados en la información proporcionada.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base Gemma-4-31B-it puede estar sujeto a los términos de Google además de la licencia declarada; conviene verificar la licencia efectiva del modelo base antes de producción.
- El pico de VRAM a concurrencia 16 (30,77 GiB) supera el techo de 24 GiB; en GPUs de 24 GB hay que limitar la concurrencia o el tamaño de lote.
- Las cifras de precisión y latencia provienen exclusivamente de mediciones del autor con su propio motor; no hay replicación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Remek/basal-cortex-1.0-ultra-compact
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Modelo insignia de la familia: https://huggingface.co/Remek/basal-cortex-1.0-ultra
- Versión edge: https://huggingface.co/Remek/basal-cortex-1.0-ultra-edge
- Versión expert (26B MoE): https://huggingface.co/Remek/basal-cortex-1.0-expert
- Versión expert edge: https://huggingface.co/Remek/basal-cortex-1.0-expert-edge
- Versión max (12B): https://huggingface.co/Remek/basal-cortex-1.0-max
- Versión edge (12B): https://huggingface.co/Remek/basal-cortex-1.0-edge
- Modelo previo omni: https://huggingface.co/Remek/basal-omni-1.0-ultra
