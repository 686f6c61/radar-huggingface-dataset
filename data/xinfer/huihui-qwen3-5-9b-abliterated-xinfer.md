# Xinfer/Huihui-Qwen3.5-9B-abliterated-Xinfer

## Resumen

Huihui-Qwen3.5-9B-abliterated-Xinfer es un artefacto pre-cuantizado y empaquetado en formato nativo `.xinfer` v1 del modelo huihui-ai/Huihui-Qwen3.5-9B-abliterated, un derivado multimodal de Qwen3.5 con las capas de rechazo eliminadas mediante la técnica de abliteration. Lo publica el usuario Xinfer como parte de su ecosistema de runtime homónimo, orientado a ejecutar modelos grandes en GPUs de consumo con VRAM limitada.

El paquete incluye los pesos de texto, visión y decodificación especulativa MTP (multi-token prediction) comprimidos con una receta mixta Q4/Q5/Q8 diseñada para encajar en una tarjeta de 12 GB. El autor lo ha verificado en una RTX 5080 (arquitectura Blackwell, `sm_120`) bajo un presupuesto de memoria forzado de 11264 MiB, reportando velocidades de decodificación de entre 275 y 279 tok/s con una tasa de aceptación MTP del 74,7 %.

La relevancia de esta ficha es doble: por un lado, demuestra una estrategia de empaquetado agresiva que permite servir un modelo multimodal de 9B con contexto de 64K tokens en hardware de gama alta de consumo; por otro, el formato `.xinfer` es propietario del runtime Xinfer, lo que limita su portabilidad frente a GGUF o safetensors. El modelo base conserva la licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + visión) con cabecera MTP, derivado de Qwen3.5 |
| Parametros totales | 9B (según nomenclatura del modelo base) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | 65536 tokens (preset recomendado `--max-context 65536`) |
| Tipos de cuantizacion | Mixta Q4/Q5/Q8 (receta `qwen3_5_9b_12gb`); KV cache en NVFP4; estado lineal en bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.xinfer` v1 (shards propietarios de Xinfer, no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de Qwen3.5 con capacidad image-text-to-text, es decir, procesa entradas de imagen y texto y genera texto. Sobre esa base, huihui-ai aplicó abliteration, una técnica de edición de pesos que proyecta fuera del espacio de activaciones la dirección asociada a las respuestas de rechazo, reduciendo la tendencia del modelo a negarse a responder. Esta edición no es un reentrenamiento: modifica directamente los pesos para eliminar el comportamiento de censura sin cambiar la arquitectura ni el conocimiento adquirido durante el preentrenamiento.

El paquete de Xinfer añade una cabecera MTP (multi-token prediction) que actúa como decodificador especulativo, prediciendo varios tokens por paso y validándolos contra el modelo principal. La conversión a `.xinfer` aplica una cuantización mixta por capas (Q4/Q5/Q8) calibrada para un presupuesto de 12 GB de VRAM, con KV cache en NVFP4 y estado lineal en bf16. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset original ni si hubo fases de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento multi-turno con ventana de contexto de 64K tokens.
- Comprensión de imágenes (pipeline image-text-to-text) mediante el componente de visión incluido en el paquete.
- Decodificación especulativa MTP integrada, con hasta 3 tokens de borrador por paso.
- Respuestas sin las capas de rechazo habituales gracias a la abliteration del modelo base.
- Soporte de servidor compatible con la API de OpenAI mediante `xinfer-serve.exe`.
- Reutilización de prefijo (`--prefix-reuse`) para acelerar conversaciones con contexto compartido.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Asistencia conversacional local en estación de trabajo con GPU de 12 GB: el modelo cabe en una RTX 5080 con KV cache NVFP4 y 64K de contexto, lo que permite mantener conversaciones largas sin salir a la nube.
- Análisis de imágenes en local: gracias al componente de visión incluido, se pueden procesar capturas, diagramas o documentos escaneados y generar descripciones o extracciones de texto sin enviar datos a terceros.
- Generación de contenido sin restricciones editoriales: el proceso de abliteration reduce los rechazos, útil en entornos de investigación sobre seguridad de modelos o para redacción creativa que requiera menor filtrado.
- Prototipado de aplicaciones con API compatible OpenAI: `xinfer-serve.exe` expone un endpoint HTTP que se puede integrar en clientes existentes sin cambiar el código de la aplicación.
- Servicio de inferencia de baja latencia en hardware de consumo: los 275-279 tok/s reportados con MTP permiten servir respuestas interactivas en tiempo real para un único usuario o cargas ligeras.
- Evaluación comparativa de técnicas de abliteration: al estar empaquetado con metadatos de receta y preset, sirve como referencia reproducible para medir el impacto de la edición de pesos frente al modelo original.
- Despliegue en portátiles con GPU Blackwell de gama alta (RTX 5070 Ti Laptop): el presupuesto de 11 GiB verificado encaja en configuraciones móviles con 12 GB de VRAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor únicamente reporta métricas de rendimiento del runtime:

| Metrica | Valor |
|---|---|
| Velocidad de decodificación | 275-279 tok/s |
| Tasa de aceptación MTP | 74,7 % |
| Tokens de KV cache NVFP4 | ~325K-434K |
| Peso en GPU (texto + MTP) | 5,72 GiB |
| Peso en GPU (con visión) | 5,99 GiB |
| Descarga total | 6,27 GiB |
| Presupuesto de VRAM forzado | 11264 MiB (11,0 GiB) |

## Requisitos de hardware

- VRAM: 12 GB mínimo recomendado (verificado en 11,0 GiB con CUDA Graphs, visión y MTP=3). Modo stretch text-only en 8 GB con `--embedding-host`.
- GPU compatibles: NVIDIA Blackwell `sm_120` (RTX 5070, RTX 5070 Ti Laptop, RTX 5080). No se mencionan otras arquitecturas.
- RAM del sistema: 12 GB o más.
- Almacenamiento: ~6,8 GB libres (dos shards de 3,99 GB y 2,75 GB).
- Sistema operativo y runtime: Windows 11 x64 con Xinfer (`xinfer.exe`, `xinfer-serve.exe` o `xinfer-swap.exe`).
- Opciones de despliegue: exclusivamente el runtime Xinfer; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI dado el formato propietario `.xinfer`.
- Latencia y throughput: 275-279 tok/s de decodificación con MTP=3 y 74,7 % de aceptación de borradores en RTX 5080.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Huihui-Qwen3.5-9B-abliterated-Xinfer | 9B | 64K | `.xinfer` | Apache-2.0 | Solo runtime Xinfer, GPU Blackwell |
| huihui-ai/Huihui-Qwen3.5-9B-abliterated (base) | 9B | no disponible | safetensors | Apache-2.0 | Requiere runtime estándar (transformers, vLLM) |
| Qwen3.5-9B (upstream) | 9B | no disponible | safetensors | Apache-2.0 | Modelo original con filtros de rechazo |

La comparativa con otros modelos abliterated de tamaño similar (por ejemplo derivados de Llama o Mistral) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El formato `.xinfer` es propietario del runtime Xinfer: no se puede cargar en vLLM, llama.cpp, Ollama, TGI ni transformers sin reconversión, y no se documenta el proceso inverso.
- Compatibilidad de hardware restringida a GPUs NVIDIA Blackwell `sm_120`; no hay soporte confirmado para arquitecturas anteriores (Ampere, Ada) ni para ROCm o Metal.
- El runtime solo se distribuye para Windows 11 x64 según la model card; no se menciona soporte Linux o macOS.
- La abliteration elimina las capas de rechazo del modelo base, lo que aumenta el riesgo de generar contenido dañino, sesgado o inexacto sin salvaguardas. No es adecuado para aplicaciones de cara al público sin filtros adicionales.
- Riesgo de alucinación inherente al modelo base; la abliteration puede agravar la tendencia a afirmar con seguridad información falsa al reducir la cautela.
- Sin datos publicados de benchmarks de calidad (MMLU, HumanEval, GSM8K), no es posible verificar el impacto de la cuantización mixta Q4/Q5/Q8 en la precisión frente al modelo original.
- Idiomas soportados no documentados; el rendimiento multilingüe no está verificado.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, lo que indica ausencia de validación por parte de la comunidad.
- La licencia Apache-2.0 se hereda del modelo base, pero el formato de empaquetado y el runtime Xinfer pueden tener condiciones propias no detalladas en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/Xinfer/Huihui-Qwen3.5-9B-abliterated-Xinfer
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen3.5-9B-abliterated
- Runtime Xinfer: https://github.com/Judge-M/Xinfer
- Proyecto ninfer (base del runtime): https://github.com/Neroued/ninfer
