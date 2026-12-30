# Xylolabs/gpt-oss-20b-MLX-3bit

## Resumen

Xylolabs/gpt-oss-20b-MLX-3bit es una cuantización de 3 bits en formato MLX del modelo openai/gpt-oss-20b, publicada por Xylolabs y orientada a inferencia local en hardware de Apple Silicon mediante la librería mlx-lm. El modelo base es el gpt-oss-20b de OpenAI, un transformer de arquitectura Mixture-of-Experts con 21.000 millones de parámetros totales y 3,6B activos, diseñado por OpenAI para razonamiento, tareas agénticas y uso por desarrolladores. Esta conversión preserva el comportamiento del modelo original aplicando una cuantización mixta con OBS/GPTQ, con expertos en 3 bits, capas de atención y salida en 6 bits, y embeddings y routers en 8 bits, lo que reduce el repositorio a 10,0 GB.

La relevancia de esta variante es práctica: permite ejecutar un modelo de 21B con contexto largo y capacidades agénticas en equipos Apple Silicon con memoria unificada, manteniendo una degradación controlada frente al modelo original (KL de 0,096 frente al modelo de referencia MXFP4 en WikiText-2 y un 77,58% de coincidencia top-1). Al estar bajo licencia Apache 2.0, es apta para experimentación y despliegue comercial sin restricciones copyleft.

Nota: esta ficha cubre la variante cuantizada de Xylolabs; las especificaciones del modelo base (longitud de contexto, idiomas, benchmarks) provienen de la model card citada de openai/gpt-oss-20b.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) del modelo base openai/gpt-oss-20b; formato de pesos MLX |
| Parámetros totales | 21B en el modelo base (recuento del repo sin verificar; no se infiere tamaño de pesos a partir de él) |
| Parámetros activos | 3,6B |
| Longitud de contexto | no disponible en la información proporcionada para esta variante |
| Tipos de cuantización | 3 bits affine (group size 64) para expertos; 6 bits para atención y lm_head; 8 bits para embeddings y router; BF16 sin pérdida para RMSNorms, attention sinks y biases; cuantización con OBS/GPTQ |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |
| Tamaño del repositorio | 10,0 GB |
| Modelo base | openai/gpt-oss-20b (`6cee5e81ee83`) |
| Librería | mlx / mlx-lm |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo base gpt-oss-20b es un transformer de tipo Mixture-of-Experts con 21B parámetros totales y 3,6B activos, entrenado por OpenAI y post-entrenado con cuantización MXFP4 de los pesos MoE. Según la model card del modelo base, se entrenó con el formato de respuesta "harmony" de OpenAI, que debe utilizarse para que el modelo funcione correctamente. El modelo base aplica configurable reasoning effort (bajo, medio y alto), expone la cadena de razonamiento completa (etiquetas think, no destinadas a mostrarse al usuario final), admite fine-tuning y dispone de capacidades agénticas nativas (function calling, navegación web, ejecución de código Python y salidas estructuradas).

La variante de Xylolabs es una conversión cuantizada de ese modelo base mediante un esquema de precisión mixta: los pesos de los expertos (`mlp.experts.{gate_proj,up_proj,down_proj}`) se cuantizan a 3 bits affine con group size 64 mediante OBS/GPTQ; las proyecciones de atención (`q_proj, k_proj, v_proj, o_proj`) y `lm_head` a 6 bits; `embed_tokens` y `router` a 8 bits; y los RMSNorms, attention sinks y biases se mantienen en BF16 sin pérdida. No se dispone de información sobre datos de entrenamiento adicionales o procesos de RLHF/DPO específicos de esta conversión, más allá de los del modelo base.

## Capacidades

- Generación de texto y razonamiento configurable (esfuerzo bajo, medio y alto).
- Exposición de la cadena de razonamiento completa mediante etiquetas think, útil para depuración.
- Function calling y tool calling nativos según la model card del modelo base.
- Capacidades agénticas: navegación web, ejecución de código Python y salidas estructuradas.
- Razonamiento en múltiples pasos y uso en flujos agénticos.
- Fine-tuning adicional sobre el modelo base (la variante cuantizada hereda el modelo, aunque la cuantización añade restricciones para el ajuste fino directo).
- Capacidades multilingües: no disponible (no se especifican idiomas en la información proporcionada).
- Visión y audio: no disponible.

## Casos de uso

- Ejecución local de un modelo de 21B en Mac con Apple Silicon: esta cuantización de 3 bits ocupa 9,981 GB en MLX, lo que permite cargarla en equipos Mac con memoria unificada de 16 GB o más mediante `mlx_lm.generate`.
- Razonamiento en el dispositivo con control de coste: el modelo base permite ajustar el esfuerzo de razonamiento (bajo, medio y alto), de modo que tareas simples (clasificación, resumen) no incurran en cadenas largas innecesarias.
- Asistentes de código en local: el modelo base soporta generation de código y ejecución de Python mediante herramientas, por lo que puede usarse como copiloto en entornos sin conexión o con requisitos de privacidad.
- Agentes con salidas estructuradas: la model card del modelo base indica soporte nativo de Structured Outputs y function calling, útil para pipelines que requieran JSON validado o llamadas a APIs.
- Prototipado de aplicaciones agénticas con navegación web: el modelo base documenta capacidad de búsqueda y navegación, empleable para tareas de investigación y recolección de información.
- Investigación sobre cuantización: la tabla de precisión y las métricas KL/top-1 por split permiten evaluar el impacto de la cuantización mixta a 3 bits frente a la referencia MXFP4.
- Demostraciones y notebooks en Mac: al integrarse con mlx-lm, es adecuado para demos interactivas y prototipos rápidos sin infraestructura GPU dedicada.

