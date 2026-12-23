# RedHatAI/Qwen4-35B-A3B-MXFP4xFP8

## Resumen

RedHatAI/Qwen4-35B-A3B-MXFP4xFP8 es una cuantización mixta MXFP4xFP8 del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por RedHatAI (Red Hat AI) el 22 de diciembre de 2026. El checkpoint mantiene la arquitectura original Qwen4MoeForConditionalGeneration, un transformer de mezcla de expertos (MoE) con 35.000 millones de parámetros totales y 3.000 millones activos, y acepta entradas de texto e imagen para producir texto.

El objetivo del checkpoint es reducir el peso en disco y la huella de memoria para servir el modelo en vLLM con menor coste, aplicando MXFP4 a los pesos de los expertos enrutados del backbone, FP8 a las capas lineales elegibles del backbone y a los expertos enrutados del MTP, cuantización dinámica FP8 a las activaciones y FP8 E4M3 a los 128 shards de embeddings n-gram PLE. El payload de tensores pasa de 113,6 GB en BF16 a 43,6 GB, con una recuperación media de precisión del 100,62% frente al modelo base BF16 en GPQA Diamond, MMLU y SWE-bench Verified.

Es relevante porque demuestra que una cuantización agresiva de 4 bits en los expertos puede conservar (e incluso mejorar ligeramente) el rendimiento del modelo original, lo que permite desplegar un MoE multimodal de 35B en infraestructura de una sola GPU con tensor-parallel-size 1 y decodificación especulativa MTP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4MoeForConditionalGeneration (transformer MoE multimodal, texto e imagen) |
| Parametros totales | 35B (según el nombre del modelo; recuento sin verificar) |
| Parametros activos | 3B (según el nombre del modelo; recuento sin verificar) |
| Longitud de contexto | no disponible (el recuento de tokens no aparece en la información proporcionada) |
| Tipos de cuantizacion | MXFP4 en expertos enrutados del backbone; FP8 en otras lineales del backbone y expertos MTP; FP8 dinámico en activaciones; FP8 E4M3 en embeddings PLE n-gram |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 106,7 GB; payload de tensores de 43,6 GB según el índice) |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos con 35B parámetros totales y 3B activos, capaz de procesar texto e imágenes. El checkpoint de RedHatAI no reentrena el modelo: aplica un esquema de cuantización mixta con LLM Compressor y compressed-tensors. Los expertos enrutados del backbone se cuantizan a MXFP4 mediante GPTQ con calibración iMatrix; el resto de capas lineales elegibles del backbone y los expertos enrutados del MTP se cuantizan a FP8 con RTN (round-to-nearest); las entradas cuantizadas se cuantizan dinámicamente a FP8; y los 128 shards de embeddings n-gram PLE se almacenan en FP8 E4M3 con una única escala FP32.

Una nota técnica relevante de la model card: una versión anterior aplicaba MXFP4xFP8 también a las capas no-expertas, pero al añadir la cuantización PLE la precisión caía lo suficiente como para requerir un rediseño. La solución fue mantener MXFP4 solo en los expertos enrutados y volver a FP8 en el resto de lineales no-expertas (menos del 5% del tamaño total), lo que eliminó la pérdida de precisión con un impacto despreciable en tamaño y velocidad.

El modelo incluye pesos MTP (multi-token prediction) para decodificación especulativa, que en el despliegue vLLM se activa con el método `mtp` y 3 tokens especulativos.

## Capacidades

- Generación de texto y razonamiento de varios pasos, con modo de razonamiento configurable mediante el parser `qwen4` de vLLM.
- Entrada multimodal de imagen y texto (pipeline `image-text-to-text`): el modelo acepta imágenes junto con texto y produce texto.
- Generación de código y resolución de tareas de ingeniería de software: el checkpoint reporta 375/500 casos resueltos en SWE-bench Verified.
- Razonamiento matemático y de conocimiento general: evaluado en GPQA Diamond y MMLU.
- Soporte de tool calling / function calling: vLLM expone `--enable-auto-tool-choice` y `--tool-call-parser qwen4`.
- Soporte de agentes y razonamiento multi-paso: el modelo genera secuencias largas (media de 40.792 tokens en SWE-bench, P95 de 88.550 tokens), lo que indica capacidad para trayectorias de agente extensas.
- Decodificación especulativa mediante MTP integrado.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con entradas de texto e imagen (por ejemplo, capturas de pantalla o fotos de productos) y tool calling para consultar sistemas internos, gracias a su naturaleza multimodal y al soporte de function calling en vLLM.
- Generación y revisión de código en producción: con 75,0% en SWE-bench Verified y soporte de tool calling, puede integrarse en pipelines de CI/CD para resolver issues, generar parches y ejecutar tareas de agente sobre repositorios.
- Asistentes de ingeniería con contexto largo: las trayectorias de SWE-bench alcanzan P95 de 88.550 tokens generados, lo que lo hace adecuado para agentes que leen y modifican múltiples ficheros en una sola sesión.
- Análisis de documentos con imágenes: al aceptar entradas image-text-to-text, sirve para extraer y razonar sobre información de capturas, diagramas o documentos escaneados combinados con texto.
- Razonamiento científico y técnico: con 85,35% en GPQA Diamond, es adecuado para asistentes de dominio que requieren razonamiento de varios pasos con verificación.
- Despliegue en una sola GPU con vLLM: el checkpoint está pensado para servirse con `--tensor-parallel-size 1`, caché KV en nvfp4 y decodificación especulativa MTP, lo que reduce el coste por instancia frente al BF16.
- Evaluación comparativa de cuantizaciones: sirve como referencia reproducible (script de cuantización incluido) para equipos que quieran validar recetas MXFP4xFP8 sobre sus propios modelos.

