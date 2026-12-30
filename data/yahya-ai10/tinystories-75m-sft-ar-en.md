# yahya-ai10/tinystories-75m-sft-ar-en

## Resumen

`tinystories-75m-sft-ar-en` es un modelo de lenguaje de 75 millones de parametros desarrollado por Yahya Majrashi (usuario `yahya-ai10`), resultado de un ajuste fino supervisado (SFT) sobre su modelo base `tinystories-75m-llama`. El objetivo del proyecto es dotar a un modelo pequeno de un formato de chat conversacional en arabe e ingles, sirviendo como punto de partida para las etapas posteriores de su familia (reward model, RLHF y DPO).

El modelo emplea una arquitectura de tipo Llama con 24 capas, dimension oculta de 512, 8 cabezas de atencion (4 de clave/valor), RoPE, SwiGLU y una ventana de contexto de 512 tokens. Se entrena con el dataset CohereLabs/aya_dataset filtrado (5.817 ejemplos de entrenamiento, 2.481 en arabe y 3.336 en ingles) y utiliza solo los tokens de respuesta en la funcion de perdida.

Es relevante como ejercicio didactico y como ejemplo reproducible de un pipeline completo de ajuste de un modelo de menos de 100M de parametros en hardware de consumo (una Tesla T4 en Google Colab en unos 35 minutos). El propio autor advierte explicitamente que el modelo ha aprendido la forma de una respuesta breve pero no hechos fiables ni arabe fluido, por lo que no debe usarse para preguntas reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder tipo Llama (RoPE, SwiGLU) |
| Parametros totales | 74.999.296 (75M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | No disponible (no se han publicado variantes cuantizadas) |
| Idiomas soportados | Arabe (ar), ingles (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors |

Detalles adicionales de arquitectura: 24 capas, dimension oculta de 512, 8 cabezas de atencion con 4 cabezas de clave/valor (GQA), vocabulario de 8.194 tokens (los 8.192 del modelo base mas los tokens especiales `<|user|>` y `<|assistant|>`). Tamano del repositorio en el Hub: 0,3 GB.

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder de tipo Llama con 24 capas, dimension oculta de 512, 8 cabezas de atencion de las cuales 4 son de clave/valor (GQA), embeddings rotatorios (RoPE), activacion SwiGLU y contexto maximo de 512 tokens. El tokenizador se ajusto sobre ingles (8.192 tokens en el modelo base), por lo que el texto en arabe se fragmenta en muchos subtokens.

El modelo base `tinystories-75m-llama` fue entrenado desde cero por el autor sobre historias infantiles en ingles; segun la model card, solo se completo el 2,6% del presupuesto de tokens planeado. El ajuste fino supervisado se realizo con los subconjuntos en arabe e ingles del dataset CohereLabs/aya_dataset, tras eliminar duplicados y filtrar los ejemplos cuyo chat completo cabe en 512 tokens. El conjunto de entrenamiento tiene 5.817 ejemplos (2.481 en arabe y 3.336 en ingles) y el de validacion 300 (130 arabes y 170 ingleses). Solo los tokens de respuesta contribuyen a la perdida (el 59,5% de todos los tokens); la pregunta esta enmascarada.

La configuracion de entrenamiento fue: ajuste completo de los 75M de pesos, 3 epocas (544 actualizaciones), tamano de lote 32 (16 x 2 con acumulacion de gradientes), tasa de aprendizaje 1e-4 con schedule coseno y 3% de warm-up, optimizador AdamW sin weight decay, gradient clipping de 1,0, semilla 42. El entrenamiento se ejecuto en una Tesla T4 en Google Colab en aproximadamente 35 minutos. No se empleo RLHF ni DPO en esta etapa; esos pasos existen como modelos separados en la familia.

## Capacidades

- Generacion de texto en formato de chat conversacional de turno unico en arabe e ingles, con los tokens especiales `<|user|>` y `<|assistant|>`.
- Respuesta en el idioma de la pregunta: el 100% de las respuestas en validacion usa el idioma de la pregunta.
- Formato de respuesta breve, sin repetir la pregunta (0% de repeticion en la muestra de validacion).
- Capacidad multilingue limitada a arabe e ingles.
- NO dispone de tool calling ni function calling documentado.
- NO dispone de modo de razonamiento explicito ni etiquetas think.
- NO soporta vision, audio ni modalidades adicionales.
- NO dispone de entrenamiento de seguridad ni de alineamiento por RLHF en esta version.
- Generacion conversacional: no esta documentado soporte multi-turno real; el entrenamiento usaba chats de un par pregunta/respuesta.

## Casos de uso

- Educacion y docencia sobre ajuste fino: sirve como ejemplo reproducible de SFT completo sobre un modelo de 75M entrenado en una T4 en 35 minutos, util para cursos y diplomados de ciencia de datos.
- Linea base en investigacion academica: permite comparar el efecto de SFT, reward model, RLHF y DPO en modelos de menos de 100M de parametros, dado que la familia expone cada etapa por separado.
- Prototipado de pipelines de chat: valida el formato de plantilla de chat (`apply_chat_template`) y la tokenizacion con tokens `<|user|>` y `<|assistant|>` en entornos de desarrollo antes de pasar a modelos mayores.
- Experimentos de cuantizacion y despliegue en CPU: al ser 75M de parametros y 0,3 GB en safetensors, permite probar flujos de conversion y despliegue en hardware muy limitado (aunque no se han publicado variantes GGUF).
- Estudio de sesgos y degradacion multilingue: ilustra el impacto de un tokenizador ajustado solo en ingles sobre el rendimiento en arabe, documentado por el propio autor como fragmentacion excesiva.
- Generacion de historias cortas infantiles en ingles (uso original del modelo base) siempre que no se requiera fidelidad factual, dado que el SFT mantiene cierta continuidad con la distribucion de TinyStories.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor reporta metricas internas de validacion:

| Metrica | Antes de SFT | Despues de SFT |
|---|---:|---:|
| Perdida de validacion (tokens de respuesta) | 11,55 | 3,23 |
| Perplejidad de validacion | No disponible | 25,2 |

Sobre 100 prompts de validacion no vistos, con limite de 96 tokens y penalizacion por repeticion de 1,1:

| Comprobacion | Resultado |
|---|---:|
| Respuestas en el idioma de la pregunta | 100% |
| Respuestas que terminan solas | 52% |
| Respuestas que repiten la pregunta | 0% |

Ejemplos de generacion codiciosa reportados por el autor:

| Prompt | Salida |
|---|---|
| What is the capital of Saudi Arabia? | The capital of Sri Lanka is Sri Lanka. |
| Write one sentence about the sea. | The firstest tree is a country in the world. |
| ما هي عاصمة السعودية؟ | العرة الصرابة الصحابة الصحابة ال |

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 300 MB para los pesos (74.999.296 parametros x 4 bytes) mas activaciones y cache KV, en torno a 0,5-1 GB en total a 512 tokens de contexto.
- VRAM estimada en float16/bfloat16: aproximadamente 150 MB de pesos mas cache KV y activaciones, en torno a 0,3-0,5 GB.
- GPU recomendadas: cualquiera con al menos 1-2 GB de VRAM; el autor entreno en una Tesla T4. Una RTX 4090, A100 o H100 estan sobradamente capacitadas.
- Cabe en cualquier GPU de consumo moderna (RTX 2060, RTX 3050, GTX 1660 Ti, etc.) y tambien en CPU por su tamano.
- Opciones de despliegue: compatible con `transformers` (probado con la version 4.46.3) y con text-generation-inference y endpoints compatibles segun las etiquetas del Hub. No se han publicado ficheros GGUF ni plantillas para llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones. Por el tamano cabe esperar latencias muy bajas en GPU y aceptables en CPU, pero no hay datos confirmados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| tinystories-75m-sft-ar-en | 75M | 512 tokens | ar, en | No disponible | Hugging Face (149 descargas) |
| tinystories-75m-llama (base) | 75M | 512 tokens | en | No disponible | Hugging Face |
| tinystories-75m-dpo-ar-en | 75M | 512 tokens | ar, en | No disponible | Hugging Face |
| tinystories-75m-rlhf-ar-en | 75M | 512 tokens | ar, en | No disponible | Hugging Face |

Las alternativas de 75M en la misma tarea son las otras etapas de la propia familia del autor (base, reward, RLHF y DPO). No se han identificado en la informacion proporcionada modelos comparables de terceros con este tamano y entrenamiento especifico en arabe e ingles.

## Limitaciones y advertencias

- El modelo ha aprendido el formato de respuesta pero no hechos fiables; las salidas contienen errores factuales flagrantes, como atribuir a Sri Lanka la capitalidad de Arabia Saudi.
- El texto en arabe es mayoritariamente repetitivo o inventado; el tokenizador ajustado en ingles fragmenta el arabe en muchos subtokens y degrada la calidad.
- Aproximadamente la mitad de las respuestas (48%) no terminan solas y alcanzan el limite de tokens.
- El modelo base solo se entreno con el 2,6% de su presupuesto previsto de tokens y unicamente con historias infantiles en ingles.
- No ha sido evaluado en ningun benchmark factual; no hay garantia de razonamiento, matematicas ni codigo.
- No dispone de entrenamiento de seguridad; no debe exponerse a usuarios finales ni a produccion.
- La licencia no esta declarada en el Hub ni en la model card, lo que impide confirmar permisos de uso comercial.
- Proyecto estudiantil del Diploma de Data Science and AI de Tuwaiq Academy; el propio autor desaconseja usarlo para preguntas reales.
- Contexto maximo de solo 512 tokens, insuficiente para conversaciones multi-turno largas o documentos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yahya-ai10/tinystories-75m-sft-ar-en
- Modelo base: https://huggingface.co/yahya-ai10/tinystories-75m-llama
- Reward model: https://huggingface.co/yahya-ai10/tinystories-75m-reward-ar-en
- RLHF: https://huggingface.co/yahya-ai10/tinystories-75m-rlhf-ar-en
- DPO: https://huggingface.co/yahya-ai10/tinystories-75m-dpo-ar-en
- Dataset: https://huggingface.co/datasets/CohereLabs/aya_dataset
