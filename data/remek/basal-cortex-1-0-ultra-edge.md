# Remek/basal-cortex-1.0-ultra-edge

## Resumen

`basal-cortex-1.0-ultra-edge` es la edición Edge en precisión mixta del modelo de 31B `basal-cortex-1.0-ultra`, desarrollado por Remek sobre el modelo base `google/gemma-4-31B-it`. No es un modelo generativo de texto libre, sino un modelo de clasificación y toma de decisiones estructuradas: produce decisiones tipadas (elección entre hasta 255 opciones, sí/no, puntuación ordinal, etiquetado múltiple y acciones con control de riesgo) sin generar tokens de texto intermedios. Está orientado a decisiones de alta criticidad en inglés y polaco.

La innovación principal es su bucle adaptativo recurrente de profundidad `15 + 30×T + 15` con `T=2` y umbral de salida `τ = 0.88`, junto con calibración conforme (conformal prediction) para controlar el riesgo de las decisiones. La edición Edge empaqueta los pesos en FP8 y certifica la calibración en ese modo, reduciendo la VRAM lista para GPU de 84,87 GiB a 31,17 GiB (un 63 % menos) manteniendo la precisión de la versión de 16 bits.

Es relevante porque demuestra que se puede servir un modelo de 31B con precisión de 16 bits en un presupuesto de memoria notablemente menor, a costa de throughput, y porque ataca un caso de uso (decisión estructurada con garantías de riesgo) poco cubierto por los LLM generativos convencionales. Requiere obligatoriamente el motor propietario `basal-engine >= 3.0.5` en modo `--mode fp8`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucle adaptativo recurrente (looped-transformer, recurrent-depth), derivado de gemma4_text |
| Parametros totales | 30.697.345.340 (aprox. 30,7B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (modo `--mode fp8` del motor); pesos empaquetados en precisión mixta; existe variante Compact de 4,5 bpp en la familia |
| Idiomas soportados | inglés (en), polaco (pl) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería `basal`) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-31B-it` y aplica una arquitectura de transformer con profundidad recurrente: un bucle adaptativo de la forma `15 + 30×T + 15` capas efectivas, donde `T=2` significa dos pasadas por el bloque recurrente. El número de iteraciones se decide dinámicamente según un umbral de salida `τ = 0.88`, de modo que las decisiones fáciles salen antes y las difíciles consumen más cómputo. La salida es una decisión tipada (choice, noul, score, multi, act) en lugar de texto generado.

La edición Edge elimina del checkpoint las partes multimodales no utilizadas del modelo base, sin alterar las probabilidades de respuesta, y aplica pesos en FP8 con su propia calibración conforme certificada (`CALIBRATION.fp8.json`). No se detalla en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La calibración conforme es la innovación técnica destacable: permite controlar el riesgo de las decisiones `act` de forma estadísticamente garantizada.

## Capacidades

- Clasificación y decisión estructurada tipada: elección entre hasta 255 opciones (`choice`), binaria sí/no (`noul`), puntuación ordinal (`score`), etiquetado múltiple (`multi`) y acción con control de riesgo (`act`).
- Decisiones sin generación de tokens de texto (zero-token-generation), lo que reduce latencia frente a un LLM generativo.
- Control de riesgo mediante calibración conforme (conformal prediction).
- Razonamiento multi-paso implícito a través del bucle recurrente adaptativo.
- Capacidades multilingües limitadas a inglés y polaco.
- No se indica soporte de tool calling, function calling, visión, audio ni modo thinking en la información disponible.

## Casos de uso

- Enrutamiento de tickets de soporte: clasificar cada ticket en una de hasta 255 categorías predefinidas con una sola decisión tipada, sin generar texto, lo que permite procesar grandes volúmenes con latencia controlada.
- Moderación de contenido binaria: aplicar el modo `noul` para aceptar o rechazar contenido con umbrales de riesgo calibrados, adecuado por su control de conformidad.
- Priorización ordinal de incidencias: usar `score` para asignar severidad en una escala ordenada (por ejemplo, de 1 a 5) a alertas de monitorización o incidencias de producción.
- Etiquetado múltiple de documentos: aplicar `multi` para asignar varias etiquetas simultáneas a registros en pipelines de datos, aprovechando que la salida es estructurada y no requiere post-procesado de texto.
- Decisión de acción automatizada con garantías: usar `act` en flujos donde una decisión errónea tiene coste (aprobación de crédito, bloqueo de cuentas), apoyándose en la calibración conforme para acotar el riesgo.
- Despliegue en infraestructura con VRAM limitada: servir el modelo en GPUs donde la versión de 16 bits (84,87 GiB) no cabe, gracias a los 31,17 GiB de VRAM lista en modo FP8.
- Clasificación bilingüe inglés-polaco: atender flujos de negocio en ambos idiomas con un único modelo.

## Benchmarks y rendimiento

Resultados medidos por el autor con `basal-engine 3.0.5` (no verificados de forma independiente):

| Modelo | Modo | Enterprise Decisions (6.000 tareas) | Enterprise Core Track | Suite general (21 benchmarks) | Throughput (c=16) | VRAM lista |
|---|---|---|---|---|---|---|
| basal-cortex-1.0-ultra-edge (31B Edge) | FP8, bucle adaptativo | 88,13 % | 91,24 % | 77,19 % | 4,4 dec/s | 31,17 GiB |
| basal-cortex-1.0-ultra (31B) | 16 bits, bucle adaptativo | 88,02 % | 91,42 % | 77,13 % | 5,9 dec/s | 84,87 GiB |
| basal-cortex-1.0-ultra (31B) | 16 bits, base T=1 | 87,83 % | 91,10 % | 76,84 % | 6,8 dec/s | 72,8 GiB |
| basal-cortex-1.0-ultra-compact (31B) | Compact 4,5 bpp | 87,02 % | 90,36 % | 76,39 % | 6,9 dec/s | 20,56 GiB |
| basal-omni-1.0-ultra (31B) | 16 bits, pasada única | 84,70 % | 88,07 % | 76,17 % | no disponible | ~68 GiB |

Latencia medida en 1× NVIDIA RTX PRO 6000 Blackwell Max-Q (96 GB), 1.848 peticiones y 13.423 decisiones, sin errores a concurrencia 16: p50 de 1.469,6 ms (247,4 ms en peticiones cortas), p95 de 3.205,6 ms, VRAM tras carga a c=16 de 80,50 GiB.

## Requisitos de hardware

- VRAM lista para GPU: 31,17 GiB en modo FP8 (frente a 84,87 GiB de la versión de 16 bits).
- VRAM tras carga con concurrencia 16: 80,50 GiB en la tarjeta de referencia de 96 GB; en GPUs menores hay que acotar memoria de KV/estado con `--max-len` y `--state-cache-gb`.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (medida por el autor); tarjetas con al menos 32 GiB de VRAM para la carga en reposo (A100 40 GB, H100, L40S 48 GB). No cabe en GPUs de consumo de 24 GB en esta edición.
- Despliegue: exclusivamente mediante `basal-engine >= 3.0.5` con `--mode fp8`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Throughput: 4,4 decisiones/s a c=16 (0,6 req/s); latencia p50 de 1.469,6 ms y p95 de 3.205,6 ms a un solo cliente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enterprise Decisions | Suite general | Licencia | VRAM lista |
|---|---|---|---|---|---|---|
| basal-cortex-1.0-ultra-edge | ~30,7B | no disponible | 88,13 % | 77,19 % | Apache-2.0 | 31,17 GiB |
| basal-cortex-1.0-ultra | ~31B | no disponible | 88,02 % | 77,13 % | Apache-2.0 | 84,87 GiB |
| basal-cortex-1.0-ultra-compact | ~31B | no disponible | 87,02 % | 76,39 % | Apache-2.0 | 20,56 GiB |
| basal-cortex-1.0-expert-edge (26B MoE) | 26B MoE | no disponible | 81,27 % | 73,76 % | Apache-2.0 | 35,1 GiB |

## Limitaciones y advertencias

- Requiere obligatoriamente `basal-engine >= 3.0.5` en modo `--mode fp8`; no es servible con motores estándar como vLLM, llama.cpp o TGI.
- Solo soporta inglés y polaco; no hay soporte declarado de castellano.
- No es un modelo generativo de texto libre: solo produce decisiones tipadas, lo que limita su uso a tareas de clasificación y decisión.
- Los benchmarks y métricas los publica el propio autor con su motor; no hay verificación independiente y el modelo tiene 0 descargas y 0 likes en Hugging Face.
- El throughput es bajo (4,4 decisiones/s a c=16), inferior al de la versión de 16 bits (5,9 dec/s).
- La VRAM tras carga con alta concurrencia (80,50 GiB) supera ampliamente la VRAM lista, por lo que el dimensionamiento debe considerar el estado en ejecución.
- Riesgo de alucinación y sesgos: no se documentan en la información disponible; al ser un clasificador, el riesgo se traslada a decisiones erróneas, mitigado parcialmente por la calibración conforme.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `google/gemma-4-31B-it`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Remek/basal-cortex-1.0-ultra-edge
- Modelo base 16 bits: https://huggingface.co/Remek/basal-cortex-1.0-ultra
- Variante Compact: https://huggingface.co/Remek/basal-cortex-1.0-ultra-compact
- Modelo previo omni: https://huggingface.co/Remek/basal-omni-1.0-ultra
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
