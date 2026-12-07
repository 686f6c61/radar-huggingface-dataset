# prestonlogan/Phai-A1-35B-1M-NVFP4

## Resumen

Phai-A1-35B-1M-NVFP4 es una cuantización NVFP4 del modelo PhaiModelLab/Phai-A1-35B-1M, un post-entrenamiento orientado a código y agentes sobre Qwen3.6-35B-A3B. El modelo base es un MoE multimodal de 35B parámetros totales y aproximadamente 3B activos, con arquitectura híbrida Gated DeltaNet + Gated Attention y una ventana de contexto de 1M tokens mediante YaRN. Esta versión cuantizada reduce el peso de 71,9 GB en BF16 a 23,6 GB, lo que permite desplegarlo en hardware con memoria limitada.

La cuantización la ha realizado el usuario prestonlogan con NVIDIA ModelOpt 0.48.0 en modo PTQ (post-training quantization), aplicando NVFP4 (W4A4, group_size 16) a las capas lineales y manteniendo en BF16 el `lm_head`, los embeddings, las proyecciones específicas de DeltaNet, las compuertas del router y los tensores MTP. Se distribuye bajo licencia Apache 2.0 y está pensada para servirse con vLLM, con soporte de decodificación especulativa MTP.

Su relevancia actual radica en que demuestra un flujo completo de cuantización NVFP4 sobre un MoE multimodal de contexto largo, con validación en DGX Spark GB10 y mediciones de divergencia KL frente al original en BF16. El coste medido es un aumento de la verbosidad (1,84× menos eficiencia de tokens en tareas idénticas), manteniendo la capacidad de resolución de tareas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido Gated DeltaNet + Gated Attention (model_type qwen3_5_moe), multimodal |
| Parametros totales | 17.851.937.408 (según safetensors); el modelo base se describe como 35B totales |
| Parametros activos | ~3B (MoE, según model card del base) |
| Longitud de contexto | 1M tokens (mediante YaRN) |
| Tipos de cuantizacion | NVFP4 (W4A4, group_size 16) en capas Linear; BF16 en lm_head, embed_tokens, conv1d/in_proj de DeltaNet, router gates, shared_expert_gate y tensores mtp.* |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería vLLM) |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal con arquitectura híbrida que combina capas Gated DeltaNet (atención lineal con estado recurrente) y capas de Gated Attention clásica, con un total de 35B parámetros y aproximadamente 3B activos por token. Incorpora capacidades de visión (pipeline image-text-to-text) y extiende el contexto hasta 1M tokens mediante YaRN. El checkpoint Phai es un post-entrenamiento sobre Qwen3.6-35B-A3B orientado a código y uso agéntico; no se dispone de detalles sobre el volumen de tokens de entrenamiento ni la composición del dataset en la información proporcionada.

La cuantización se realizó con NVIDIA ModelOpt 0.48.0 (PTQ, configuración NVFP4_DEFAULT_CFG) con calibración de 48 muestras de 1024 tokens mezclando código y prosa. Un aspecto técnico destacable es el injerto de la cabeza MTP: el checkpoint Phai declara `mtp_num_hidden_layers: 1` pero no incluye los pesos `mtp.*`, por lo que los 19 tensores MTP se copiaron del checkpoint base Qwen/Qwen3.6-35B-A3B y se mantuvieron en BF16. No es un reentrenamiento, sino un injerto que habilita decodificación especulativa. Además, se reparó el `config.json` para restaurar el layout multimodal original (ModelOpt lo había aplanado a text-only), sin lo cual vLLM falla con `TypeError: Invalid type of HuggingFace config`.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de razonamiento (etiquetas think) heredado del base.
- Generación y reparación de código, incluyendo tareas de agente con bucle de archivos y comandos verificado.
- Capacidades multimodales de imagen a texto (pipeline image-text-to-text), con pesos de visión conservados.
- Contexto largo de hasta 1M tokens mediante YaRN, adecuado para repositorios y documentos extensos.
- Decodificación especulativa MTP con tasa de aceptación medida del 73,6% en single-stream y 74,8% bajo carga por lotes.
- Uso agéntico con herramientas y ejecución de comandos en bucles multi-paso.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Reparación de código en producción: el modelo resuelve tareas de corrección de bugs con verificación automática (88,9% en la batería corregida de 10 tareas con 4 semillas), integrándose en pipelines de CI que ejecutan tests tras cada parche generado.
- Agente de línea de comandos: el bucle agéntico de archivos y comandos con verificación permite automatizar tareas de mantenimiento de repositorios, aunque debe monitorizarse por la patología de bucles detectada.
- Análisis de repositorios completos: con 1M tokens de contexto puede ingerir árboles de código extensos y responder preguntas cruzadas entre módulos sin trocear el input.
- Asistencia multimodal sobre capturas y diagramas: al conservar los pesos de visión, puede interpretar imágenes técnicas junto a texto, útil para documentación de infraestructura o revisión de diagramas de arquitectura.
- Servicio de inferencia de alto rendimiento en DGX Spark: con MTP habilitado alcanza 72,6 tok/s en single-stream y 293-304 tok/s agregados con 16-17 peticiones concurrentes, adecuado para equipos pequeños con hardware GB10.
- Despliegue en memoria reducida: los 23,6 GB del checkpoint permiten servirlo en GPUs de 24-32 GB, habilitando prototipos locales de agentes de código que en BF16 requerirían ~72 GB.

## Benchmarks y rendimiento