## Benchmarks y rendimiento

Los únicos datos disponibles son métricas de fidelidad de la cuantización frente al modelo de referencia (expertos MXFP4 nativos y capas no-expertas en BF16) evaluadas en mlx-lm sobre WikiText-2 (80x512), chat (37x512) y held-out (40x512). Se incluyen también las variantes de Xylolabs en 8, 6 y 4 bits como comparación.

| Variante | Tamaño (GB) | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit (esta) | 9,981 | 0,096789 | 77,58% | 0,173936 | 74,75% | 0,102711 | 80,40% |
| Xylolabs MLX 4-bit | 11,468 | 0,090175 | 78,58% | 0,140215 | 77,64% | 0,098732 | 82,03% |
| Xylolabs MLX 6-bit | 11,772 | 0,063642 | 83,55% | 0,086693 | 84,29% | 0,065725 | 86,83% |
| Xylolabs MLX 8-bit | 12,076 | 0,050752 | 86,03% | 0,070100 | 85,93% | 0,051645 | 88,58% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM equivalente (memoria unificada en Apple Silicon): aproximadamente 10,0 GB para los pesos de esta cuantización de 3 bits; añadir el espacio de activaciones y KV cache según la longitud de contexto.
- GPU objetivo: Apple Silicon con mlx-lm (la librería MLX es específica del ecosistema Apple; no requiere NVIDIA).
- No se proporciona información de compatibilidad con vLLM, llama.cpp, Ollama o TGI para este repositorio; la librería declarada es mlx.
- Despliegue: `pip install mlx-lm` y `mlx_lm.generate --model Xylolabs/gpt-oss-20b-MLX-3bit --prompt "Hello"`.
- Latencia y throughput: no disponibles en la información proporcionada.
- El modelo base openai/gpt-oss-20b, según su model card, está pensado para ejecutarse dentro de 16 GB de memoria en cuantización MXFP4; esta variante de 3 bits reduce adicionalmente la huella a ~10 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Formato/plataforma | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/gpt-oss-20b-MLX-3bit | 21B totales, 3,6B activos | MLX 3 bits mixto | no disponible | apache-2.0 | 9,981 GB; mayor compresión |
| Xylolabs/gpt-oss-20b-MLX-4bit | 21B totales, 3,6B activos | MLX 4 bits | no disponible | apache-2.0 | 11,468 GB; mejor KL en chat |
| Xylolabs/gpt-oss-20b-MLX-6bit | 21B totales, 3,6B activos | MLX 6 bits | no disponible | apache-2.0 | 11,772 GB; mejor fidelidad |
| Xylolabs/gpt-oss-20b-MLX-8bit | 21B totales, 3,6B activos | MLX 8 bits | no disponible | apache-2.0 | 12,076 GB; mayor fidelidad |
| openai/gpt-oss-20b | 21B totales, 3,6B activos | MXFP4 (referencia) | no disponible en la información proporcionada | apache-2.0 | Modelo base de referencia |

No se dispone de datos de rendimiento frente a modelos de tamaño comparable (por ejemplo, otros 20B de la misma categoría) en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 3 bits degrada la fidelidad: KL de 0,174 en el split de chat y top-1 del 74,75%, frente al 85,93% de top-1 del 8-bit; para tareas sensibles se recomienda evaluar la versión de 4, 6 u 8 bits.
- El modelo base debe utilizarse con el formato harm­ony de OpenAI; la model card advierte de que no funciona correctamente si no se aplica ese formato de respuesta.
- La cadena de razonamiento completa (etiquetas think) no está pensada para mostrarse a usuarios finales; conviene filtrarla en producción.
- Sesgos: no disponibles en la información proporcionada; el modelo hereda los sesgos del conjunto de entrenamiento del modelo base, no documentados aquí.
- Riesgo de alucinación: no cuantificado en la información disponible; al tratarse de un modelo generativo y de razonamiento, requiere validación de salidas.
- Multilingüismo: no se especifican idiomas soportados; podría no cubrir correctamente castellano en todos los registros.
- Condiciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución; se recomienda mantener las notas de licencia del modelo base.
- La librería MLX limita el despliegue a hardware Apple; para GPUs NVIDIA/AMD se necesita otra conversión.
- El recuento de parámetros del repositorio no está verificado; no debe usarse para inferir tamaño de pesos ni VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gpt-oss-20b-MLX-3bit
- Guía de Model Zoo: https://modelzoo.xylolabs.com/m/gpt-oss-20b-mlx-3bit/
- Repositorio ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de herramientas de cuantización Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Modelo base openai/gpt-oss-20b: https://huggingface.co/openai/gpt-oss-20b
- Paper/model card del modelo base: https://arxiv.org/abs/2508.10925
- Blog de OpenAI sobre gpt-oss: https://openai.com/index/introducing-gpt-oss/
- Guías de OpenAI Cookbook: https://cookbook.openai.com/topic/gpt-oss
- Formato harmony: https://github.com/openai/harmony
- Beneficios de gpt-oss (ejecución local y herramientas): https://github.com/openai/gpt-oss
- Benchmark detallado de las variantes: https://huggingface.co/Xylolabs/gpt-oss-20b-MLX-3bit/blob/main/BENCHMARKS.md
