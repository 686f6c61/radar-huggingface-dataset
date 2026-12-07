# sevastopaul2041/nanogpt-tinystories-51m

## Resumen

NanoGPT TinyStories 51M es un modelo de lenguaje de tipo GPT entrenado desde inicialización aleatoria por el usuario sevastopaul2041, publicado en Hugging Face. Se trata de una reproducción independiente del tutorial de entrenamiento de NanoGPT, ejecutada sobre la infraestructura Hugging Face Jobs, cuyo objetivo es demostrar el ciclo completo de entrenamiento de un transformer pequeño sobre el conjunto de datos TinyStories. No es un modelo destinado a producción, sino una pieza de evidencia reproducible de un pipeline de entrenamiento.

El modelo cuenta con aproximadamente 51 millones de parámetros, 8 capas de transformer, 8 cabezas de atención, dimensión de embedding de 512 y una longitud de contexto de 512 tokens. Utiliza el tokenizador de GPT-2 con un vocabulario de 50.257 tokens y está implementado en PyTorch con una arquitectura personalizada que no es directamente compatible con `from_pretrained()` de Transformers.

Su relevancia es fundamentalmente educativa y de investigación: permite estudiar el comportamiento de un modelo pequeño entrenado sobre un corpus sintético de cuentos infantiles simples, con un coste de cómputo estimado de 1,33 dólares y un tiempo de entrenamiento de menos de 30 minutos en una A100 de 80 GB. No se han publicado resultados de benchmarks formales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo GPT (NanoGPT) |
| Parametros totales | ~51 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible |
| Formato de pesos | checkpoint PyTorch (`model.pt`) con arquitectura personalizada; no compatible con `from_pretrained()` de Transformers |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de estilo GPT con 8 capas, 8 cabezas de atención, dimensión de embedding de 512 y vocabulario de 50.257 tokens (tokenizador GPT-2). El modelo fue entrenado desde inicialización aleatoria, sin pesos preentrenados, siguiendo el algoritmo y la arquitectura del tutorial original de NanoGPT. El checkpoint requiere la implementación personalizada de PyTorch disponible en el repositorio de GitHub del autor.

El entrenamiento se realizó sobre el dataset TinyStories (roneneldan/TinyStories) durante 57.860 pasos, procesando aproximadamente 474 millones de tokens en 28 minutos y 41 segundos sobre una NVIDIA A100 de 80 GB, con un coste estimado de 1,33 dólares. La pérdida de entrenamiento registrada al final fue de 1,258. No se menciona el uso de RLHF, DPO ni ninguna técnica de alineación posterior; tampoco se detalla la composición exacta del dataset más allá de su origen en TinyStories. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto autoregresiva en inglés, orientada a cuentos infantiles simples.
- Producción de narrativas cortas coherentes dentro de la ventana de 512 tokens.
- Reproducción de patrones estilísticos del corpus TinyStories (frases sencillas, vocabulario básico).
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de soporte documentado de agentes ni razonamiento multi-paso.
- Capacidades multilingües limitadas al inglés; no se reporta entrenamiento en otros idiomas.
- No dispone de modo thinking, visión, audio ni capacidades multimodales.
- No se documentan capacidades de código ni matemáticas.

## Casos de uso

