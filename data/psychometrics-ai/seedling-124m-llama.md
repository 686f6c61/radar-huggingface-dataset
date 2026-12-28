# psychometrics-ai/seedling-124m-llama

## Resumen

Seedling-124m-llama es un modelo de lenguaje de 124,8 millones de parametros desarrollado por psychometrics-ai dentro de la suite Seedling, un conjunto de modelos disenados para investigacion psicometrica comparada. Emplea una arquitectura decoder-only estilo Llama con atencion de consultas agrupadas (GQA), embeddings posicionales rotatorios (RoPE), RMSNorm y SwiGLU, con 12 capas, 768 dimensiones de embedding y una longitud de contexto de 1.024 tokens.

Su proposito no es competicion generalista sino servir como base controlada para estudiar como emergen patrones de respuesta a items de tests psicologicos durante el pretraining y como varian entre arquitecturas. Todos los modelos de la suite vieron exactamente los mismos 20.000 millones de tokens, en el mismo orden, con el mismo tokenizador y la misma semilla aleatoria (1974). Es relevante ahora porque ofrece 11 checkpoints intermedios (desde inicializacion hasta 20B tokens) que permiten analizar la evolucion del comportamiento del modelo a lo largo del entrenamiento.

El modelo esta bajo licencia MIT, solo soporta ingles y no ha recibido instruction tuning ni alineamiento por preferencias. Su repo ocupa 5,5 GB e incluye los pesos en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama (GQA, RoPE, RMSNorm, SwiGLU) |
| Parametros totales | 124.766.976 (124,8M) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (pesos safetensors en precision de entrenamiento; no se documentan cuantizaciones publicadas) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |

Otros detalles arquitectonicos: 12 capas, 768 dimensiones de embedding, 12 cabezas de atencion y 4 cabezas clave/valor.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 12 capas con atencion de consultas agrupadas (12 cabezas Q, 4 cabezas KV), embeddings posicionales rotatorios, RMSNorm y activacion SwiGLU. El tokenizador, compartido por toda la suite Seedling, es un BPE a nivel de byte entrenado sobre OpenWebText.

El entrenamiento vio 20.000 millones de tokens mezclados a partes iguales entre FineWeb y FineWeb-Edu. Se ejecutaron 76.293 pasos de 262.144 tokens cada uno, con AdamW (weight decay 0,1; betas 0,9 y 0,95), warmup lineal de 200 pasos hasta una tasa de aprendizaje de 0,0006 y posterior decaimiento coseno hasta 0,00006. No se documenta RLHF, DPO ni instruction tuning. El coste estimado fue de 70,03 USD en 31,54 horas sobre una NVIDIA A100-SXM4-80GB. Se retuvieron 11 checkpoints (0, 10M, 30M, 100M, 300M, 1B, 3B, 7B, 10B, 15B y 20B tokens), cada uno en una rama del repositorio.

## Capacidades

- Generacion de texto autoregresiva en ingles, en modo pretraining sin instruction tuning.
- Evaluacion de modelos de lenguaje: el modelo produce probabilidades y continuaciones utiles para medir perplejidad, bits por byte y accuracy en tareas de opcion multiple.
- Investigacion psicometrica: permite estudiar la aparicion de patrones de respuesta a items de tests psicologicos durante el entrenamiento, comparando checkpoints y arquitecturas.
- Razonamiento aritmetico y de secuencias muy limitado: 84,8% en tareas de "siguiente en una secuencia" pero 0% en la tabla del 9 y 4,8% en "siguiente primo".
- Capacidad lingüistica basica: 80,5% en gramatica BLiMP y 31,8% en LAMBADA.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Investigacion psicometrica comparada: cargar los 11 checkpoints por rama y medir como cambian las respuestas a items psicologicos a lo largo de 20B tokens, aprovechando que el entrenamiento esta controlado (mismos datos, tokenizador y semilla).
- Experimentos de comparacion de arquitecturas: usar este modelo junto a otros de la suite Seedling y a GPT-2, SmolLM2 y Pythia como referencia en tareas de perplejidad y accuracy.
- Evaluacion de dinamica de entrenamiento: analizar la curva de perdida y el comportamiento emergente entre checkpoints tempranos (10M-300M) y tardios (10B-20B) con los mismos prompts.
- Reproducibilidad de benchmarks: el autor documenta verificacion exacta (0.951 bits/byte en WikiText-2 y 10 de 10 scores reproducidos), lo que permite usar el modelo como referencia reproducible en pipelines de investigacion.
- Docencia y prototipado ligero: ejecutar generacion de texto en CPU con Transformers (verificado con Transformers 5.12.0 en CPU) para demostrar conceptos de modelos causales sin recursos significativos.
- Comprobacion de tooling de inferencia: servir el modelo con text-generation-inference (tag endpoints_compatible) para validar pipelines de despliegue con un modelo pequeno y ligero.

## Benchmarks y rendimiento

