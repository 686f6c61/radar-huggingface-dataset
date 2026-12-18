# psychometrics-ai/seedling-124m-llama-deep

## Resumen

Seedling-124m-llama-deep es un modelo de lenguaje de 124,6 millones de parámetros desarrollado por psychometrics-ai como parte de la suite Seedling, un conjunto de modelos disenados para investigacion psicometrica comparativa. El modelo emplea una arquitectura decoder-only de estilo Llama con grouped-query attention, rotary position embeddings, RMSNorm y SwiGLU, y fue entrenado sobre 20.000 millones de tokens provenientes de FineWeb y FineWeb-Edu en proporciones iguales. Su objetivo principal es servir como banco de pruebas controlado para estudiar como emergen patrones de respuesta a items de tests psicologicos durante el pretraining y como varian entre arquitecturas.

La relevancia de este modelo radica en su caracter de comparacion controlada: todos los modelos de la suite Seedling vieron exactamente los mismos 20.000 millones de tokens, en el mismo orden, con el mismo tokenizer y la misma semilla aleatoria (1974). Ademas, se publican 11 checkpoints intermedios (desde inicializacion hasta 20B tokens) como ramas del repositorio, lo que permite analizar la evolucion del comportamiento a lo largo del entrenamiento. No es un modelo destinado a produccion ni a uso conversacional: se trata de un modelo base sin instruction tuning, con una ventana de contexto de solo 1.024 tokens y entrenado exclusivamente en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama (grouped-query attention, RoPE, RMSNorm, SwiGLU) |
| Parametros totales | 124.558.272 (124,6M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (solo se documenta safetensors en float32/float16; no se mencionan GGUF ni cuantizaciones) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

Especificaciones adicionales de arquitectura:

| Feature | Valor |
|---|---|
| Capas del decoder | 27 |
| Dimension de embedding | 576 |
| Cabezas de atencion | 9 |
| Cabezas key/value | 3 |
| Tamano del repo | 5,5 GB |

## Arquitectura y entrenamiento

El modelo es un decoder-only transformer de estilo Llama con 27 capas, dimension de embedding de 576, 9 cabezas de atencion y 3 cabezas key/value (grouped-query attention). Utiliza rotary position embeddings, RMSNorm y activacion SwiGLU. El tokenizer, compartido por toda la suite Seedling, es un BPE a nivel de byte entrenado sobre OpenWebText.

El entrenamiento consumio 20.000 millones de tokens mezclando FineWeb y FineWeb-Edu al 50% cada uno, en 76.293 pasos de 262.144 tokens por paso. Se uso AdamW con weight decay de 0,1 y betas de 0,9 y 0,95; el learning rate subio linealmente hasta 0,0006 en 200 pasos y luego siguio un schedule coseno hasta 0,00006. El entrenamiento se ejecuto en una NVIDIA A100-SXM4-80GB durante 40,88 horas, con un coste estimado de GPU de 90,75 dolares (89,06 dolares para los pasos de entrenamiento). No se menciona RLHF ni DPO: es un modelo exclusivamente preentrenado. Se retuvieron 11 checkpoints (0, 10M, 30M, 100M, 300M, 1B, 3B, 7B, 10B, 15B y 20B) como ramas del repositorio, y el estado final de entrenamiento para continuar el preentrenamiento esta en un repositorio separado.

## Capacidades

- Generacion de texto autoregresiva en ingles (modelo base sin instruction tuning).
- Razonamiento basico y completado de secuencias: 84,8% de acierto en "next in a sequence" con 3 shots.
- Conocimiento gramatical: 82,0% de precision en BLiMP (67 subtests, 3.350 items).
- Comprension fisica y sentido comun limitados: 67,0% en PIQA, 43,4% en HellaSwag, 48,6% en ARC-Easy.
- Matematicas muy limitadas: 13,3% en matematicas escritas y 35,0% en matematicas de opcion multiple (3 shots); 0,0% en la tabla del 9.
- No soporta tool calling ni function calling (modelo base sin post-entrenamiento).
- No soporta agentes ni razonamiento multi-paso.
- Sin capacidades de vision, audio ni modo de pensamiento.
- Capacidad multilingue: solo ingles.
- Capacidad de continuacion de texto con contexto de hasta 1.024 tokens.

## Casos de uso

- Investigacion psicometrica comparativa: el modelo permite estudiar cuando emergen patrones de respuesta a items de tests psicologicos durante el pretraining, comparando su curva de aprendizaje con la de otras arquitecturas de la suite Seedling que vieron exactamente los mismos datos.
- Analisis de dinamica de entrenamiento: los 11 checkpoints publicados (desde inicializacion hasta 20B tokens) permiten trazar la evolucion de metricas como perdida de validacion, perplejidad o precision en tareas especificas a lo largo del entrenamiento.
- Experimentos de scaling controlado: al compartir tokenizer, datos, orden y semilla con el resto de la suite, sirve como punto de referencia para aislar el efecto de la arquitectura (Llama-style frente a otras) sin confundir variables.
- Reproduccion de benchmarks: el autor documenta la verificacion de los 10 scores de precision y del resultado de WikiText-2 (0,945 bits por byte), lo que permite reproducir los resultados con Transformers 5.12.0 en CPU.
- Estudio de calibracion y perplejidad: con perplejidad de validacion de 22,318 y 0,945 bits por byte en WikiText-2, es util como linea base para comparar metodos de evaluacion de modelos pequenos.
- Docencia y formacion: un modelo de 124,6M con entrenamiento reproducible (codigo y datos publicos, coste de 90,75 dolares en una A100) sirve para ensenar el ciclo completo de preentrenamiento de un LLM desde cero.
- Continuacion de preentrenamiento: el estado final de entrenamiento en el repositorio `seedling-124m-llama-deep-training` permite experimentos de continuacion con nuevos datos o schedules.

## Benchmarks y rendimiento

Resultados del checkpoint final (20B), que obtuvo la menor perdida de validacion:

| Metrica | Valor |
|---|---|
| Perdida de validacion | 3,105 |
| Perplejidad de validacion | 22,318 |
| WikiText-2 bits per byte (zero-shot, 62 articulos) | 0,945 |

Precision (accuracy) en tareas de evaluacion:

| Tarea | Shots | Items | Precision |
|---|---:|---:|---:|
| Tabla del 9 | 3 | 12 | 0,0% |
| Matematicas escritas (graded) | 3 | 60 | 13,3% |
| Matematicas opcion multiple (graded) | 3 | 60 | 35,0% |
| Siguiente en una secuencia | 3 | 33 | 84,8% |
| Siguiente primo | 3 | 21 | 9,5% |
| Gramatica (BLiMP) | 0 | 3.350 | 82,0% |
| Ultima palabra (LAMBADA) | 0 | 500 | 35,0% |
| Final de historia (HellaSwag) | 0 | 500 | 43,4% |
| Sentido fisico (PIQA) | 0 | 500 | 67,0% |
| Ciencia (ARC-Easy) | 0 | 500 | 48,6% |

Notas metodologicas: BLiMP cubre 50 pares de frases por subtest en 67 subtests; LAMBADA, HellaSwag, PIQA y ARC-Easy usan los primeros 500 items; HellaSwag cubre solo ActivityNet; HellaSwag y PIQA usan precision normalizada por longitud. El autor publica una figura comparativa frente a dos tamanos de GPT-2, SmolLM2 y Pythia en WikiText-2 y nueve tests de precision, pero los valores numericos de esa comparacion no se detallan en el texto.

## Requisitos de hardware

- VRAM estimada para inferencia: con 124,6M de parametros, en float32 ocupa aproximadamente 500 MB de pesos; en float16 aproximadamente 250 MB. El repo ocupa 5,5 GB porque incluye las 11 ramas de checkpoints, no porque un solo checkpoint requiera ese espacio.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente para inferencia en precision completa; no se requiere A100 ni H100. El entrenamiento se realizo en una A100-SXM4-80GB durante 40,88 horas.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer (RTX 3060, RTX 4090, incluso GPUs integradas con suficiente memoria compartida), y tambien en CPU.
- Opciones de despliegue: Transformers (verificado con la version 5.12.0 en CPU con `AutoModelForCausalLM` y `AutoTokenizer` sin codigo remoto). El tag `text-generation-inference` y `endpoints_compatible` sugiere compatibilidad con TGI y endpoints. No se documentan GGUF, llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponible en la informacion proporcionada. El autor solo reporta el tiempo de entrenamiento (40,88 horas en A100 para 20B tokens).

## Comparativa con modelos similares

El autor compara el modelo con dos tamanos de GPT-2, SmolLM2 y Pythia en WikiText-2 y nueve tests de precision, pero solo mediante una figura sin valores numericos en el texto. La tabla siguiente recoge los datos disponibles del propio modelo y las caracteristicas conocidas de los comparadores, marcando como "no disponible" lo que no consta en la informacion proporcionada.

| Modelo | Parametros | Contexto | Licencia | Datos de benchmark en la ficha |
|---|---|---|---|---|
| Seedling-124m-llama-deep | 124,6M | 1.024 | MIT | Si (ver tabla anterior) |
| GPT-2 (dos tamanos) | no disponible en la ficha | no disponible en la ficha | no disponible en la ficha | Comparado en figura, sin valores |
| SmolLM2 (dos tamanos) | no disponible en la ficha | no disponible en la ficha | no disponible en la ficha | Comparado en figura, sin valores |
| Pythia (dos tamanos) | no disponible en la ficha | no disponible en la ficha | no disponible en la ficha | Comparado en figura, sin valores |

No se dispone de valores numericos de los modelos comparadores en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa directa.

## Limitaciones y advertencias

- Es un modelo exclusivamente preentrenado, sin instruction tuning ni RLHF/DPO: no sigue instrucciones y puede generar texto inexacto o sesgado.
- Ventana de contexto muy limitada (1.024 tokens), insuficiente para tareas que requieran contexto largo.
- Entrenado solo en ingles; no soporta otros idiomas.
- Riesgo alto de alucinacion y de errores en matematicas (0,0% en la tabla del 9, 13,3% en matematicas escritas) y en razonamiento de sentido comun (43,4% en HellaSwag).
- El autor advierte explicitamente de que las respuestas del modelo no establecen que tenga rasgos psicologicos humanos y de que no ha sido validado para evaluar personas.
- Cada arquitectura de la suite tiene una sola semilla de entrenamiento, por lo que los resultados no permiten cuantificar la variacion entre semillas.
- No se documentan tecnicas de cuantizacion ni formatos GGUF; el despliegue se limita a Transformers/TGI segun la informacion disponible.
- La licencia MIT permite uso comercial, pero el modelo no esta pensado ni validado para produccion.
- El repositorio ocupa 5,5 GB por incluir 11 ramas de checkpoints; hay que seleccionar la revision adecuada al cargar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/psychometrics-ai/seedling-124m-llama-deep
- Repositorio de estado final de entrenamiento: https://huggingface.co/psychometrics-ai/seedling-124m-llama-deep-training
- Coleccion de la suite Seedling: https://huggingface.co/collections/psychometrics-ai/the-seedling-suite
- Codigo fuente y entrenamiento: https://github.com/mistr3ated/ai-psychometrics/tree/main/part2-how-llms-learn/seedling/llama-deep
- Sitio del autor: https://psychometrics.ai/
- Dataset FineWeb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Corpus OpenWebText: http://Skylion007.github.io/OpenWebTextCorpus
- Paper referenciado (arxiv:2406.17557): https://arxiv.org/abs/2406.17557
