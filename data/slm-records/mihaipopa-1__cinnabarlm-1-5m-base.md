# SLM-Records/MihaiPopa-1__CinnabarLM-1.5M-Base

## Resumen

CinnabarLM 1.5M Base es un modelo de lenguaje de tipo Llama, desarrollado por el usuario SLM-Records, con 1.705.088 parámetros totales. Forma parte de la categoría de "tiny models" orientados a la experimentación sobre el entrenamiento de LLMs a pequeña escala con recursos muy limitados: fue entrenado durante aproximadamente 28 minutos en una T4 de Google Colab.

El modelo resuelve un problema fundamentalmente educativo y de investigación: explorar hasta qué punto se puede entrenar un transformer tipo Llama basado en BPE con una ventana de contexto de 2048 tokens. Se entrenó sobre 50 millones de tokens del snapshot CC-MAIN-2025-26 del dataset FineWeb, con fecha de corte de junio de 2025.

Es relevante como referencia reproducible de entrenamiento: 10.000 pasos, tamaño de lote efectivo 32, LR 6e-4 con scheduler coseno, en fp16. En el momento de la consulta, el modelo no tiene descargas ni likes en el Hub, y su autor lo ha publicado el 31 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (decoder-only) |
| Parametros totales | 1.705.088 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens (según max_position_embeddings; el autor indica "maybe 2048") |
| Tipos de cuantizacion | no disponible (pesos originales en safetensors, entrenamiento en fp16) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Arquitectura transformer decoder-only inspirada en Llama: hidden_size 128, intermediate_size 256, 4 capas ocultas, 4 cabezas de atención, RMSNorm con rms_norm_eps 1e-5, RoPE con rope_theta 10000.0, initializer_range 0.02, use_cache True y tie_word_embeddings False. Tokenizer basado en Llama 3 (Tiktoken/BPE) con vocabulario de 4096 tokens.

Entrenamiento: 50 millones de tokens de FineWeb (CC-MAIN-2025-26), 10.000 pasos con batch efectivo de 32 (per_device_train_batch_size 8, gradient_accumulation_steps 4), learning_rate 6e-4, weight_decay 0.01, warmup_steps 500, scheduler coseno, fp16 activado. No hay indicios de RLHF, DPO ni instrucción posterior: es un modelo base puro, pensado únicamente para completar texto.

## Capacidades

- Generación de texto en inglés mediante continuación de prompt.
- Capacidades multilingües: no; el modelo solo se entrenó con datos en inglés.
- Instrucción y chat: no; es un modelo base sin ajuste por instrucciones.
- Tool calling / function calling: no disponible.
- Razonamiento agéntico o multi-paso: no disponible de forma fiable a este tamaño y estado.
- Modo de razonamiento explícito (etiquetas think): no disponible.
- Visión, audio u otras modalidades: no disponible.
- Contexto de 2048 tokens, suficiente para fragmentos cortos de texto.

## Casos de uso

- Experimentación docente sobre preentrenamiento: permite reproducir un pipeline completo de entrenamiento de un LLM tipo Llama en una sola GPU T4 de Colab en menos de media hora, con una configuración de 10.000 pasos documentada.
- Estudio de dinámicas de entrenamiento a escala mínima: con 1,7M de parámetros y 50M de tokens, es útil para medir pérdida, sobreajuste, efecto del LR y de la ventana de contexto en un entorno controlado.
- Prototipado de tokenizadores y vocabularios de 4096 tokens: sirve para validar configuraciones de BPE y embeddings en un modelo pequeño antes de escalar.
- Benchmark interno de infraestructura de inferencia: con solo 6 MB de pesos, es adecuado para probar latencias, batching y contenedores de despliegue sin coste de GPU.
- Investigación sobre cotas inferiores de parámetros en NLP: comparaciones cuantitativas con otros modelos del rango 1M-5M (MicroLM, Spark, Tenete) para analizar cuánto conocimiento lingüístico emerge con 1,7M parámetros.
- Generación de texto de relleno o sintético en inglés cuando no se requiere coherencia semántica: por ejemplo, tareas de load testing de pipelines de texto o generación de tokens aleatorios con distribución real.
- Base de partida para fine-tuning de tareas muy acotadas en inglés: si el contexto es corto y la tarea es predecible (clasificación débil, autocompletado de plantillas), puede actuar como cota mínima de rendimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El propio autor incluye únicamente ejemplos cualitativos de continuación de texto en tres prompts ("Take some time to show you how this LLM generates text:", "Mihai Popa, which is 15 years old, which the person likes" y "Even though Striders also require a stick item"). Las salidas muestran texto en inglés sintácticamente plausible en las primeras frases y deriva semántica rápida, lo que es consistente con un modelo de 1,7M de parámetros entrenado sobre 50M de tokens.

