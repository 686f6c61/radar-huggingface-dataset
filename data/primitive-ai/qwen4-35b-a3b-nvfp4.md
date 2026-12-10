# primitive-ai/Qwen4-35B-A3B-NVFP4

## Resumen

Qwen4-35B-A3B-NVFP4 es una cuantización de 4 bits de los expertos enrutados del modelo multimodal Qwen4-35B-A3B, publicada por el usuario primitive-ai. El modelo base lo desarrolla Qwen (Alibaba) y es un transformer de mezcla de expertos (MoE) con capacidades de imagen y texto, pensado para servir cargas de razonamiento, generación de código y tool calling en una sola GPU. Esta build reduce el peso de 113,65 GB (BF16) a 46,88 GB manteniendo el resto de tensores en BF16.

La innovación principal es el uso de NVFP4 (E2M1 con escala E4M3 por cada 16 valores y escala global FP32) en los 256 expertos enrutados de cada una de las 40 capas, con cuantización de activaciones a NVFP4 en tiempo de ejecución (W4A4). La tabla de embeddings n-gram de 20B parámetros se copia byte a byte desde la versión FP8 oficial. Esto permite desplegar el modelo en una única tarjeta de 96 GB con una ventana de 32.768 tokens y una reserva de KV cache de más de 4,4 millones de tokens.

La relevancia actual es práctica: ofrece 1.077 tok/s a concurrencia 32 y 148,1 tok/s en un solo stream en una RTX PRO 6000 Blackwell, frente a 700 y 139,0 del release BF16, con una deriva de solo +35,61×10⁻³ nats por token y un 93,5% de coincidencia top-1 respecto al original. Es una opción atractiva para producción con vLLM cuando el presupuesto de VRAM es limitado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe), 40 capas, 256 expertos enrutados por capa, expertos compartidos, hiperconexiones, capa MTP y encoder de visión |
| Parametros totales | 56.823.261.843 (según safetensors) |
| Parametros activos | 35B (denominación del modelo base); no se detalla el desglose exacto por token |
| Longitud de contexto | 32.768 tokens configurados en los benchmarks (soporta la ventana del modelo base, no confirmada explícitamente) |
| Tipos de cuantizacion | NVFP4 W4A4 en expertos enrutados; FP8 para la tabla n-gram; BF16 en atención, expertos compartidos, routers, hiperconexiones, capa MTP, embeddings, LM head y encoder de visión |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), compatible con vLLM |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 40 capas y 256 expertos enrutados por capa, complementados por expertos compartidos, routers, hiperconexiones y una capa MTP (multi-token prediction) para decodificación especulativa. Incluye un encoder de visión que habilita la modalidad image-text-to-text. La build NVFP4 no reentrena el modelo: cuantiza los pesos de los expertos enrutados a NVFP4 (E2M1 con escala E4M3 cada 16 valores y escala global FP32) y cuantiza las activaciones que entran en ellos a NVFP4 en runtime. El resto de tensores se mantiene en BF16 y es byte-idéntico al release oficial, salvo la tabla n-gram de 20B parámetros, copiada desde la versión FP8.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. La build cuantizada no añade entrenamiento; su única modificación técnica destacable es la actualización del 8 de diciembre de 2026, que incorpora los pesos MTP revisados de Qwen (commit e45bb95) para mejorar la velocidad de generación. Con especulación MTP de 3 tokens borrador, la build NVFP4A16 pasó de 249 a 295 tok/s en un solo stream y de 2.509 a 2.871 tok/s a concurrencia 32, con una media de tokens aceptados por paso de 2,5 a 2,8-2,9.

## Capacidades

