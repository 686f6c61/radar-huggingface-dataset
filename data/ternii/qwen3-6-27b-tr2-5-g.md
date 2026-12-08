# Ternii/Qwen3.6-27B-TR2.5-G

## Resumen

Qwen3.6-27B-TR2.5-G es una versión cuantizada del modelo denso Qwen3.6-27B del equipo Qwen, publicada por el desarrollador independiente Ternii (Wai Chung). La particularidad del modelo es que sus pesos no están almacenados en FP16, BF16 ni en un formato de cuantización convencional como INT4 o FP8, sino como trits (dígitos ternarios): cada peso se codifica como un pequeño entero en una rejilla simétrica de 9 o 27 niveles, con una escala de 16 bits por cada grupo de 128 pesos. El nombre TR2.5-G indica una media de 2,5 trits por peso, con códigos calibrados mediante GPTQ.

El modelo no ha sido reentrenado ni ajustado: la arquitectura, el tokenizador y la plantilla de chat son los de Qwen. Lo que cambia es el formato de almacenamiento de los pesos y el runtime necesario para servirlo, un plugin de vLLM llamado `tritq-qwen36` que añade el método de cuantización `trit`. El repositorio contiene únicamente el modelo de texto (el codificador de visión ha sido eliminado), con la cabeza de predicción multi-token (MTP) en formato de coma flotante en bloque de 8 bits.

La relevancia del modelo es fundamentalmente de eficiencia: ocupa 16,90 GiB en memoria de GPU frente a los 19,93 GiB del checkpoint NVFP4 de NVIDIA para el mismo modelo base, lo que supone un 15 % menos de memoria, y decodifica a 40,5 tokens/s por usuario frente a 31,0 del NVFP4 en una DGX Spark. El precio a pagar es el procesamiento de prompt, aproximadamente la mitad de rápido que NVFP4. La licencia es Apache-2.0 y el modelo está declarado solo para inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3.6), pesos almacenados como trits con escalas de 16 bits por grupo de 128 |
| Parámetros totales | 9.593.230.336 (según safetensors; el nombre comercial indica 27B sobre el modelo base) |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la información proporcionada (el ejemplo de arranque usa `--max-model-len 16384`) |
| Tipos de cuantización | TR2.5 (2,5 trits por peso de media, rejilla simétrica de 9 o 27 niveles, calibración GPTQ); cabeza MTP en coma flotante en bloque de 8 bits |
| Idiomas soportados | inglés (declarado en la model card); el autor menciona pruebas con chino, japonés, ruso y coreano en la cabeza de draft |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (tensores trit empaquetados) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen3.6-27B original: un transformer denso del equipo Qwen, con su tokenizador y plantilla de chat intactos. La modificación de Ternii no toca la arquitectura ni el entrenamiento, sino la representación numérica de los pesos. Cada peso se traduce a un código entero pequeño sobre una rejilla ternaria simétrica de 9 o 27 niveles, y cada grupo de 128 pesos comparte una escala de 16 bits. La calibración de los códigos se realiza con GPTQ, de ahí el sufijo `-G`. No hay reentrenamiento ni fine-tuning: es una transformación post-hoc del checkpoint base (revisión `6a9e13bd`).

El repositorio incluye la cabeza de predicción multi-token (MTP) en coma flotante en bloque de 8 bits, que se usa para decodificación especulativa. El runtime `tritq-qwen36` (plugin de vLLM más imagen Docker) añade el método de cuantización `trit` y opciones propias como `TRITQ_DRAFT_HEAD=sparse` (cabeza de draft con vocabulario reducido, la configuración medida) o `full` (1,24 GiB menos de memoria pero aproximadamente un 10 % más lenta en decodificación de un solo usuario). Los datasets listados en la model card (nvidia/OpenCodeInstruct, EleutherAI/hendrycks_math, openai/gsm8k) corresponden a material de referencia del ecosistema, no a datos de entrenamiento de esta transformación.

## Capacidades

