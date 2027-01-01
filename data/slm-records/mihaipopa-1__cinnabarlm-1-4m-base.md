# SLM-Records/MihaiPopa-1__CinnabarLM-1.4M-Base

## Resumen
CinnabarLM 1.4M-Base es un modelo de lenguaje extremadamente pequeno (aproximadamente 1,4 millones de parametros segun la model card, 1.508.480 segun los metadatos del Hub) publicado por el usuario SLM-Records en el repositorio `MihaiPopa-1__CinnabarLM-1.4M-Base`. Se trata de un experimento de "tiny LLM" con arquitectura tipo Llama, entrenado durante unos 26,75 minutos en una GPU T4 en Google Colab sobre aproximadamente 30 millones de tokens del dataset FineWeb (snapshot CC-MAIN-2025-26).

El modelo es relevante no por su rendimiento en tareas reales, sino como demostracion reproducible de que es posible entrenar un transformer funcional con un presupuesto minimo de computo. Su tamano (unos 6 MB) y su licencia Apache 2.0 lo hacen util para experimentos educativos, pruebas de pipelines de entrenamiento e investigacion sobre escalado y tokenizacion.

Dado su tamano y entrenamiento (30M de tokens, 10.000 pasos), no debe esperarse capacidad de razonamiento, codigo ni generacion util en produccion: es un modelo base que solo completa texto en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (RoPE, RMSNorm, sin sesgo) |
| Parametros totales | 1.508.480 (metadatos del Hub; la model card indica "1.4M") |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens (`max_position_embeddings`), indicado como "maybe 2048" por el autor |
| Tipos de cuantizacion | no disponible (pesos en fp16/safetensors; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato PyTorch para transformers) |

Configuracion detallada del modelo:

| Parametro | Valor |
|---|---|
| `hidden_size` | 128 |
| `intermediate_size` | 128 |
| `num_hidden_layers` | 4 |
| `num_attention_heads` | 4 |
| `max_position_embeddings` | 2048 |
| `rms_norm_eps` | 1e-5 |
| `initializer_range` | 0.02 |
| `use_cache` | True |
| `tie_word_embeddings` | False |
| `rope_theta` | 10000.0 |
| Tokenizer | Llama 3 (Tiktoken/BPE) con vocabulario de 4096 tokens |

## Arquitectura y entrenamiento
El modelo es un transformer decoder-only de estilo Llama con 4 capas, dimensiones ocultas de 128 y 4 cabezas de atencion. Usa RMSNorm, codificacion posicional rotatoria (RoPE con `rope_theta` 10000) y embeddings de tokens y de salida sin compartir (`tie_word_embeddings: False`). El tokenizador deriva del de Llama 3 pero con un vocabulario reducido a 4096 tokens, lo que reduce el coste de los embeddings y del softmax final.

El entrenamiento uso el dataset FineWeb (snapshot CC-MAIN-2025-26) con unos 30 millones de tokens y un corte de conocimiento de junio de 2025. La configuracion documentada es: 10.000 pasos maximos, batch efectivo de 32 (8 por dispositivo x 4 pasos de acumulacion), tasa de aprendizaje 6e-4, weight decay 0.01, warmup de 500 pasos, scheduler coseno, fp16 activado, guardado cada 2000 pasos y logging cada 100 pasos. No se documenta RLHF, DPO ni ninguna etapa de ajuste por instrucciones; es un modelo puramente base entrenado con perdida de prediccion siguiente token.

## Capacidades
- Generacion de texto en ingles en modo completado (continuacion de prefijo); no es un modelo de chat ni de instrucciones.
- Ventana de contexto nominal de 2048 tokens, aunque con un entrenamiento de solo 30M de tokens el modelo rara vez aprovechara contextos largos de forma util.
- Codigo, matematicas y razonamiento multi-paso: no disponibles de forma fiable por el tamano y el volumen de entrenamiento.
- Tool calling / function calling: no soportado (no hay formato de chat ni entrenamiento de instrucciones).
- Capacidades de agente o multi-step reasoning: no disponibles.
- Multilingue: no; solo ingles.
- Capacidades especiales (vision, audio, modo pensamiento): no disponibles.