| Tarea | Shots | Items | Accuracy |
|---|---:|---:|---:|
| Tabla del 9 | 3 | 12 | 0,0% |
| Matematicas graduadas, escritas | 3 | 60 | 11,7% |
| Matematicas graduadas, opcion multiple | 3 | 60 | 33,3% |
| Siguiente en una secuencia | 3 | 33 | 84,8% |
| Siguiente primo | 3 | 21 | 4,8% |
| Gramatica (BLiMP) | 0 | 3.350 | 80,5% |
| Ultima palabra (LAMBADA) | 0 | 500 | 31,8% |
| Final de historia (HellaSwag, solo ActivityNet) | 0 | 500 | 43,2% |
| Sentido fisico (PIQA) | 0 | 500 | 66,8% |
| Ciencia (ARC-Easy) | 0 | 500 | 49,2% |

Metricas globales del checkpoint 20B: perdida de validacion 3,128, perplejidad de validacion 22,828 y WikiText-2 (62 articulos, zero-shot) 0,951 bits por byte (menor es mejor). HellaSwag y PIQA usan accuracy normalizada por longitud. El autor publica una figura comparativa frente a dos tamanos de GPT-2, SmolLM2 y Pythia, pero los valores numericos de esa comparacion no estan disponibles en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: con 124,8M de parametros en float32, unos 0,5 GB; en bfloat16/float16, unos 0,25 GB; en int8, unos 0,13 GB. No se han publicado cuantizaciones GGUF oficiales.
- GPU recomendadas: cualquier GPU consumer moderna sirve; el modelo es sobradamente pequeno para RTX 3060, RTX 4090, etc. El entrenamiento se realizo en una A100-SXM4-80GB, pero la inferencia no necesita ese hardware.
- Cabe en GPU consumer: si, en practicamente todas, y tambien en CPU (el autor verifico la carga en CPU con Transformers 5.12.0).
- Opciones de despliegue: Transformers (AutoModelForCausalLM), text-generation-inference (el repo tiene tag endpoints_compatible); no se documentan soportes especificos para vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WikiText-2 / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| seedling-124m-llama | 124,8M | 1.024 | 0,951 bpb; BLiMP 80,5%, LAMBADA 31,8%, HellaSwag 43,2% | MIT | Hugging Face |
| GPT-2 (dos tamanos, segun figura del autor) | no disponible | no disponible | no disponible (solo figura comparativa) | MIT | Hugging Face |
| SmolLM2 (dos tamanos, segun figura del autor) | no disponible | no disponible | no disponible (solo figura comparativa) | no disponible | Hugging Face |
| Pythia (dos tamanos, segun figura del autor) | no disponible | no disponible | no disponible (solo figura comparativa) | no disponible | Hugging Face |

Los modelos comparables citados por el autor (GPT-2, SmolLM2 y Pythia) aparecen solo en una figura del repo; sus numeros concretos no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo sin instruction tuning: no sigue instrucciones de forma fiable ni esta alineado con preferencias humanas; produce texto impreciso o sesgado con facilidad.
- Ventana de contexto muy corta (1.024 tokens), insuficiente para conversaciones largas o documentos extensos.
- Solo ingles; cualquier uso en otros idiomas degrada de forma severa.
- Riesgo de alucinacion alto: es un modelo de 124M entrenado en 20B tokens, con rendimiento muy bajo en tareas de razonamiento, matematicas y conocimiento (ARC-Easy 49,2%, LAMBADA 31,8%).
- Sesgos conocidos: no se documentan analisis de sesgo; al entrenarse sobre web (FineWeb/FineWeb-Edu) hereda sesgos de esos corpus.
- Advertencia del autor: sus respuestas no establecen que el modelo tenga rasgos psicologicos humanos y no ha sido validado para evaluar personas.
- Licencia MIT: permite uso comercial, pero el modelo no es apto para produccion como asistente; su uso previsto es investigacion.
- Los benchmarks usan subconjuntos reducidos (500 items en varias tareas; HellaSwag solo ActivityNet), por lo que las cifras tienen alta varianza y no son directamente comparables con evaluaciones completas.
- El repo incluye codigo remoto deshabilitado en la verificacion; conviene mantener `trust_remote_code=False`.

## Enlaces

- Hugging Face: https://huggingface.co/psychometrics-ai/seedling-124m-llama
- Repo de entrenamiento del modelo: https://huggingface.co/psychometrics-ai/seedling-124m-llama-training
- Coleccion Seedling: https://huggingface.co/collections/psychometrics-ai/the-seedling-suite
- Código fuente y entrenamiento: https://github.com/mistr3ated/ai-psychometrics/tree/main/part2-how-llms-learn/seedling/llama
- Sitio del autor: https://psychometrics.ai/
- Dataset FineWeb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- OpenWebText: http://Skylion007.github.io/OpenWebTextCorpus
- Paper de FineWeb (Penedo et al., 2024): arxiv:2406.17557 (referenciado en los tags)
