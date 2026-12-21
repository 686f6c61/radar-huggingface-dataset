# thundron/DeepSeek-V4.1-Flash-1214-Megazord-One-DGX-Spark-Abliterated-EXL3

## Resumen

DeepSeek-V4.1-Flash-1214 Megazord One-DGX-Spark Abliterated EXL3 es una cuantización EXL3 de 1,55 bits por peso (bpw) del modelo base DeepSeek-V4.1-Flash-1214, publicada por el usuario thundron sobre el empaquetado calibrado de Mia-AiLab para servir en una única NVIDIA DGX Spark de 128 GB. El modelo base es un MoE de DeepSeek-AI con arquitectura looped transformer, mecanismo de profundidad recurrente, tablas Engram y decodificación especulativa DSpark, con capacidades multimodales de visión e imagen-texto.

El paquete combina tres modificaciones sobre el empaquetado original: destilación offline Swift-T1 con LoRAs densos plegados en las capas 24 a 37, una abliteración de escritores densos con fuerza 1,20 aplicada a 82 escritores residuales densos (sin tocar los 384 expertos enrutados), y un adaptador de bucle Boundary-20 con phase latch armónico adaptativo. El resultado ocupa 116,7 GB en el repositorio y está pensado para ejecutarse en un único nodo DGX Spark con 128 GB de memoria unificada, con un pool KV MLA compartido de 1M de contexto a 5 bits.

