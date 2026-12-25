# ray0rf1re/hyperNix.4.0.2-nano-core

## Resumen

hyperNix.4.0.2-nano-core es un modelo de lenguaje de 3,48 millones de parámetros desarrollado por ray0rf1re, entrenado desde cero en la arquitectura propietaria HyperNix0xV3 y publicado bajo la librería `hypernix`. Se trata de una continuación de `ray0rf1re/hyperNix.4.0.1-nano` mediante un preentrenamiento adicional de 149,4 millones de tokens orientado a refinar la coherencia del texto generado. El modelo está pensado como experimento de investigación a pequeña escala, no como un asistente de producción.

El modelo se distribuye en formato safetensors, con un tamaño de repo de 0,0 GB (los pesos ocupan apenas unos megas), y está especializado exclusivamente en inglés. Su relevancia radica en ser un ejemplo reproducible de entrenamiento "from scratch" de un modelo de lenguaje minúsculo, con logs de TensorBoard públicos y una receta de datos y optimizador completamente documentada. La licencia MITNC-1.0 es una licencia propia del autor, source-available pero no aprobada por OSI.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HyperNix0xV3 (arquitectura propietaria, no se detalla si es transformer puro; ventana de atención denominada "Tidepool") |
| Parametros totales | 3.481.172 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1664 tokens por paso de entrenamiento; ventana Tidepool ampliada de 128 a 512 en esta etapa |
| Tipos de cuantizacion | no disponible (entrenado en fp32; no se documentan cuantizaciones publicadas) |
| Idiomas soportados | inglés (`en`) |
| Licencia | MITNC-1.0 (`LicenseRef-MITNC-1.0`, source-available, no OSI-approved) |
| Formato de pesos | safetensors (librería `hypernix`; existe copia en formato Transformers en `ray0rf1re/hyperNix.4.0.2-nano-core-hf`) |

## Arquitectura y entrenamiento

La arquitectura es HyperNix0xV3, una arquitectura propia del autor cuyo detalle interno no se publica en la model card; se menciona una ventana de atención llamada Tidepool que se amplió de 128 a 512 posiciones en esta etapa, manteniendo el mismo layout de pesos y el mismo tokenizador que el modelo base. El modelo se entrenó en fp32 sobre una NVIDIA GeForce GTX 1080 de 8 GB, con PyTorch 2.14.1 y CUDA 12.6, lo que da una idea del reducido coste computacional del experimento.

Esta etapa de preentrenamiento adicional consumió 149.413.888 tokens en 2.806 pasos (53.248 tokens por paso, contexto de 1664), con una duración de 6,5 horas y el optimizador PressureCookerV7 balanced con momento en fp32 y LR máximo de 0,0008 con decaimiento coseno. La pérdida en held-out bajó de 5,514 a 3,700. Los datos se transmitieron en streaming: fineweb-edu (85,2 M tokens), smollm-corpus (31,0 M), Wikipedia (25,0 M), finemath (8,0 M) y citas de Abirate/english_quotes (0,18 M). El modelo padre se entrenó además con AO3-2020, Stack v3 y Nemotron-Pretraining-SFT-v1. No se documenta RLHF ni DPO.

## Capacidades

- Generación de texto en inglés, con coherencia limitada a frases cortas.
- Capacidad muy incipiente de completar código: los ejemplos publicados por el autor muestran salidas rotas.
- Aritmética básica muy poco fiable (el ejemplo de 12 + 30 produce una respuesta incoherente).
- No hay soporte documentado de tool calling ni function calling.
- No hay soporte documentado de agentes ni razonamiento multi-paso.
- Monolingüe: solo inglés.
- No se documentan modos de razonamiento ni etiquetas think, ni capacidades de visión o audio.

## Casos de uso

- Investigación educativa sobre entrenamiento desde cero: el modelo sirve como caso de estudio reproducible para analizar curvas de pérdida, recetas de datos y optimizadores en modelos de menos de 4 M de parámetros.
- Experimentación con arquitecturas propias: permite validar la librería `hypernix` y la arquitectura HyperNix0xV3 en un entorno de bajo coste (una GTX 1080).
- Benchmarking de pipelines de tokenización y streaming de datasets: la receta de datos está completamente documentada con presupuestos por fuente.
- Pruebas de integración de la librería `hypernix.wrap` en flujos de generación con `from_pretrained`, útil para desarrolladores que quieran familiarizarse con la API.
- Generación de texto breve y controlada en entornos de laboratorio donde se requiera un modelo mínimo para pruebas de latencia o de memoria.
- Estudio de licencias source-available: el caso MITNC-1.0 sirve para analizar implicaciones legales de licencias con partes excluidas.
- No es adecuado para atención al cliente, generación de código en producción, matemáticas ni tareas multilingües.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que los benchmarks no han terminado. El único dato cuantitativo es la pérdida en held-out: 5,514 antes y 3,700 después de esta etapa de entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 (3,48 M de parámetros); en la práctica cabe en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 8 GB; el propio autor entrenó en una NVIDIA GeForce GTX 1080 de 8 GB.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU moderna, incluidas GTX 1080, RTX 3060, RTX 4090, etc.
- Opciones de despliegue: la vía documentada es la librería `hypernix` (`pip install "hypernix[wrap]==0.73.3"`) y la copia en formato Transformers (`ray0rf1re/hyperNix.4.0.2-nano-core-hf`) con `trust_remote_code=True`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hyperNix.4.0.2-nano-core | 3,48 M | 512 (ventana Tidepool) / 1664 tokens por paso | en | MITNC-1.0 (source-available) | Hugging Face, librería `hypernix` |
| hyperNix.4.0.1-nano (modelo base) | no disponible | no disponible | en | no disponible | Hugging Face |
| Otros modelos de <10 M de parámetros | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Modelo de investigación minúsculo: el autor advierte de hechos erróneos, código roto y aritmética incorrecta.
- Sin ajuste de seguridad (no safety tuning).
- Monolingüe: solo inglés.
- Contexto efectivo muy corto (ventana Tidepool de 512 posiciones; 1664 tokens por paso en entrenamiento).
- Los ejemplos no editados publicados muestran salidas incoherentes en código y matemáticas.
- Licencia MITNC-1.0: source-available, no aprobada por OSI; excluye a Anthropic, PBC y afiliados cubiertos, y reserva derechos de minería de texto y datos frente a esas partes excluidas. Revisar el archivo LICENSE antes de cualquier uso comercial.
- Los datasets y componentes upstream mantienen sus propios términos; la licencia no relicencia materiales de terceros.
- No hay soporte documentado de cuantización, tool calling ni despliegue en motores estándar como vLLM o llama.cpp.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ray0rf1re/hyperNix.4.0.2-nano-core
- Modelo base: https://huggingface.co/ray0rf1re/hyperNix.4.0.1-nano
- Copia en formato Transformers: https://huggingface.co/ray0rf1re/hyperNix.4.0.2-nano-core-hf
- Licencia MITNC-1.0: https://github.com/the-shop/mitnc/blob/main/LICENSE
- Dataset fineweb-edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset smollm-corpus: https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset finemath: https://huggingface.co/datasets/HuggingFaceTB/finemath
- Dataset english_quotes: https://huggingface.co/datasets/Abirate/english_quotes