Calidad de cuantización (KL frente a BF16, corpus fijo de 1.945 tokens):

| Métrica | Valor |
|---|---|
| Posiciones comparadas | 1.944 |
| KL media (BF16 ‖ NVFP4) | 0,147 nats |
| KL mediana | 0,002 |
| KL p95 | 0,784 |
| Acuerdo top-1 siguiente token | 92,5% |

Decodificación especulativa MTP (DGX Spark GB10, SM121, vLLM 0.26.1rc1):

| Métrica | Valor |
|---|---|
| Tasa de aceptación del draft | 73,6% single-stream; 74,8% bajo carga |
| Aceptación por posición (0/1/2) | 88% / 72% / 61% |
| Decode con MTP | 72,6 tok/s |
| Agregado por lotes (16-17 concurrentes) | 293-304 tok/s |

Batería de código, experimento A (3 modelos, 10 tareas originales, 1 semilla):

| Modelo | Resueltas | Tokens de salida | Tiempo | Tok/resuelta |
|---|---|---|---|---|
| Phai-A1-35B-1M (BF16) | 9/10 | 17.209 | 645 s | 1.912 |
| Phai-A1-35B-1M (NVFP4) | 9/10 | 31.688 | 538 s | 3.521 |
| Qwen3.6-35B-A3B (fp4) | 9/10 | 59.694 | 815 s | 6.633 |

Batería de código, experimento B (solo NVFP4, 10 tareas corregidas, 4 semillas, 18 ejecuciones):

| Métrica | Valor |
|---|---|
| Resueltas | 16/18 (88,9%) |
| Tokens de salida totales | 58.657 |
| Tokens por tarea resuelta | 3.666 |
| Mediana de tokens por ejecución | 1.844 |

## Requisitos de hardware

- VRAM estimada para inferencia: ~23,6 GB de pesos en NVFP4, más KV cache y overhead de vLLM; el contexto de 1M tokens requiere planificación cuidadosa de memoria.
- GPU validadas: DGX Spark GB10 (SM121) con vLLM 0.26.1rc1.
- Cabe en GPUs consumer de 24-32 GB (por ejemplo, RTX 4090 de 24 GB con margen ajustado, o RTX 5090 de 32 GB), aunque el contexto largo limita el margen.
- GPUs de centro de datos recomendadas para producción: A100, H100 y sucesoras por ancho de banda y soporte NVFP4.
- Opciones de despliegue: vLLM (soporte nativo de `qwen3_5_mtp` y NVFP4); llama.cpp y Ollama no soportan NVFP4 en la información disponible.
- Latencia y throughput medidos: 72,6 tok/s en decode single-stream con MTP; 293-304 tok/s agregados con 16-17 peticiones concurrentes en GB10.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Rendimiento en batería A |
|---|---|---|---|---|---|
| Phai-A1-35B-1M-NVFP4 | 35B totales / ~3B activos | 1M (YaRN) | Apache 2.0 | NVFP4 safetensors | 9/10, 3.521 tok/resuelta |
| Phai-A1-35B-1M (BF16) | 35B totales / ~3B activos | 1M (YaRN) | Apache 2.0 | BF16 safetensors | 9/10, 1.912 tok/resuelta |
| Qwen3.6-35B-A3B (fp4) | 35B totales / ~3B activos | no disponible | no disponible | FP4 | 9/10, 6.633 tok/resuelta |

Los tres modelos resolvieron 9/10 tareas en el experimento A. La diferencia principal está en la eficiencia de tokens (el BF16 es el más conciso) y en la velocidad de decode (76 tok/s para Qwen3.6 frente a 55 tok/s para NVFP4 y 27 tok/s para BF16 en esa medición).

## Limitaciones y advertencias

- Regresión de eficiencia de tokens frente a BF16: 1,84× más tokens por tarea resuelta en tareas idénticas, corroborado por la cola pesada de la divergencia KL (p95 de 0,784 nats).
- Patología de bucles: en una tarea, una semilla generó durante más de 20 minutos sin terminar; el comportamiento repetitivo es una característica real del modelo bajo prompting agéntico y requiere timeouts y límites de iteración en producción.
- El 7,5% de las posiciones cambian el token top-1 respecto a BF16, lo que puede afectar a tareas sensibles a nivel de token.
- La cabeza MTP es un injerto no entrenado conjuntamente con el post-entrenamiento de Phai; su tasa de aceptación varía con el contenido (~48% en escritura repetitiva de ficheros, ~77% en razonamiento).
- La comparación de velocidad de 72,6 tok/s frente a 55 tok/s no es limpia: la medición anterior usó otra versión de vLLM, otro backend MoE y otro dtype de KV cache.
- El experimento A incluye dos tareas defectuosas (`fix_lru_evict` e `implement_task_queue`) que afectan por igual a todos los modelos y no sesgan el ranking, pero inflan las puntuaciones.
- Los resultados del experimento B no son comparables con los del A por usar tareas distintas y más difíciles.
- Idiomas soportados no documentados; riesgo de alucinación no cuantificado en la información disponible.
- Requiere vLLM con soporte de `qwen3_5_moe` y NVFP4; el `config.json` reparado es imprescindible para evitar errores de carga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/prestonlogan/Phai-A1-35B-1M-NVFP4
- Modelo base: https://huggingface.co/PhaiModelLab/Phai-A1-35B-1M
- Checkpoint Qwen de origen de la cabeza MTP: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- NVIDIA ModelOpt: no disponible en la información proporcionada
- vLLM: no disponible en la información proporcionada
