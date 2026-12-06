# scottlowry/Ornith-1.5-9B-oQ8e-fp16-mtp

## Resumen

Ornith-1.5-9B-oQ8e-fp16-mtp es una cuantizacion mixta del modelo base Ornith-1.5-9B (desarrollado por ornith-ai), publicada por el usuario scottlowry. No se trata de un modelo entrenado desde cero, sino de un checkpoint cuantizado con la herramienta oQ de oMLX (v0.7.4.dev1), que aplica precision mixta para reducir el peso del modelo manteniendo la mayor parte de los pesos en 8 bits afines con grupo de 64. El resultado ocupa 11,6 GB en disco (10,83 GiB reales) frente a los aproximadamente 19 GB que ocuparia el modelo en FP16.

El checkpoint incluye tres componentes diferenciados: el modelo de lenguaje (8,954 mil millones de parametros), un modulo de vision (0,456 mil millones) y una cabeza MTP (multi-token prediction, 0,243 mil millones). La arquitectura declarada es qwen3_5, lo que sugiere una familia derivada de Qwen 3.5, aunque la model card no aporta detalles sobre el entrenamiento original. El formato es MLX (safetensors), pensado para ejecucion en Apple Silicon.

Su relevancia practica radica en que permite ejecutar un modelo multimodal de casi 10.000 millones de parametros en equipos con memoria unificada de 16-24 GB, algo inviable con el checkpoint original en FP16. La media efectiva de 9,637 bits por peso es un compromiso razonable entre calidad y tamano, aunque la licencia no esta declarada en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (transformer, segun tag del repo) |
| Parametros totales | 9.653.104.368 (9,653B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: 8-bit afín grupo 64 (94,917% de pesos), FP16 (0,359%), FP32 (4,724%) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX), 11,6 GB en repo |

Desglose de almacenamiento:

| Componente | Pesos logicos | Almacenamiento |
|---|---|---|
| Modelo de lenguaje | 8,954B | 9,514 GB / 8,861 GiB |
| Vision | 0,456B | 1,824 GB / 1,699 GiB |
| Cabeza MTP | 0,243B | 0,290 GB / 0,270 GiB |
| Total | 9,653B | 11,628 GB / 10,830 GiB |

## Arquitectura y entrenamiento

La informacion disponible solo permite afirmar que el modelo base pertenece a la familia qwen3_5 y que incorpora tres submodulos: un tronco de lenguaje de 8,954B, un encoder de vision de 0,456B y una cabeza de prediccion multi-token (MTP) de 0,243B. La presencia de MTP es relevante porque habilita decodificacion especulativa nativa: la cabeza predice varios tokens por paso, lo que puede aumentar el throughput en inferencia autoregresiva sin necesidad de un modelo borrador externo.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO. Tampoco se detalla si el modulo de vision es un encoder tipo ViT o un adaptador ligero. La cuantizacion oQ de oMLX aplica 8 bits afines con grupo de 64 a la practica totalidad de los pesos (94,917%), mantiene en FP16 un 0,359% (probablemente capas normalizacion o embeddings sensibles) y deja en FP32 un 4,724% (0,456B, coincidente en tamano con el modulo de vision), lo que sugiere que la herramienta preserva el encoder visual en mayor precision.

## Capacidades