## Benchmarks y rendimiento

| Categoría | Benchmark | Qwen4-35B-A3B (BF16) | RedHatAI/Qwen4-35B-A3B-MXFP4xFP8 | Recuperación |
|---|---|---|---|---|
| Razonamiento | GPQA Diamond (0-shot, 198 preguntas) | 83,84% | 85,35% | 101,80% |
| Conocimiento | MMLU (5-shot CoT, 14.015 preguntas) | 90,47% | 90,27% | 99,78% |
| Código | SWE-bench Verified (500 casos) | 374/500 (74,8%) | 375/500 (75,0%) | 100,27% |

La media no ponderada de las tres ratios de recuperación es del 100,62%.

Tokens de salida generados (media y P95 por pregunta o caso, excluyendo tokens de entrada):

| Artefacto de evaluación | GPQA media | GPQA P95 | MMLU media | MMLU P95 | SWE-bench media | SWE-bench P95 |
|---|---:|---:|---:|---:|---:|---:|
| Qwen4-35B-A3B BF16 | 6.171,4 | 32.768,0 | 431,0 | 1.361,6 | 40.351,8 | 83.279,8 |
| RedHatAI/Qwen4-35B-A3B-MXFP4xFP8 | 6.239,0 | 32.768,0 | 414,8 | 1.340,3 | 40.792,1 | 88.550,5 |

La model card incluye además un gráfico de throughput cualitativo frente a latencia media por petición (SPEED-Bench) para el baseline BF16 y dos variantes MXFP4xFP8 con concurrencia de 1 a 128, pero no se proporcionan cifras numéricas de latencia o throughput en el texto.

## Requisitos de hardware

- VRAM estimada para inferencia: el payload de tensores en safetensors es de 43,6 GB, por lo que los pesos en memoria rondan los 44 GB; a ello hay que sumar la caché KV (configurada en nvfp4 en el ejemplo de vLLM) y buffers de activación. La información proporcionada no da una cifra cerrada de VRAM total.
- GPU recomendadas: el ejemplo oficial usa `--tensor-parallel-size 1`, lo que apunta a una sola GPU de gama alta con al menos 48 GB (por ejemplo, A6000, L40S, A100 80GB, H100); no se especifican modelos concretos en la información proporcionada.
- Cabe en GPU consumer: no disponible; el tamaño de pesos (~44 GB) excede la VRAM de las RTX 4090 (24 GB) y RTX 5090 (32 GB) en una sola tarjeta.
- Opciones de despliegue: vLLM es el motor documentado, con `--trust-remote-code`, `--enable-prefix-caching`, `--kv-cache-dtype nvfp4`, `--attention-config.indexer_kv_dtype fp8`, `--enable-auto-tool-choice`, `--tool-call-parser qwen4`, `--reasoning-parser qwen4` y `--speculative-config '{"method":"mtp","num_speculative_tokens":3,"index_share_for_mtp_iteration":true}'`. También es compatible con transformers (librería declarada) y con el ecosistema compressed-tensors. No se mencionan llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no se publican cifras numéricas; solo el gráfico cualitativo de SPEED-Bench con concurrencia 1-128.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RedHatAI/Qwen4-35B-A3B-MXFP4xFP8 | 35B totales / 3B activos (sin verificar) | no disponible | GPQA 85,35%; MMLU 90,27%; SWE-bench 75,0% | Apache 2.0 | Hugging Face, 726 descargas, 5 likes |
| Qwen/Qwen4-35B-A3B (BF16) | 35B totales / 3B activos (sin verificar) | no disponible | GPQA 83,84%; MMLU 90,47%; SWE-bench 74,8% | Apache 2.0 (heredada) | Hugging Face (modelo base) |
| RedHatAI/Qwen4-35B-A3B-MXFP4xFP8 (revisión anterior, sin cuantización PLE) | 35B totales / 3B activos (sin verificar) | no disponible | Precisión degradada tras aplicar cuantización PLE según la model card | Apache 2.0 | Hugging Face (revisión `fa36a09`) |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada; al ser una cuantización del modelo base, hereda los sesgos de Qwen/Qwen4-35B-A3B.
- Riesgo de alucinación: no se cuantifica en la model card; el modelo genera secuencias muy largas (P95 de 88.550 tokens en SWE-bench), lo que aumenta la superficie para errores acumulados en tareas de agente.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están disponibles en la información proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin garantías; conviene revisar las condiciones del modelo base Qwen/Qwen4-35B-A3B.
- Caveats para producción: el checkpoint requiere `--trust-remote-code` en vLLM; la cuantización PLE fue la causa de una caída de precisión en la revisión anterior, por lo que no conviene sustituir la receta MXFP4xFP8 por variantes sin validar; los ajustes `--kv-cache-dtype nvfp4` y `--attention-config.indexer_kv_dtype fp8` son configuraciones de servicio de vLLM y no forman parte de la receta de pesos del checkpoint; el recuento de parámetros del nombre no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.
- El tamaño del repositorio (106,7 GB) es mayor que el payload de tensores (43,6 GB), probablemente por artefactos adicionales; conviene verificar el contenido antes de descargar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RedHatAI/Qwen4-35B-A3B-MXFP4xFP8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revisión anterior sin cuantización PLE: https://huggingface.co/RedHatAI/Qwen4-35B-A3B-MXFP4xFP8/tree/fa36a09fd02a09c152f7fc65798fccab83b9e4ac
- Receta de vLLM para Qwen4: https://recipes.vllm.ai/Qwen/Qwen4-35B-A3B