- Generación de texto conversacional en inglés, con plantilla de chat de Qwen.
- Razonamiento y matemáticas: el modelo base está orientado a tareas de razonamiento; los benchmarks reportados incluyen GSM8K (92,49) y MBPP+ (77,51).
- Generación de código: HumanEval+ reportado en 89,02; el modelo base se entrenó con datos de código (OpenCodeInstruct figura entre los datasets de referencia).
- Seguimiento de instrucciones: IFEval (prompt strict) reportado en 85,40.
- Decodificación especulativa mediante cabeza MTP, con hasta 6 tokens de draft en la configuración de arranque.
- Modo thinking desactivable mediante `chat_template_kwargs` (`enable_thinking: false`); los benchmarks se midieron con thinking off.
- Sin capacidades de visión: el codificador de visión fue eliminado del checkpoint (el arranque usa `--language-model-only`).
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: la model card declara solo inglés; el autor probó la cabeza de draft en chino, japonés, ruso y coreano, pero no reclama calidad multilingüe del modelo.

## Casos de uso

- Despliegue en hardware de memoria unificada limitada: con 16,90 GiB en memoria de GPU, el modelo cabe en una DGX Spark (GB10, 128 GB) y deja margen para caché KV en FP8; es adecuado para prototipos y demostraciones en estaciones de trabajo compactas.
- Servicio de chat en inglés de un solo usuario: la decodificación a 40,5 tokens/s por usuario con la cabeza de draft sparse lo hace viable para asistentes interactivos donde la latencia de generación importa más que el procesamiento de prompt.
- Evaluación de cuantización ternaria: sirve como banco de pruebas para comparar TR2.5 frente a NVFP4 en tareas de código y matemáticas, con métricas publicadas de GSM8K, HumanEval+, MBPP+ e IFEval.
- Generación de código asistida en pipelines internos: con HumanEval+ de 89,02 y soporte de vLLM con API compatible con OpenAI, puede integrarse en flujos de autocompletado o revisión de código en inglés.
- Razonamiento matemático de nivel escolar y competición ligera: GSM8K de 92,49 lo sitúa como opción para tutores automáticos o verificación de soluciones paso a paso.
- Investigación en decodificación especulativa: la combinación de cabeza MTP con draft sparse y parada por confianza permite estudiar el equilibrio entre throughput y memoria en GPUs de un solo nodo.
- Servicio multi-usuario moderado: con 8 usuarios concurrentes reporta 142,2 tokens/s agregados (26,9 por usuario), adecuado para equipos pequeños con `--max-num-seqs 8`.

## Benchmarks y rendimiento

Datos publicados por el autor, medidos con vLLM 0.28.0, thinking off, en DGX Spark, comparando con `nvidia/Qwen3.6-27B-NVFP4`:

| Métrica | TR2.5-G | NVIDIA NVFP4 | Diferencia |
|---|---|---|---|
| Tamaño en memoria de GPU | 16,90 GiB | 19,93 GiB | 15 % menor |
| Decodificación, 1 usuario (tokens/s) | 40,5 | 31,0 | x1,31 |
| Decodificación por usuario, 4 usuarios | 33,7 | 27,8 | x1,22 |
| Decodificación por usuario, 8 usuarios | 26,9 | 25,0 | x1,08 |
| Decodificación agregada, 8 usuarios | 142,2 | 124,7 | x1,14 |
| Procesamiento de prompt, 2.048 tokens | ~530 | ~1.044 | x0,51 (más lento) |
| GSM8K | 92,49 | 92,57 | sin diferencia significativa |
| HumanEval+ | 89,02 | 91,46 | sin diferencia significativa |
| MBPP+ | 77,51 | 77,51 | sin diferencia significativa |
| IFEval (prompt strict) | 85,40 | 84,84 | sin diferencia significativa |

El propio autor advierte que "sin diferencia significativa" no equivale a igualdad: con 164 problemas de HumanEval y la corrección por comparaciones múltiples aplicada, solo se detectarían diferencias de aproximadamente 7 puntos o más, y TR está nominalmente 2,4-3,0 puntos por detrás en esa prueba.

## Requisitos de hardware

