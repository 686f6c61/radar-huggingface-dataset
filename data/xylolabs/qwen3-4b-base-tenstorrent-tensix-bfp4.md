# Xylolabs/Qwen3-4B-Base-Tenstorrent-Tensix-BFP4

## Resumen

Qwen3-4B-Base-Tenstorrent-Tensix-BFP4 es una versión cuantizada del modelo base Qwen/Qwen3-4B-Base, adaptada por Xylolabs para ejecutarse sobre las NPU Tensix de Tenstorrent. El modelo conserva la arquitectura transformer densa del original de Alibaba Qwen (4.411 millones de parámetros totales) pero sustituye los pesos de las capas de atención y MLP por formatos de coma flotante por bloques (bfloat4_b y bfloat8_b), propios del hardware Tensix y del stack tt-metal/ttnn.

La relevancia de esta ficha es doble: por un lado documenta un modelo de 4B parámetros con licencia Apache 2.0 y contexto nativo de 32.768 tokens (extensible a 131.072 mediante YaRN), útil para despliegues de generación de texto en entornos con recursos limitados; por otro, muestra un caso práctico de cuantización BFP4/BFP8 orientada a aceleradores no convencionales, con métricas de divergencia KL frente a BF16 publicadas por el autor (0,04765 para BFP4 y 0,00126 para BFP8 sobre 8.184 posiciones de texto en inglés y coreano).

El modelo es de tipo base, no instruido: continúa texto y no sigue instrucciones ni soporta tool calling de forma fiable. Su tokenizador conserva la plantilla de chat del modelo original, pero el comportamiento conversacional no está garantizado. Está pensado para pipelines de inferencia sobre Tenstorrent, no para uso directo como asistente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), con cuantización BFP4/BFP8 en capas de atención y MLP |
| Parametros totales | 4.411.424.256 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens nativos; extensible a 131.072 con YaRN (según model card upstream) |
| Tipos de cuantizacion | bfloat4_b (BFP4) y bfloat8_b (BFP8) en atención y MLP; resto en BF16 |
| Idiomas soportados | 119 idiomas según el modelo base Qwen3; el autor no detalla lista específica |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpetas `bfp4/`, `bfp4-packed/`, `bfp8/`, `bfp8-packed/`) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-4B-Base, un transformer denso preentrenado por Alibaba Qwen sobre 36 billones de tokens en 119 idiomas, con una mezcla enriquecida de datos de código, STEM, razonamiento, libros, multilingüe y sintético. La model card upstream menciona mejoras en arquitectura y técnicas de entrenamiento respecto a Qwen2.5, aunque el fragmento disponible se corta antes de detallarlas. No se especifica si hubo RLHF o DPO; al tratarse de un modelo base, lo habitual es que no incluya ajuste por preferencias.

La contribución de Xylolabs es la cuantización para Tensix: las matrices de atención y MLP se almacenan en formato block-floating-point (bfloat4_b o bfloat8_b), mientras el resto de pesos permanece en BF16. El repo incluye scripts `pack_tensix.py` y `verify_grid.py` para empaquetar y verificar los pesos en tiles de Tensix, y las carpetas `-packed` contienen los mismos valores almacenados como bytes de tile Tensix, cargables con tensix-runner (commit 1cd8d64 o posterior). La fidelidad se mide con divergencia KL frente a BF16 sobre 8.184 posiciones de WikiText-2 y Wikipedia en coreano.

## Capacidades

- Generación de texto autoregresiva (modelo base, continúa texto; no es instruido).
- Razonamiento y conocimiento general heredados del preentrenamiento de Qwen3-4B-Base.
- Capacidad multilingüe amplia (119 idiomas en el modelo original).
- Soporte de código y matemáticas derivado del corpus de preentrenamiento.
- No soporta tool calling ni function calling de forma nativa (modelo base).
- No soporta agentes ni razonamiento multi-paso guiado por instrucciones.
- No incluye modo thinking ni etiquetas think (el modelo base no las usa).
- No incluye visión ni audio.
- Inferencia sobre NPU Tenstorrent Tensix mediante tt-metal/ttnn; también cargable en transformers con `device_map="auto"` en BF16.

## Casos de uso