- Generación de texto y razonamiento multi-paso con modo thinking activable.
- Comprensión de imágenes y texto (pipeline image-text-to-text) gracias al encoder de visión incluido en BF16.
- Tool calling y function calling, con parser `qwen4` y auto-tool-choice en vLLM.
- Razonamiento dividido (split reasoning) con parser `qwen4`.
- Decodificación especulativa mediante capa MTP (3 tokens borrador).
- Capacidades multilingües: no disponible el detalle de idiomas.
- Soporte de agentes y razonamiento multi-paso a través de tool calling y contexto largo.
- Generación de código y matemáticas: capacidades heredadas del modelo base, no cuantificadas en esta ficha.

## Casos de uso

- Atención al cliente automatizada: con 32.768 tokens de contexto y una reserva de KV cache de 4,4 millones de tokens en una tarjeta de 96 GB, el modelo puede gestionar conversaciones multi-turno largas y recuperar historial sin truncar.
- Generación de código en producción: el soporte de tool calling y el parser `qwen4` permiten integrarlo en pipelines de CI/CD para revisión de parches, generación de tests y llamadas a herramientas internas.
- Agentes autónomos multi-paso: la combinación de tool calling, modo thinking y MTP permite cadenas de razonamiento con llamadas a APIs externas, con 1.077 tok/s a concurrencia 32 para servir varios agentes en paralelo.
- Análisis de documentos con imágenes: al ser image-text-to-text, puede procesar capturas, diagramas o formularios escaneados junto con texto para extracción de datos estructurados.
- Asistente de razonamiento interno: el modo thinking con presupuesto de 16.384 tokens y una precisión de conocimiento de 92,7 en la suite de 1.170 ítems lo hace apto para tareas de análisis que requieren varios pasos.
- Despliegue en una sola GPU para equipos pequeños: con 46,88 GB cabe en una RTX PRO 6000 Blackwell de 96 GB y deja margen para KV cache, lo que reduce costes frente al release BF16 de 113,65 GB.
- Evaluación de modelos y benchmarking: la deriva medida (+35,61×10⁻³ nats/token) y la coincidencia top-1 del 93,5% permiten usarlo como referencia de cuantización en experimentos de compresión.

## Benchmarks y rendimiento

Datos medidos por el autor en una RTX PRO 6000 Blackwell (96 GB). La precisión proviene de una suite de conocimiento de 1.170 ítems y una de tool calling de 200 ítems, con temperature 0,6, top_p 0,95, top_k 20, thinking activo, presupuesto de 16.384 tokens y concurrencia 32. El throughput es 8K de entrada / 512 de salida, sin prefix cache, dos semillas por celda.

| Build | Formato | Tamano | Deriva (×10⁻³ nats/token) | Coincidencia top-1 | Conocimiento | Tool call | Abstain | Finished | tok/s @1 | tok/s @32 |
|---|---|---|---|---|---|---|---|---|---|---|
| Qwen4-35B-A3B BF16 (release Qwen) | BF16 | 113,65 GB | 0 (referencia) | 100% | 92,1 | 83,1 | 66,7 | 99,6% | 139,0 | 700 |
| Este repo | NVFP4 W4A4 expertos enrutados, tabla n-gram FP8, resto BF16 | 46,88 GB | +35,61 | 93,5% | 92,7 | 81,9 | 65,0 | 99,6% | 148,1 | 1.077 |
| NVFP4A16 | NVFP4 W4A16 expertos enrutados, tabla n-gram FP8, resto BF16 | 46,87 GB | +20,49 | 94,5% | 92,3 | 84,0 | 64,2 | 99,7% | 157,7 | 1.004 |
| Mixed NVFP4/FP8 | FP8 W8A8 expertos en capas 10-29, NVFP4 W4A16 en el resto, tabla n-gram FP8 | 53,98 GB | +11,37 | 95,1% | 92,4 | 82,7 | 63,3 | 99,8% | 157,6 | 961 |

El error estándar de la deriva sobre 400 trazas (142.894 tokens de completación) es de 2,11 para esta build. El tool calling se midió con tres ejecuciones por build.

## Requisitos de hardware

