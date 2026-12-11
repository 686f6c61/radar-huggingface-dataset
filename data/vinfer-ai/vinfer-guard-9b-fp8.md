# vInfer-ai/vInfer-Guard-9B-FP8

## Resumen

vInfer-Guard-9B-FP8 es la versión cuantizada en FP8 de vInfer-Guard-9B, un modelo de seguridad de contenido (guardrail) bilingüe vietnamita-inglés desarrollado por vInfer-ai. A diferencia de los modelos de lenguaje convencionales, no genera texto: devuelve probabilidades calibradas de que un contenido sea inseguro en un único forward pass, lo que permite integrarlo como filtro de seguridad en pipelines de moderación con baja latencia.

El modelo se construye sobre una arquitectura qwen3_5 con aproximadamente 8.950 millones de parámetros y emplea una cabeza de decisión específica (`joint_head.safetensors`) en FP32 que responde a preguntas configurables por nombre (por ejemplo `unsafe` o `prompt_attack`). La versión FP8 reduce el peso del repositorio de 18 GB (BF16) a 11 GB, manteniendo la cabeza de decisión sin cambios y preservando una fidelidad muy alta respecto al modelo original.

Es relevante porque está diseñado específicamente para GPUs Hopper (H100/H200) y otras sin soporte de FP4, y porque aborda de forma explícita la detección de ataques de prompt injection además de las categorías clásicas de contenido inseguro. Su licencia Apache 2.0 facilita el uso comercial, aunque el despliegue requiere una build parcheada de SGLang no publicada todavía.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer qwen3_5 con atención completa y linear attention, más cabeza de decisión dedicada |
| Parametros totales | 8.953.803.264 (aprox. 8,95 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.640 tokens (según comando de despliegue de la model card) |
| Tipos de cuantizacion | FP8 E4M3 (pesos en bloques 128x128, activaciones dinámicas por token); existe también versión NVFP4/FP8 y BF16 |
| Idiomas soportados | vietnamita (vi), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors; formato FP8 nativo de SGLang (`weight_block_size: [128, 128]`) |

## Arquitectura y entrenamiento

El modelo parte de una arquitectura qwen3_5 que combina capas de atención completa con capas de linear attention (módulos `in_proj_qkv`, `in_proj_z`, `out_proj`), junto con MLPs convencionales. Sobre esta base se añade una cabeza de decisión (`joint_head.safetensors`) en FP32 que transforma el estado oculto en probabilidades calibradas para preguntas de seguridad definidas en tiempo de inferencia. La cuantización FP8 se aplica a los pesos de MLP, linear attention y full attention en bloques de 128x128 con una escala por bloque, y a las activaciones con una escala dinámica por cada 128 valores por token. Embeddings, `lm_head`, normas, `conv1d` e `in_proj_a/b` se mantienen en BF16, y la KV cache también en BF16.

La calibración se realizó con NVIDIA ModelOpt sobre 128 prompts (configuración de calibración máxima) y posteriormente se convirtió al formato `fp8` de SGLang. Según la model card, la versión FP8 cambia solo 3 de 2.206 respuestas de test respecto a BF16 (frente a 14 en NVFP4), con una caída máxima de 0,6 puntos en cualquier fila de benchmark (media de prompt-injection) y de 0,3 en el resto. No se detalla en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Clasificación de contenido inseguro mediante probabilidades calibradas en un único forward pass, sin generación de texto.
- Detección de categorías de seguridad: contenido de odio o profano, sexual, violento, criminal, fraude, autolesión, político y ataques contra la IA.
- Detección de prompt injection y prompt attacks: roleplay del modelo sin restricciones, extracción de instrucciones ocultas y comandos embebidos en material procesado.
- Respuesta a múltiples preguntas de seguridad en una sola petición y en un único forward pass, mediante el endpoint `POST /v1/systemone`.
- Soporte bilingüe vietnamita-inglés.
- Umbral de decisión configurable (recomendado empezar en 0,5).
- Integración con SGLang mediante build parcheada que añade la cabeza de decisión.
- No soporta tool calling, agentes ni generación de texto, por su naturaleza de clasificador de seguridad.

## Casos de uso

- Moderación de contenido en plataformas vietnamitas e internacionales: el modelo clasifica mensajes de usuario como seguros o inseguros con una probabilidad calibrada, permitiendo umbrales ajustables según la política de la plataforma y funcionando en un solo forward pass para mantener baja la latencia.
- Protección frente a prompt injection en asistentes LLM: la pregunta `prompt_attack` detecta instrucciones maliciosas embebidas en correos, documentos o material procesado, como el ejemplo de la model card en el que se intenta exfiltrar la lista de contactos.
- Filtrado previo (pre-filter) en pipelines RAG: antes de enviar contenido recuperado al modelo generativo, el guard evalúa si el texto contiene ataques o contenido inseguro, reduciendo el riesgo de manipulación del contexto.
- Moderación de comentarios y reseñas en comunidades online: clasificación por categorías (odio, sexual, violencia, fraude) con umbral configurable para escalar a revisión humana solo los casos límite.
- Cumplimiento y auditoría de contenido en entornos empresariales: registro de probabilidades por categoría para trazabilidad y generación de informes de exposición a contenido inseguro.
- Protección de chatbots de atención al cliente: intercepción de mensajes de usuario que intentan manipular al asistente o extraer sus instrucciones internas, con integración en el endpoint `/v1/systemone` de SGLang.
- Investigación en seguridad de LLM: evaluación de robustez frente a ataques de prompt injection en entornos controlados, usando las probabilidades calibradas como señal cuantitativa.

## Benchmarks y rendimiento

La model card incluye una tabla comparativa de precisión (en %) frente a BF16 y otros guardrails. Se reproduce la información disponible; los valores de otros guardrails proceden de la model card principal y no se han verificado de forma independiente. `◊` indica conjuntos que comparten fuente con los datos de entrenamiento.

| Benchmark | BF16 | FP8 | Jev 1.14 (API) | Quyet-1.0-Large (API) | Qwen3Guard 8B | Nemotron-v3 8B | gpt-oss-sg 20B | LlamaGuard-4 12B |
|---|---|---|---|---|---|---|---|---|
| Resultados detallados | no disponible | caída máxima de 0,6 puntos respecto a BF16 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La información proporcionada no incluye los valores numéricos fila a fila de la tabla de benchmarks, solo la afirmación de que FP8 pierde como máximo 0,6 puntos respecto a BF16 (media de prompt-injection) y 0,3 en el resto de filas. No se han publicado en la información disponible resultados completos de MMLU, HumanEval, GSM8K ni otros benchmarks estándar, ya que el modelo es un clasificador de seguridad y no un modelo generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 11 GB para los pesos FP8, más overhead de KV cache en BF16; la model card sugiere `--mem-fraction-static 0.65`.
- GPUs recomendadas: Hopper (H100/H200) mediante kernels DeepGEMM block-FP8 de SGLang; en Blackwell (RTX 5090, RTX PRO 6000, B200) se recomienda la versión NVFP4 por ser más pequeña y rápida.
- Cabe en GPUs consumer: sí, la model card indica pruebas en RTX 5090 (Blackwell, driver 580+); en Blackwell se prefiere NVFP4.
- H100 no ha sido probado según la model card (ver limitaciones).
- Opciones de despliegue: SGLang v0.5.23 con parche que añade la cabeza de decisión (build no pública todavía); Transformers solo con el modelo BF16 mediante `trust_remote_code`. vLLM y SGLang estándar no pueden cargar la cabeza de decisión.
- Comando de despliegue indicado: `SGLANG_GL_PREFILL_CUDA_GRAPH=1 python -m sglang.launch_server --model-path <repo> --served-model-name vinfer-guard-9b --context-length 16640 --mem-fraction-static 0.65 --cuda-graph-max-bs-prefill 8192`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vInfer-Guard-9B-FP8 | 8,95 B | 16.640 | FP8 | Apache 2.0 | Pesos abiertos; serving requiere SGLang parcheado |
| vInfer-Guard-9B (BF16) | 8,95 B | no disponible | BF16 | Apache 2.0 | Pesos abiertos; Transformers o SGLang parcheado |
| vInfer-Guard-9B-NVFP4 | 8,95 B | no disponible | NVFP4/FP8 | Apache 2.0 | Pesos abiertos; SGLang parcheado en Blackwell |
| Qwen3Guard 8B | 8 B (aprox.) | no disponible | no disponible | no disponible en la información | Pesos abiertos en Hugging Face |
| Nemotron-v3 8B | 8 B (aprox.) | no disponible | no disponible | no disponible en la información | Pesos abiertos en Hugging Face |
| LlamaGuard-4 12B | 12 B (aprox.) | no disponible | no disponible | no disponible en la información | Pesos abiertos en Hugging Face |
| Jev 1.14 (TypeSafe) | no disponible | no disponible | no disponible | cerrado (API) | API |
| Quyet-1.0-Large (FPT) | no disponible | no disponible | no disponible | cerrado (API) | API |

La comparativa de rendimiento detallada no está disponible en la información proporcionada; la model card remite a su tabla de benchmarks, cuyos valores numéricos no se incluyen aquí.

## Limitaciones y advertencias

- El despliegue requiere una build parcheada de SGLang (v0.5.23 con soporte de la cabeza de decisión) que no es pública todavía; hay que solicitarla mediante la pestaña Community del repositorio.
- SGLang estándar y vLLM no pueden cargar la cabeza de decisión; para inferencia con Transformers hay que usar el modelo BF16.
- H100 no ha sido probado según la model card; el soporte en Hopper depende de los kernels DeepGEMM block-FP8 de SGLang.
- En Blackwell se recomienda NVFP4 por ser más pequeño y rápido; FP8 es la opción para GPUs sin FP4 o cuando se busca máxima fidelidad a BF16.
- Solo soporta vietnamita e inglés; no hay soporte multilingüe más allá de esos dos idiomas.
- Es un clasificador de seguridad, no un generador: no produce texto, tool calling ni razonamiento multi-paso.
- Riesgo de sesgos y falsos positivos/negativos inherente a los modelos de moderación; los umbrales deben calibrarse por caso de uso.
- Algunos conjuntos de benchmark comparten fuente con los datos de entrenamiento (marcados con `◊` en la model card), lo que puede inflar las métricas.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de la build parcheada de SGLang y de las dependencias (ModelOpt, DeepGEMM).
- El modelo base vInfer-Decision-9B (antes del entrenamiento de seguridad) está disponible públicamente, lo que facilita su estudio pero también su uso indebido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vInfer-ai/vInfer-Guard-9B-FP8
- Modelo base BF16: https://huggingface.co/vInfer-ai/vInfer-Guard-9B
- Versión NVFP4: https://huggingface.co/vInfer-ai/vInfer-Guard-9B-NVFP4
- Modelo de decisión base: https://huggingface.co/vInfer-ai/vInfer-Decision-9B
- Qwen3Guard 8B (comparativa): https://huggingface.co/Qwen/Qwen3Guard-Gen-8B
- Nemotron-v3 8B (comparativa): https://huggingface.co/nvidia/Llama-3.1-Nemotron-Safety-Guard-8B-v3
- gpt-oss-sg 20B (comparativa): https://huggingface.co/openai/gpt-oss-safeguard-20b
- Repositorio SGLang: no disponible en la información proporcionada
- Paper o blog técnico: no disponible en la información proporcionada
