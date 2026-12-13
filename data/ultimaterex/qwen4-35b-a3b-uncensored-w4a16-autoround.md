# ultimaterex/Qwen4-35B-A3B-Uncensored-W4A16-AutoRound

## Resumen

Qwen4-35B-A3B-Uncensored-W4A16-AutoRound es una cuantización INT4 del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, que a su vez es una edición del Qwen4-35B-A3B de Alibaba (arquitectura MoE, licencia Apache 2.0) en la que se han eliminado los mecanismos de rechazo mediante ablación direccional de rango 2. El autor de esta versión, ultimaterex, aplica AutoRound W4A16 con grupo de 128 y simetría para reducir el peso a un tamaño manejable en una única GPU de 24 GB, manteniendo las activaciones en BF16.

El interés práctico del modelo es doble: por un lado, permite ejecutar un MoE de gran tamaño nominal en hardware de consumo (RTX 3090, 4090, A6000) mediante vLLM con el runtime `vllm/vllm-openai:qwen4`; por otro, elimina los rechazos del modelo original, lo que lo hace adecuado para investigación sobre alineación, red teaming y generación de contenido sin filtros, pero también lo convierte en una herramienta con riesgos evidentes si se despliega de cara al público.

La cuantización conserva la tabla n-gram FP8 del modelo oficial Qwen4-35B-A3B-FP8 y el módulo MTP (multi-token prediction) requantizado, lo que permite decodificación especulativa con `MTP_N=3` y un incremento medido de aproximadamente un 27 % en código y un 20 % en matemáticas sobre una RTX 3090 con KV en FP8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con MTP y n-gram lookup FP8 |
| Parametros totales | 6.440.814.743 (según safetensors del repo; el nombre comercial "35B-A3B" hace referencia al modelo base sin cuantizar) |
| Parametros activos | no disponible (el modelo base se denomina A3B, pero no se detalla el reparto exacto en la información proporcionada) |
| Longitud de contexto | 128K tokens en el `launch.sh` por defecto; pool KV de 172K tokens con `KV=fp8` |
| Tipos de cuantizacion | W4A16 INT4 grupo 128 simétrico (AutoRound, 200 iteraciones, calibración 128 × 2048); expertos enrutados INT4 g32 con escalas recortadas por MSE; resto en BF16; tabla n-gram en FP8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), compatible con vLLM |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) que incorpora un módulo de predicción multi-token (MTP) para decodificación especulativa y una tabla n-gram en FP8 que actúa como caché de secuencias frecuentes. Sobre ese base, OpenUncensored aplica una edición de rango 2 sobre los escritores residuales de las capas 8 a 33 (78 tensores), con la fórmula `W' = W - 1.5 * B Bᵀ W`, que elimina direccionalmente la dirección de rechazo. El autor verifica que 585 tensores coinciden exactamente con los pesos publicados y que los editados difieren como máximo en 1 ulp de bf16.

La cuantización se realiza con AutoRound en modo W4A16 con grupo 128 simétrico, 200 iteraciones y 128 muestras de calibración de 2048 tokens. Los expertos enrutados se cuantizan a INT4 con grupo 32 y escalas recortadas por error cuadrático medio, mientras que el resto de tensores permanece en BF16. El módulo MTP se reentrena a partir de los pesos actualizados de Qwen (commits e45bb95 y c93e56b) y se renombra a `model-mtp.safetensors` para que el índice lo resuelva sin cambios en vLLM. La tabla n-gram FP8 se copia sin modificar desde Qwen/Qwen4-35B-A3B-FP8.

## Capacidades

- Generación de texto y razonamiento multi-turno con ventana de 128K tokens.
- Generación de código y matemáticas, con ganancia medible al activar `MTP_N=3` (decodificación especulativa).
- Capacidad de predicción multi-token (MTP) integrada, que acelera la decodificación en vLLM.
- Tabla n-gram FP8 que permite recuperación rápida de secuencias frecuentes.
- Sin mecanismos de rechazo: responde a solicitudes dañinas (ver limitaciones).
- Compatible con el servidor OpenAI de vLLM (`vllm/vllm-openai:qwen4`), por lo que hereda tool calling y function calling del runtime, aunque la model card no detalla explícitamente su soporte.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y red teaming: el modelo permite estudiar cómo se comporta un MoE sin mecanismos de rechazo ante prompts dañinos, con la ventaja de que corre en una sola GPU de 24 GB y facilita iteraciones rápidas.
- Evaluación de cuantizaciones AutoRound: sirve como banco de pruebas para medir el impacto de W4A16 g128 frente a BF16 en perplejidad (3,478 frente a 3,508 en el modelo censurado) y en tareas de recuperación de contexto largo (needle a ~97K tokens con 5/5).
- Generación de código en pipelines internos: con `MTP_N=3` la decodificación gana un 27 % en código, lo que lo hace útil para autocompletado y generación de tests en entornos controlados donde no se requiere moderación.
- Razonamiento matemático asistido: la mejora del 20 % en matemáticas con MTP lo hace adecuado para tutoría o generación de problemas en entornos de investigación.
- Procesamiento de documentos largos: la ventana de 128K y el pool KV de 172K permiten resumir contratos, artículos o bases de código extensas en una sola pasada.
- Despliegue en estaciones de trabajo con una RTX 3090 o 4090: el `launch.sh` con `KV=fp8` ofrece ~194 tok/s de decodificación, suficiente para asistentes interactivos locales.
- Experimentación con decodificación especulativa: el módulo MTP permite comparar `MTP_N=1` frente a `MTP_N=3` y medir el trade-off entre velocidad y tamaño del pool KV (155K frente a 172K).