- VRAM estimada: 46,88 GB de pesos, más KV cache. Con ventana de 32.768 tokens en una tarjeta de 96 GB, la reserva de KV cache alcanza 4.434.027 tokens.
- GPU recomendadas: RTX PRO 6000 Blackwell (96 GB) es la plataforma validada por el autor. Cualquier GPU con al menos 48 GB de VRAM y soporte de NVFP4 en vLLM podría servir, aunque no se ha validado.
- GPU de consumo: no cabe en GPUs de consumo típicas de 24 GB (RTX 4090) por el tamaño de pesos; se requeriría una tarjeta profesional o de centro de datos.
- Despliegue: imagen `vllm/vllm-openai:qwen4`, con `--kv-cache-dtype nvfp4`, `--attention-config.indexer_kv_dtype fp8`, `--reasoning-parser qwen4`, `--tool-call-parser qwen4`, `--enable-auto-tool-choice` y `--speculative-config '{"method":"mtp","num_speculative_tokens":3}'`. La tabla n-gram se mantiene en memoria host por defecto (unos 20,5 GB).
- Latencia y throughput: 148,1 tok/s en un solo stream y 1.077 tok/s a concurrencia 32 en una RTX PRO 6000 Blackwell, sin MTP. Con MTP de 3 tokens borrador, la build NVFP4A16 alcanza 295 tok/s en un stream y 2.871 tok/s a concurrencia 32.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Deriva vs BF16 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este repo (NVFP4 W4A4) | 56,8B totales, 35B activos | 32.768 configurados | NVFP4 + BF16, 46,88 GB | +35,61×10⁻³ nats/token | Apache 2.0 | Hugging Face, vLLM |
| Qwen4-35B-A3B BF16 | 56,8B totales, 35B activos | 32.768 configurados | BF16, 113,65 GB | referencia | Apache 2.0 | Hugging Face |
| primitive-ai/Qwen4-35B-A3B-NVFP4A16 | 56,8B totales, 35B activos | 32.768 configurados | NVFP4 W4A16 + BF16, 46,87 GB | +20,49×10⁻³ nats/token | Apache 2.0 | Hugging Face, vLLM |
| primitive-ai/Qwen4-35B-A3B-mixed-NVFP4-FP8 | 56,8B totales, 35B activos | 32.768 configurados | FP8/NVFP4 mixto, 53,98 GB | +11,37×10⁻³ nats/token | Apache 2.0 | Hugging Face, vLLM |

## Limitaciones y advertencias

- La cuantización introduce una deriva de +35,61×10⁻³ nats por token respecto a BF16 y una coincidencia top-1 del 93,5%, lo que puede afectar a tareas sensibles a la precisión numérica.
- La puntuación de tool calling baja de 83,1 (BF16) a 81,9, y la de abstención de 66,7 a 65,0; en producción conviene monitorizar estos indicadores.
- Riesgo de alucinación inherente al modelo base; no se han publicado evaluaciones específicas de sesgo en esta build.
- Idiomas soportados no disponibles en la información proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los términos del modelo base Qwen4-35B-A3B.
- Requiere la imagen específica `vllm/vllm-openai:qwen4` y una GPU con soporte NVFP4; no es desplegable en GPUs de consumo de 24 GB.
- Si se descargó el repositorio antes del 8 de diciembre de 2026, hay que volver a descargar `rest-001.safetensors` para obtener los pesos MTP actualizados.
- La tabla n-gram de 20,5 GB se mantiene en memoria host por defecto, lo que exige RAM suficiente además de la VRAM.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/primitive-ai/Qwen4-35B-A3B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Versión FP8 del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Commit de pesos MTP actualizados: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb9529f2e6c3f4c2c91984926a3e1619f296d
- Build NVFP4A16: https://huggingface.co/primitive-ai/Qwen4-35B-A3B-NVFP4A16
- Build mixta NVFP4/FP8: https://huggingface.co/primitive-ai/Qwen4-35B-A3B-mixed-NVFP4-FP8
- Sitio del autor: https://primitive.com