- VRAM estimada en servicio: 16,90 GiB (pesos, cabeza MTP y cabeza de draft sparse); 15,66 GiB con `TRITQ_DRAFT_HEAD=full`.
- Descarga: 16,31 GB (16.313.888.779 bytes) según `SHA256SUMS`.
- Hardware probado: NVIDIA DGX Spark (GB10, 128 GB de memoria unificada), CUDA 13.0, una GPU. Otras GPU no han sido probadas según el autor.
- GPU consumer: no hay datos de funcionamiento en RTX 4090 u otras consumer; el modelo no ha sido validado en ellas.
- Despliegue: vLLM 0.28.0 con el plugin `tritq-qwen36` (imagen `ghcr.io/ternii-ai/tritq-qwen36:0.2`); no se mencionan llama.cpp, Ollama ni TGI.
- Configuración de arranque recomendada: `--max-model-len 16384 --max-num-seqs 8 --gpu-memory-utilization 0.6 --kv-cache-dtype fp8 --language-model-only --speculative-config '{"method":"mtp","num_speculative_tokens":6}'`.
- Latencia y throughput: 40,5 tokens/s de decodificación con un usuario y ~530 tokens/s de procesamiento de prompt en el hardware probado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Memoria en servicio | GSM8K | HumanEval+ | Licencia | Runtime |
|---|---|---|---|---|---|---|---|
| Qwen3.6-27B-TR2.5-G | 9,59 B (safetensors) | no disponible | 16,90 GiB | 92,49 | 89,02 | Apache-2.0 | vLLM + plugin `tritq-qwen36` |
| Qwen3.6-27B-NVFP4 (NVIDIA) | mismo base | no disponible | 19,93 GiB | 92,57 | 91,46 | Apache-2.0 | vLLM 0.28.0 estándar |
| Qwen3.6-27B (BF16 original) | 27 B (nominal) | no disponible | no disponible | referencia | referencia | Apache-2.0 | vLLM estándar |

La comparación se limita a las variantes del mismo modelo base porque la información proporcionada no incluye otros modelos de la misma categoría. El TR2.5-G gana en memoria y velocidad de decodificación frente a NVFP4, pierde en procesamiento de prompt y requiere un runtime no estándar.

## Limitaciones y advertencias

- Solo inglés declarado: no se recomienda su uso en otros idiomas sin evaluación previa; el autor advierte que la cabeza de draft `english` es más lenta que la completa fuera del inglés.
- Sin visión: el codificador visual fue eliminado; el arranque debe incluir `--language-model-only`.
- Runtime no estándar: requiere el plugin `tritq-qwen36` y vLLM 0.28.0; no funciona con vLLM de serie ni con otros servidores.
- Procesamiento de prompt aproximadamente la mitad de rápido que NVFP4, lo que penaliza cargas con prompts largos o RAG.
- Diferencias nominales en HumanEval+ de 2,4-3,0 puntos frente a NVFP4, aunque el autor las califica de no significativas con la potencia estadística disponible.
- Hardware validado únicamente en DGX Spark; el rendimiento en otras GPU es desconocido.
- Riesgo de alucinación: no cuantificado en la información proporcionada; aplican los riesgos habituales del modelo base.
- Sesgos: no documentados en la información proporcionada.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base y el runtime deben verificarse por separado; el plugin de vLLM tiene su propio repositorio.
- El número de parámetros en safetensors (9,59 B) no coincide con el "27B" del nombre comercial, lo que puede generar confusión al planificar recursos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ternii/Qwen3.6-27B-TR2.5-G
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Runtime y plugin de vLLM: https://github.com/ternii-ai/tritq-vllm
- Model card del 35B TR (referencia de configuración): https://huggingface.co/Ternii/Qwen3.6-35B-A3B-TR2.25-G#quick-start-nvidia-dgx-spark
- Checkpoint NVFP4 de NVIDIA: `nvidia/Qwen3.6-27B-NVFP4` (revisión `0893e160`)
- Imagen Docker: `ghcr.io/ternii-ai/tritq-qwen36:0.2`