## Requisitos de hardware

- VRAM para inferencia: unos pocos MB; con pesos en fp16 el modelo ocupa ~3,4 MB y con cuantización de 8 bits ~1,7 MB. El peso del repo es de ~0,0 GB según el Hub (el autor menciona 6 MB en el README).
- GPU recomendadas: cualquier GPU; fue entrenado en una NVIDIA T4 en Colab.
- Cabe sin problema en GPU consumer (GTX 10-series en adelante, RTX 3060/4090), en CPU y en dispositivos embebidos.
- Opciones de despliegue: Transformers (PyTorch) es la vía natural por el formato safetensors. vLLM, TGI, llama.cpp y Ollama son viables si se convierte a GGUF, pero no hay evidencias publicadas de conversión ni de pruebas con esos backends.
- Latencia y throughput: no disponible. Dado el tamaño, se esperan latencias muy bajas por token y throughputs altos con batch grande, pero sin mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Base/Instruido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CinnabarLM 1.5M Base | 1.705.088 | 2048 | Base (solo continuación) | apache-2.0 | Hugging Face (SLM-Records) |
| MicroLM-1M (CromIA) | ~1M | no disponible | Base | no disponible en la información | Hugging Face |
| Spark 4 5M Base (LH-Tech-AI) | ~5M | no disponible | Base | no disponible en la información | Hugging Face |
| Tenete 8M (Harley-ml) | ~8M | no disponible | Base | no disponible en la información | Hugging Face |

Los tres modelos comparados se citan expresamente en la model card como referentes de la categoría de tiny LLMs. No hay benchmarks públicos que permitan comparar rendimientos; las diferencias conocidas se limitan a tamaño, procedencia y configuración.

## Limitaciones y advertencias

- Modelo base: solo completa texto; no está ajustado por instrucciones y no se comporta como asistente.
- Solo inglés: entrenado exclusivamente sobre FineWeb, por lo que no se debe usar en castellano ni en tareas multilingües.
- Alto riesgo de alucinación y deriva semántica: con 1,7M de parámetros y 50M de tokens de entrenamiento, el conocimiento factual es prácticamente nulo. Las muestras del autor lo confirman.
- Contexto de 2048 tokens: la propia model card matiza que la ventana es "maybe 2048", por lo que la longitud efectiva de contexto no está verificada empíricamente.
- Licencia Apache 2.0: permite uso comercial y modificación, pero sin garantía expresa de idoneidad; conviene no apoyar decisiones de producción en este modelo.
- Sin ajuste de seguridad ni filtros: al ser un modelo base entrenado sobre datos web, puede reproducir sesgos y contenido de la fuente de datos. No hay datos publicados sobre sesgos evaluados.
- Disponibilidad: en el momento de la consulta el modelo no tiene descargas ni likes en el Hub, lo que indica que no hay una comunidad que lo mantenga o lo audite.
- Tamaño efectivo: aunque el repositorio figura como 0,0 GB, el autor cifra el peso en 6 MB; esto puede deberse al redondeo del Hub o a que el repositorio se acaba de crear.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/SLM-Records/MihaiPopa-1__CinnabarLM-1.5M-Base
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- MicroLM-1M (referencia citada): https://huggingface.co/CromIA/MicroLM-1M
- Spark 4 5M Base (referencia citada): https://huggingface.co/LH-Tech-AI/Spark-5M-Base-v4
- Tenete 8M (referencia citada): https://huggingface.co/Harley-ml/Tenete-8M