## Casos de uso
- Docencia e investigacion sobre entrenamiento de LLMs: el modelo y su configuracion publicada permiten reproducir un entrenamiento completo en menos de 30 minutos en una T4, ideal para explicar tokenizacion, RoPE o el efecto del tamano de vocabulario en un aula.
- Pruebas de pipelines de entrenamiento y evaluacion: sirve como modelo de juguete para validar scripts de `transformers`, bucles de entrenamiento, checkpoints y conversion de formatos sin gastar horas de GPU.
- Prototipado de interfaces de generacion de texto: al pesar unos 6 MB y cargar en cualquier entorno, permite probar integraciones tecnicas (APIs, streaming, servidores de inferencia) antes de sustituir por un modelo util.
- Benchmark de infraestructura de inferencia: util para medir latencia por token y overhead de arranque en frameworks como vLLM, llama.cpp u Ollama en entornos de desarrollo.
- Experimentos de tokenizacion reducida: su vocabulario de 4096 tokens con tokenizador heredado de Llama 3 es un caso de estudio para medir el impacto del tamano del vocabulario en modelos pequenos.
- Generacion de continuaciones simples para demos o visualizaciones educativas en aplicaciones donde la calidad del texto no es una exigencia real (por ejemplo, juguetes generativos o pruebas de interfaz).

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: menos de 1 GB en fp16 (unos 6 MB de pesos segun la model card, mas overhead de activaciones y cache KV para 2048 tokens). Cabe en CPU con margen amplio.
- GPU recomendadas: ninguna en particular; cualquier GPU consumer (GTX 1050 Ti en adelante, RTX 4090, RTX 3060) o incluso CPU sin GPU dedicada.
- Cabe en cualquier GPU consumer actual y en la mayoria de GPUs integradas; el entrenamiento documentado se realizo en una NVIDIA T4.
- Opciones de despliegue: `transformers` (formato nativo safetensors); conversiones a GGUF para llama.cpp u Ollama son viables tecnicamente aunque no se documentan en la model card; vLLM o TGI son compatibles en principio con arquitecturas Llama pero no hay datos publicados de compatibilidad ni rendimiento.
- Latencia y throughput: no disponibles; por el tamano, con un presupuesto tipico de 4096 tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Fuente |
|---|---|---|---|---|
| CinnabarLM 1.4M (este) | ~1,4M | 2048 | Apache 2.0 | Hugging Face (`SLM-Records`) |
| MicroLM-1M | ~1M | no disponible | no disponible | Hugging Face (`CromIA/MicroLM-1M`) |
| Spark 4 5M | ~5M | no disponible | no disponible | Hugging Face (`LH-Tech-AI/Spark-5M-Base-v4`) |
| Tenete 8M | ~8M | no disponible | no disponible | Hugging Face (`Harley-ml/Tenete-8M`) |

El autor cita esos tres modelos como predecesores de la misma categoria de "tiny LLMs" para completado de texto. No hay datos de benchmarks comparativos publicados para ninguno de ellos en la informacion disponible.

## Limitaciones y advertencias
- Solo completado de texto: no esta ajustado por instrucciones y no responde a preguntas ni sigue prompts conversacionales.
- Solo ingles: el entrenamiento se realizo unicamente con FineWeb en ingles; el rendimiento en otros idiomas es, en la practica, inexistente.
- Riesgo alto de alucinacion y de texto incoherente: con 1,4M de parametros y 30M de tokens de entrenamiento, el modelo produce continuaciones localmente plausibles pero no fiablemente coherentes ni veraces.
- Conocimiento limitado a junio de 2025 (fecha de corte del snapshot de vehículos de datos) y solo a lo que pueda contener el volumen de entrenamiento.
- Contexto: los 2048 tokens son un limite arquitectonico; el autor lo describe como "maybe 2048" y no se ha validado empiricamente.
- Licencia Apache 2.0: permite uso comercial y modificaciones, pero al ser un modelo base no apto para aplicaciones de produccion reales.
- Repositorio con 0 descargas y 0 "likes" en el momento de la consulta; tamano de repo reportado de 0.0 GB (redondeo) y sin tarjetas de evaluacion ni pruebas de calidad.
- Caveat de produccion: no usar como componente en un sistema orientado a usuarios finales; cualquier valor debe limitarse a fines educativos o de investigacion.

## Enlaces
- Hugging Face: https://huggingface.co/SLM-Records/MihaiPopa-1__CinnabarLM-1.4M-Base
- Dataset FineWeb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- MicroLM-1M (modelo comparable citado): https://huggingface.co/CromIA/MicroLM-1M
- Spark 4 5M (modelo comparable citado): https://huggingface.co/LH-Tech-AI/Spark-5M-Base-v4
- Tenete 8M (modelo comparable citado): https://huggingface.co/Harley-ml/Tenete-8M