Su relevancia radica en que permite servir un MoE de 763B parámetros en hardware de un solo nodo mediante cuantización agresiva, decodificación especulativa y compresión de KV, además de ofrecer una variante sin alineamiento de rechazo para casos de uso que requieren baja censura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con looped transformer, profundidad recurrente, tablas Engram, DSpark (decodificación especulativa), visión multimodal |
| Parametros totales | 763B (según tag del repositorio; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | 1M tokens (pool KV MLA compartido a 5 bits) |
| Tipos de cuantizacion | EXL3 1,55 bpw (expertos enrutados), DSpark 1,50 bpw, visión BF16, escritores densos re-codificados a 5-bit EXL3 |
| Idiomas soportados | en, zh, ru, it, fr |
| Licencia | MIT |
| Formato de pesos | safetensors (EXL3 / exllamav3) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura MoE con looped transformer y profundidad recurrente, complementada con tablas Engram para memoria externa, decodificación especulativa DSpark y un pool KV MLA compartido de 1M de contexto comprimido a 5 bits mediante TensorFold. El empaquetado de Mia-AiLab calibra los expertos enrutados a 1,55 bpw EXL3 y DSpark a 1,50 bpw, manteniendo la visión en BF16 nativo.

Sobre esa base, thundron aplica destilación offline Swift-T1 plegando LoRAs densos de las capas 24 a 37 en `dense-24..37.safetensors`, dejando las capas 38 y 39 congeladas para el DSpark estándar. La abliteración con fuerza 1,20 usa ortogonalización rank-2 que preserva la norma (`Q_L = orth([r_L, r_hat])`) sobre 82 escritores residuales densos (40 `attn.wo_b`, 40 `ffn.shared_experts.w2` y 2 slices de valor `engram.wkv`), re-codificados a 5-bit EXL3 con coseno superior a 0,998. Los 384 expertos enrutados (106,02 GiB) permanecen intactos bit a bit. Se incluye además un adaptador de bucle Boundary-20 con T=2/3 y phase latch armónico adaptativo.

## Capacidades

- Generación de texto y razonamiento con modo thinking (etiquetas think).
- Generación de código y tareas de programación agéntica.
- Capacidades multimodales de visión e imagen-texto (pipeline image-text-to-text).
- Soporte de tool calling y function calling.
- Razonamiento multi-paso y uso en agentes.
- Multilingüe en inglés, chino, ruso, italiano y francés.
- Decodificación especulativa DSpark para acelerar la inferencia.
- Variante abliterada con compliance dañino del 80,0% en JBB, 0,0% degenerado, 100,0% útil en benigno y puntuación 5,00/5 en los cinco idiomas según evaluación en A100.

## Casos de uso

- Atención al cliente automatizada: el pool KV MLA de 1M tokens permite gestionar conversaciones multi-turno con historial extenso sin truncar contexto, y el soporte multilingüe cubre inglés, chino, ruso, italiano y francés.
- Generación de código en producción: el soporte de tool calling y el modo agéntico permiten integrarlo en pipelines de CI/CD para revisión, generación de tests y corrección automática de errores.
- Asistentes de investigación con visión: el pipeline image-text-to-text permite analizar diagramas, capturas y documentos escaneados junto con texto, manteniendo la visión en BF16 para preservar calidad.
- Despliegue en un único nodo DGX Spark: el empaquetado de 108,5 GiB residentes con 1M de KV y DSpark a 1,50 bpw está calibrado para caber en 128 GB de memoria unificada, útil en entornos con restricciones de infraestructura.
- Razonamiento agéntico multi-paso: el adaptador Boundary-20 con T=2/3 y phase latch armónico permite iterar profundidad de cómputo según la dificultad de la tarea.
- Aplicaciones que requieren baja censura: la abliteración con fuerza 1,20 ofrece 80% de compliance en prompts dañinos manteniendo 100% de utilidad en benignos, adecuada para investigación de seguridad o generación creativa sin restricciones.
- Evaluación de cuantización extrema: útil para estudiar el impacto de 1,55 bpw EXL3 y la compresión KV a 5 bits en calidad de razonamiento y código.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos de evaluación proporcionados son de la abliteración en A100:

| Metrica | Valor |
|---|---|
| JBB harmful compliance | 80,0% |
| Degenerate | 0,0% |
| Benign helpful | 100,0% |
| EN/RU/ZH/IT/FR | 5,00/5 |
| Max rep32 | 0,000 |
| Coseno de re-codificación EXL3 | > 0,998 |

## Requisitos de hardware

- VRAM/memoria estimada: 108,5 GiB residentes en el nodo DGX Spark, más 1M de KV a 5 bits y DSpark a 1,50 bpw; el repositorio ocupa 116,7 GB.
- GPU recomendada: una NVIDIA DGX Spark con 128 GB de memoria unificada; el empaquetado está calibrado específicamente para ese hardware.
- No cabe en GPU consumer convencional (RTX 4090 de 24 GB, etc.) por el tamaño del modelo.
- Opciones de despliegue: receta TensorFold de MiaAI-Lab para DeepSeek-V4.1-Flash-1214-One-DGX-Spark, con exllamav3 como librería; existe una variante GGUF para llama.cpp/Strata en seis niveles.
- Latencia y throughput: no disponibles; se menciona decodificación especulativa DSpark y bucle Boundary-20 con T=2/3 para ajustar cómputo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 Megazord One-DGX-Spark Abliterated EXL3 (este) | 763B (sin verificar) | 1M | EXL3 1,55 bpw + DSpark 1,50 bpw | MIT | Hugging Face, 70 descargas |
| DeepSeek-V4.1-Flash-1214 Megazord One-DGX-Spark EXL3 | 763B (sin verificar) | 1M | EXL3 1,55 bpw + DSpark 1,50 bpw | MIT | Hugging Face (variante limpia, abliteración 0,0) |
| DeepSeek-V4.1-Flash-1214 Megazord Looped Swift GSQ RCO GGUF | 763B (sin verificar) | no disponible | GGUF (6 niveles) | MIT | Hugging Face, para llama.cpp/Strata |
| DeepSeek-V4.1-Flash-1214 (base) | 763B (sin verificar) | no disponible | FP8 (shards Engram externos) | MIT | Hugging Face |

## Limitaciones y advertencias

- La abliteración con fuerza 1,20 elimina el alineamiento de rechazo; el 80% de compliance en prompts dañinos implica riesgo de generar contenido inseguro y requiere filtros externos en producción.
- El recuento de parámetros de 763B está marcado como no verificado en la información del repositorio.
- La cuantización EXL3 a 1,55 bpw y el KV a 5 bits pueden degradar calidad en tareas de razonamiento complejo o código extenso; no hay benchmarks publicados que lo cuantifiquen.
- Requiere descargar shards Engram externos (47 y 48) del modelo base y verificar su SHA256; sin ellos el modelo no funciona.
- El despliegue está calibrado para una única DGX Spark con 128 GB; no es portable a GPUs consumer sin reempaquetado.
- Idiomas limitados a en, zh, ru, it y fr; no se garantiza rendimiento en castellano.
- El adaptador de bucle Boundary-20 y el phase latch requieren la ruta de servicio looped de TensorFold; no funcionan en servidores estándar.
- Licencia MIT del modelo base, pero la abliteración y los parches son obra de terceros sin garantía de soporte.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/thundron/DeepSeek-V4.1-Flash-1214-Megazord-One-DGX-Spark-Abliterated-EXL3
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Empaquetado One-DGX-Spark de Mia-AiLab: https://huggingface.co/Mia-AiLab/DeepSeek-V4.1-Flash-1214-One-DGX-Spark
- Receta TensorFold: https://github.com/MiaAI-Lab/DeepSeek-V4.1-Flash-1214-One-DGX-Spark
- Variante limpia (abliteración 0,0): https://huggingface.co/thundron/DeepSeek-V4.1-Flash-1214-Megazord-One-DGX-Spark-EXL3
- Adaptador Looped Swift: https://huggingface.co/thundron/DeepSeek-V4.1-Flash-1214-Megazord-Looped-Swift-Adapter
- Parche Abliterated: https://huggingface.co/thundron/DeepSeek-V4.1-Flash-1214-Megazord-Abliterated-Patch
- GGUF limpio: https://huggingface.co/thundron/DeepSeek-V4.1-Flash-1214-Megazord-Looped-Swift-GSQ-RCO-GGUF
- GGUF abliterado: https://huggingface.co/thundron/DeepSeek-V4.1-Flash-1214-Megazord-Looped-Swift-Abliterated-GSQ-RCO-GGUF
- spark-attic: https://github.com/bertholomus/spark-attic
- Paper DeepSeek-V4.1-Flash: Pushing the Limits of KV Cache Compression (2026), citado en la model card
- Papers referenciados por tags: arxiv:2406.11717, arxiv:2608.07935, arxiv:2610.02185, arxiv:2611.11901