- Generacion de texto y razonamiento general, heredadas del modelo base Ornith-1.5-9B.
- Procesamiento de imagenes: el checkpoint incluye un modulo de vision de 0,456B, por lo que se espera soporte multimodal imagen-texto (no confirmado en la model card).
- Prediccion multi-token (MTP): la cabeza dedicada permite decodificacion especulativa para acelerar la generacion.
- Ejecucion en Apple Silicon mediante MLX, con integracion en el ecosistema oMLX.
- Soporte de tool calling, agentes y modo thinking: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Inferencia local en Mac con memoria unificada: el checkpoint de 11,6 GB cabe en equipos de 16 GB o mas, permitiendo ejecutar un modelo de 9,6B con vision en un portatil Apple Silicon sin GPU dedicada.
- Prototipado de asistentes multimodales: gracias al modulo de vision, se puede construir un pipeline que reciba imagenes y texto y genere descripciones o respuestas, usando MLX como runtime.
- Aceleracion de generacion con MTP: en aplicaciones de chat o generacion larga, la cabeza MTP permite decodificacion especulativa que reduce la latencia por token en comparacion con decodificacion estandar.
- Evaluacion comparativa de cuantizaciones: util para investigadores que quieran medir la perdida de calidad de una cuantizacion mixta de 9,637 bits frente al modelo base en FP16.
- Despliegue en entornos con restricciones de memoria: el ahorro de aproximadamente 7 GB respecto a FP16 facilita servir el modelo en dispositivos con RAM limitada.
- Base para fine-tuning ligero o adaptadores: al ser un checkpoint MLX en safetensors, puede servir como punto de partida para LoRA sobre Apple Silicon, aunque la cuantizacion complica el entrenamiento directo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 11,6 GB de pesos mas overhead de activaciones y cache KV; en la practica se recomienda un minimo de 16 GB de memoria unificada.
- GPU recomendadas: Apple Silicon (series M1 Pro/Max, M2 Pro/Max/Ultra, M3 Pro/Max/Ultra, M4 Pro/Max) por el formato MLX. No es compatible de forma nativa con CUDA sin conversion previa.
- Cabe en GPU de consumo: si, en Mac con 16 GB o mas de memoria unificada. En GPUs NVIDIA consumer (RTX 4090 de 24 GB) requeriria conversion del checkpoint MLX a otro formato.
- Opciones de despliegue: MLX y oMLX (runtime nativo del checkpoint). Para llama.cpp, Ollama o vLLM seria necesaria una conversion a GGUF u otro formato, no incluida en este repo.
- Latencia y throughput: no disponibles. La cabeza MTP deberia mejorar el throughput respecto a decodificacion estandar, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato |
|---|---|---|---|---|---|
| Ornith-1.5-9B-oQ8e-fp16-mtp | 9,653B | no disponible | Si (0,456B) | no disponible | MLX safetensors |
| Ornith-1.5-9B (base) | ~9,653B | no disponible | Si | no disponible | safetensors |
| Qwen2.5-VL-7B | ~8,3B | 128K (segun model card publica) | Si | Apache 2.0 (segun publicacion) | safetensors, GGUF |

No se dispone de datos de rendimiento del modelo base ni de comparativas publicadas, por lo que la comparacion se limita a parametros, formato y licencia. La ventaja diferencial de este checkpoint es su formato MLX optimizado para Apple Silicon con MTP, algo que las alternativas no ofrecen de serie.

## Limitaciones y advertencias

- Licencia no declarada: no se puede confirmar si el uso comercial esta permitido. Es imprescindible consultar la licencia del modelo base ornith-ai/Ornith-1.5-9B antes de cualquier despliegue en produccion.
- Es una cuantizacion, no el modelo original: la precision mixta de 9,637 bits puede introducir degradacion en tareas sensibles, especialmente en razonamiento matematico o codigo.
- Formato exclusivo MLX: no es directamente usable en vLLM, TGI, llama.cpp u Ollama sin conversion.
- Sin datos de benchmarks ni de evaluacion de calidad tras la cuantizacion.
- Riesgo de alucinacion: inherente a los modelos generativos; no hay evaluacion publicada que lo cuantifique para este checkpoint.
- Idiomas y sesgos: no disponibles en la informacion proporcionada.
- El checkpoint fue re-cuantizado el 2026-11-11; copias anteriores pueden diferir en pesos, por lo que conviene verificar la fecha de descarga.
- Contexto maximo desconocido: limita la planificacion de aplicaciones con documentos largos.

## Enlaces

- Hugging Face: https://huggingface.co/scottlowry/Ornith-1.5-9B-oQ8e-fp16-mtp
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Herramienta de cuantizacion oQ (oMLX): https://github.com/jundot/omlx