- Docencia y formación en entrenamiento de LLM: el modelo sirve como ejemplo completo y reproducible de un pipeline de entrenamiento desde cero, con logs, metadatos de job y coste documentado, adecuado para cursos y talleres.
- Investigación sobre modelos pequeños: permite estudiar el comportamiento de un transformer de 51M parámetros sobre un corpus sintético controlado, útil para experimentos de escalado y análisis de pérdida.
- Generación de cuentos infantiles simples: dado su entrenamiento específico en TinyStories, puede producir narrativas cortas para prototipos de aplicaciones de cuentacuentos, siempre con revisión humana.
- Pruebas de infraestructura de inferencia: su tamaño reducido lo hace útil para validar pipelines de despliegue, scripts de muestreo y herramientas de evaluación antes de escalar a modelos mayores.
- Reproducción de experimentos: el repositorio de GitHub y los artefactos de entrenamiento permiten replicar el proceso y comparar resultados con variaciones de hiperparámetros.
- Benchmarking educativo de tokenizadores: al usar el tokenizador GPT-2 con vocabulario de 50.257 tokens, sirve para ilustrar el efecto del tokenizador en modelos pequeños y en corpus de vocabulario limitado.
- Demostraciones de bajo coste: con un coste de entrenamiento de 1,33 dólares, es viable para talleres prácticos donde los asistentes entrenan su propio modelo en una GPU en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta la pérdida de entrenamiento final (1,258) y no incluye evaluaciones formales de validación.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene ~51M parámetros; en fp32 ocupa aproximadamente 204 MB, en fp16 unos 102 MB y en int8 unos 51 MB, sin contar activaciones ni caché KV.
- GPU recomendadas: cualquier GPU moderna es suficiente; el entrenamiento se realizó en una NVIDIA A100 de 80 GB, pero la inferencia cabe holgadamente en GPUs de consumo.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 1-2 GB de VRAM (GTX 1050, RTX 3060, RTX 4090, etc.).
- Opciones de despliegue: el checkpoint es un `model.pt` de PyTorch con arquitectura personalizada; requiere el código del repositorio de GitHub (`sample.py`) y no es compatible directamente con vLLM, llama.cpp, Ollama o TGI sin conversión previa.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| NanoGPT TinyStories 51M | ~51M | 512 | no disponible | Hugging Face (0 descargas) | Reproducción educativa, sin benchmarks |
| GPT-2 small | 124M | 1024 | MIT | Hugging Face, ampliamente disponible | Modelo de referencia de OpenAI, preentrenado en corpus web |
| TinyStories-1M (original) | ~1M | 512 | no disponible | Hugging Face | Modelo del paper TinyStories, orientado a cuentos |
| NanoGPT Shakespeare | ~10M | 256 | MIT | GitHub (karpathy/nanoGPT) | Ejemplo del tutorial original de NanoGPT |

La comparación con GPT-2 small es la más directa en cuanto a arquitectura, aunque este modelo tiene menos de la mitad de parámetros y está entrenado exclusivamente sobre TinyStories en lugar de un corpus web general. Frente a los modelos del paper TinyStories, este modelo se sitúa en un rango de tamaño mayor que las variantes de 1M-10M y menor que las de 100M+.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados, pero al entrenarse sobre un corpus sintético de cuentos infantiles, el modelo reproducirá los sesgos y simplificaciones de dicho corpus.
- Riesgo de alucinación: alto en dominios fuera de los cuentos infantiles; la model card advierte de posibles afirmaciones ficticias e inconsistencias narrativas.
- Limitaciones de contexto: ventana de solo 512 tokens, insuficiente para conversaciones multi-turno largas o documentos extensos.
- Limitaciones de idioma: entrenado únicamente en inglés; no se garantiza un comportamiento correcto en castellano ni en otros idiomas.
- Restricciones de licencia: la licencia no está disponible, lo que impide confirmar si se permite el uso comercial; se recomienda contactar con el autor antes de cualquier uso en producción.
- Caveat de producción: el modelo no ha superado ninguna validación formal; la model card indica explícitamente que no se ha realizado ningún benchmark de validación.
- Compatibilidad: el checkpoint requiere código personalizado y no funciona con `from_pretrained()` de Transformers, lo que complica su integración en pipelines estándar.
- Calidad de generación: se advierte de posible repetición y errores gramaticales, coherente con un modelo de 51M parámetros y una pérdida de entrenamiento de 1,258.

## Enlaces

- Hugging Face: https://huggingface.co/sevastopaul2041/nanogpt-tinystories-51m
- Repositorio GitHub: https://github.com/sevastopaul2047/nanogpt-jobs
- Logs de entrenamiento: https://github.com/sevastopaul2047/nanogpt-jobs/blob/master/artifacts/training.log
- Metadatos del job: https://github.com/sevastopaul2047/nanogpt-jobs/blob/master/artifacts/job.json
- Job de entrenamiento en Hugging Face: https://huggingface.co/jobs/sevastopaul2041/6b15b17c5f905d9800622ea9
- Implementación original de NanoGPT Jobs: https://github.com/scienceetonnante/nanogpt-jobs
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