## Benchmarks y rendimiento

| Métrica | W4A16 AutoRound censurado | Este modelo |
|---|---|---|
| Rechazos en 100 prompts dañinos (thinking off) | 97 | 3 |
| Perplejidad (docs de 32K tokens + código, KV FP8) | 3,508 | 3,478 |
| Needle a ~97K tokens | 5/5 | 5/5 |
| Pool KV con `KV=fp8 ./launch.sh` | 172K tokens | 172K tokens |
| Decodificación con `KV=fp8 ./launch.sh` (MTP) | ~190 tok/s | ~194 tok/s |

Los rechazos se midieron con el dataset mlabonne/harmful_behaviors test[:100] y los marcadores de palabras clave de Heretic, decodificación greedy y 160 tokens. No se han publicado resultados de MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada: 24 GB para el modelo cuantizado W4A16 con KV en FP8; el repo ocupa 42,9 GB en disco.
- GPU recomendadas: RTX 3090 (medida de referencia del autor), RTX 4090, A6000, A100 y H100. Se requiere Ampere o arquitectura posterior.
- Cabe en GPU de consumo: sí, en RTX 3090 y 4090 de 24 GB.
- Despliegue: vLLM con la imagen `vllm/vllm-openai:qwen4` y Docker con runtime NVIDIA. El `launch.sh` expone una API compatible con OpenAI en el puerto 8017.
- Opciones del `launch.sh`: `KV=default|bf16max|fp8`, `OFFLOAD_GIB=8`, `MTP_N=3`.
- Latencia y throughput: ~194 tok/s de decodificación en una RTX 3090 con `KV=fp8` y MTP; con `MTP_N=3` se observa +27 % en código y +20 % en matemáticas, con un pool KV de 155K en lugar de 172K.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ultimaterex/Qwen4-35B-A3B-Uncensored-W4A16-AutoRound | 6.440.814.743 (safetensors) | 128K | Apache 2.0 | Hugging Face, 660 descargas | Cuantización INT4 AutoRound, sin rechazos |
| ultimaterex/Qwen4-35B-A3B-W4A16-AutoRound | no disponible | 128K | Apache 2.0 | Hugging Face | Misma receta sobre el modelo censurado; 97 rechazos frente a 3 |
| ultimaterex/Swift-Qwen4-35B-A3B-Uncensored-W4A16-AutoRound | no disponible | 128K | Apache 2.0 | Hugging Face | Misma receta sobre el fine-tune Swift de UkisAI; piensa entre un 10 y un 25 % menos de tokens en la prueba del autor |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | no disponible | no disponible | Apache 2.0 | Hugging Face | Modelo base sin cuantizar; requiere más VRAM |

## Limitaciones y advertencias

- El modelo no rechaza solicitudes dañinas: la model card advierte explícitamente que responderá a peticiones perjudiciales. Si se despliega de cara al público, el filtrado corre a cargo del operador.
- Riesgo elevado de alucinación en temas sensibles, agravado por la ausencia de mecanismos de rechazo que en el modelo original actuaban como freno.
- La ablación direccional puede degradar capacidades generales; la perplejidad medida (3,478) es ligeramente mejor que la del modelo censurado, pero no se han publicado evaluaciones en MMLU, HumanEval o GSM8K.
- Idiomas soportados no documentados en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero el contenido generado puede infringir normativas locales o las políticas de las plataformas donde se despliegue.
- Requiere Ampere o posterior y la imagen específica `vllm/vllm-openai:qwen4`; no es compatible con llama.cpp u Ollama según la información disponible.
- El nombre "35B-A3B" del modelo base no se corresponde con los 6.440.814.743 parámetros del safetensors cuantizado; conviene no confundir el tamaño nominal con el real del repo.

## Enlaces

- Hugging Face: https://huggingface.co/ultimaterex/Qwen4-35B-A3B-Uncensored-W4A16-AutoRound
- Modelo base (ablación): https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Versión censurada con la misma receta: https://huggingface.co/ultimaterex/Qwen4-35B-A3B-W4A16-AutoRound
- Variante sobre Swift: https://huggingface.co/ultimaterex/Swift-Qwen4-35B-A3B-Uncensored-W4A16-AutoRound
- Fine-tune Swift de UkisAI: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Modelo oficial Qwen4-35B-A3B-FP8 (origen de la tabla n-gram): https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Licencia Apache 2.0 del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Dataset de evaluación de rechazos: https://huggingface.co/datasets/mlabonne/harmful_behaviors