- Generación de texto en entornos Tenstorrent: el modelo está empaquetado para ejecutarse en NPU Tensix con ttnn, lo que permite desplegar generación de texto en hardware de bajo consumo energético sin GPU convencional.
- Completado de texto y autocompletado en editores: al ser un modelo base, encaja en tareas de continuación de texto donde no se requiere seguimiento de instrucciones.
- Experimentación con cuantización BFP4/BFP8: sirve como referencia para investigadores que quieran medir el impacto de la cuantización block-floating-point en un transformer de 4B, con métricas KL publicadas.
- Fine-tuning posterior sobre tareas específicas: la licencia Apache 2.0 y el formato safetensors permiten ajustar el modelo para clasificación, extracción o resumen una vez adaptado.
- Evaluación comparativa de hardware: útil para comparar throughput y latencia entre Tensix, GPU y CPU con el mismo modelo base.
- Generación de datos sintéticos en pipelines de investigación: el modelo puede producir continuaciones de texto para aumentar corpus, siempre con revisión humana.
- Prototipado de asistentes en idiomas minoritarios: gracias a la cobertura de 119 idiomas del modelo original, puede servir de base para experimentos multilingües.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor publica métricas de fidelidad de cuantización:

| Formato | Tamano empaquetado (GB) | KL media vs BF16 |
|---|---|---|
| BFP4 (`bfp4/`) | 2,822 | 0,04765 |
| BFP4 packed (`bfp4-packed/`) | 3,607 | 0,04765 |
| BFP8 (`bfp8/`) | 4,639 | 0,00126 |
| BFP8 packed (`bfp8-packed/`) | 5,424 | 0,00126 |

La KL se calcula sobre 8.184 posiciones de WikiText-2 (inglés) y Wikipedia en coreano.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 8,8 GB para los 4.411 millones de parámetros, más overhead de activaciones y KV cache.
- VRAM estimada en BFP4: alrededor de 2,8 GB empaquetado (3,6 GB en versión packed); en BFP8, 4,6 GB (5,4 GB packed).
- GPU recomendadas: RTX 4090 (24 GB) o A100/H100 para BF16; cualquier GPU con 8 GB o más para BFP4 en transformers.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4070, RTX 4090 y similares con cuantización BFP4/BFP8.
- Despliegue: transformers con `device_map="auto"`; en Tensix mediante ttnn/tt-metal y tensix-runner (commit 1cd8d64 o posterior). No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3-4B-Base-Tenstorrent-Tensix-BFP4 | 4,41B | 32.768 (131.072 con YaRN) | Apache 2.0 | Hugging Face, pesos BFP4/BFP8 |
| Qwen/Qwen3-4B-Base | 4,41B | 32.768 (131.072 con YaRN) | Apache 2.0 | Hugging Face, BF16 |
| Qwen2.5-3B | 3,09B | 32.768 | Apache 2.0 | Hugging Face |
| Llama-3.2-3B | 3,21B | 131.072 | Llama 3.2 Community License | Hugging Face |

No se dispone de datos de rendimiento comparativo (benchmarks) en la información proporcionada para establecer diferencias cuantitativas entre estos modelos.

## Limitaciones y advertencias

- Es un modelo base: no sigue instrucciones, no soporta tool calling y puede producir continuaciones incoherentes si se usa como asistente.
- Riesgo de alucinación inherente a modelos de 4B parámetros, especialmente en tareas de conocimiento factual.
- La cuantización BFP4 introduce una divergencia KL de 0,04765 frente a BF16, lo que puede degradar la calidad en tareas sensibles; BFP8 es mucho más fiel (0,00126).
- Sesgos conocidos: no documentados en la información disponible; hereda los sesgos del corpus de preentrenamiento de Qwen3.
- Limitaciones de idioma: aunque el modelo base cubre 119 idiomas, el autor no detalla el rendimiento por idioma ni garantiza calidad uniforme.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el aviso NOTICE debe conservarse y las modificaciones deben documentarse.
- El despliegue en Tensix requiere el stack tt-metal/ttnn y tensix-runner en una versión concreta; no es portable a GPU sin convertir los pesos.
- No se han publicado benchmarks estándar, por lo que la comparación con otros modelos de 4B es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Base-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Model card upstream: https://huggingface.co/Qwen/Qwen3-4B-Base/blob/906bfd4b4dc7f14ee4320094d8b41684abff8539/README.md
- Repositorio de código: https://github.com/XylolabsInc/tensix-bfp-gptq
- Tensix runner: https://github.com/XylolabsInc/tensix-runner/tree/1cd8d64fb829993e939e63bf24aa222678e4f3c6
- Documentación Tenstorrent: https://docs.tenstorrent.com
- Paper de referencia: arxiv:2505.09388
