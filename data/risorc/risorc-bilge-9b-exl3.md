# risorc/risorc-Bilge-9B-EXL3

## Resumen

risorc-Bilge-9B-EXL3 es una cuantizacion no oficial del modelo base BILGEM-AI/Bilge-9B-base, desarrollado por TÜBİTAK BİLGEM, el centro de investigacion en informatica y matematicas aplicadas del consejo cientifico y tecnologico de Turquia. El autor de la cuantizacion es el usuario risorc, que ha convertido los pesos originales a formato EXL3 (ExLlamaV3) sin realizar ningun tipo de entrenamiento ni ajuste fino adicional. El modelo conserva la arquitectura y los pesos del original, pero reducido a cinco tasas de bits distintas (3.0, 4.0, 5.0, 6.0 y 8.0 bits por peso) para facilitar su despliegue en GPUs con memoria limitada.

Se trata de un modelo de lenguaje de 9.000 millones de parametros, de tipo base, lo que significa que no incluye plantilla de chat ni esta alineado para conversacion: su funcion es continuar texto. Esta especializado en turco e ingles y esta pensado para tareas de generacion de texto, razonamiento y matematicas en esos dos idiomas. Su relevancia actual radica en que ofrece una via practica para ejecutar un modelo turco de tamano medio en hardware de consumo mediante cuantizacion EXL3, manteniendo una calidad cercana a la version BF16 original segun las metricas publicadas por el autor de la cuantizacion.

El repositorio ocupa 33,7 GB en total porque contiene las cinco variantes de cuantizacion en carpetas separadas. Cada variante puede descargarse de forma independiente, y la de 4.0 bpw ocupa 5,57 GB, lo que la hace viable en GPUs consumer de gama alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (decoder-only), segun el modelo base Bilge-9B |
| Parametros totales | 9.000 millones (aproximado, segun denominacion del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 3.0, 4.0, 5.0, 6.0 y 8.0 bits por peso (bpw) |
| Idiomas soportados | Turco (tr), ingles (en) |
| Licencia | bilge-community-1.0 (TÜBİTAK Bilge Community License, Apache-2.0 con terminos adicionales) |
| Formato de pesos | safetensors en formato EXL3 (compatible con ExLlamaV3) |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base BILGEM-AI/Bilge-9B-base, un transformer decoder-only de aproximadamente 9.000 millones de parametros. La model card de esta cuantizacion no detalla la composicion del dataset de entrenamiento original, el numero de tokens utilizados ni si hubo fases de RLHF o DPO; esos datos corresponden al modelo base y no se reproducen en esta ficha. Lo que si se especifica es que esta version es exclusivamente una conversion de formato y cuantizacion: no se ha realizado entrenamiento ni ajuste fino, y los pesos han sido modificados respecto al original (conversion a EXL3 y cuantizacion).

La innovacion tecnica de esta ficha es la propia cuantizacion EXL3, realizada con la herramienta `convert.py` de exllamav3 (commit `896a4f12`). EXL3 es un esquema de cuantizacion orientado a ExLlamaV3 y TabbyAPI que permite reducir el peso del modelo manteniendo la fidelidad numerica. El autor publica una tabla de calidad comparativa entre la version BF16 original y las cinco variantes cuantizadas, medida con un unico harness sobre los conjuntos oficiales turcos de BILGEM-AI (ARC-TR, HellaSwag-TR, PIQA-TR, GSM8K-TR) y perplejidad sobre Wikipedia turca y wikitext-2 en ingles. Cabe senalar que las filas EXL3 se puntuan sobre los primeros 500 items de cada tarea, mientras que la fila BF16 se puntua sobre el conjunto completo, por lo que la comparacion directa entre ambas no es estrictamente equivalente.

## Capacidades

- Generacion de texto en turco e ingles: el modelo es de tipo base y funciona por continuacion de texto, no como asistente conversacional.
- Razonamiento y respuesta a preguntas de opcion multiple en turco (evaluado en ARC-TR, HellaSwag-TR y PIQA-TR).
- Razonamiento matematico basico en turco, evaluado con GSM8K-TR en modo 8-shot.
- Capacidad multilingue limitada a turco e ingles.
- No dispone de plantilla de chat ni de modo de razonamiento explicito con etiquetas think.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- No se documenta capacidad de vision ni de audio.
- Los tokens especiales son `<|im_start|>` como BOS (id 0) y `<|im_end|>` como fin de texto (id 1).

## Casos de uso

- Continuacion de texto en turco para generacion de articulos, resumenes o parrafos descriptivos: al ser un modelo base, se le proporciona un prefijo y el modelo lo continua, lo que encaja en tareas de redaccion asistida donde no se requiere formato conversacional.
- Preguntas de opcion multiple y evaluacion de conocimiento en turco: el modelo obtiene buenos resultados en ARC-TR y PIQA-TR, por lo que puede emplearse como componente de clasificacion o respuesta en pipelines de evaluacion educativa.
- Razonamiento matematico basico en turco: con prompts few-shot de 8 ejemplos, el modelo resuelve problemas de aritmetica de varios pasos (GSM8K-TR), util para generar explicaciones paso a paso en herramientas educativas.
- Clasificacion mediante log-verosimilitud: el mismo protocolo usado en los benchmarks (comparar la verosimilitud de etiquetas candidatas) permite usar el modelo para tareas de eleccion entre opciones sin generar texto libre.
- Despliegue en GPUs consumer con ExLlamaV3 o TabbyAPI: la variante de 4.0 bpw (5,57 GB) permite servir el modelo en una unica GPU de gama alta, lo que facilita prototipos y experimentacion local con un modelo turco de 9B.
- Investigacion sobre cuantizacion: el repositorio incluye datos crudos y scripts de evaluacion, por lo que sirve como referencia para estudiar el impacto de distintas tasas de bits en la calidad de un modelo turco.
- Generacion de texto en ingles como tarea secundaria: aunque el foco es el turco, el modelo mantiene perplejidad competitiva en wikitext-2 (15,88-16,29 segun variante), por lo que puede usarse para continuacion de texto en ingles.

## Benchmarks y rendimiento

Los datos siguientes proceden de la model card del autor de la cuantizacion. Las filas EXL3 se miden sobre los primeros 500 items de cada tarea; la fila BF16 sobre el conjunto completo, por lo que no son directamente comparables entre si.

| Variante | Tamano (GB) | ARC-TR | HellaSwag-TR | PIQA-TR | GSM8K-TR | Media | PPL tr | PPL en |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BF16 (original) | 18,06 | 73,38 | 60,49 | 72,31 | 57,54 | 65,93 | 18,27 | 16,29 |
| EXL3-3.0bpw | 4,58 | 69,60 | 73,60 | 75,80 | 56,60 | 68,90 | 18,14 | 16,21 |
| EXL3-4.0bpw | 5,57 | 71,60 | 75,80 | 76,80 | 57,20 | 70,35 | 17,90 | 16,00 |
| EXL3-5.0bpw | 6,55 | 69,80 | 75,40 | 77,00 | 56,20 | 69,60 | 17,82 | 15,95 |
| EXL3-6.0bpw | 7,53 | 71,40 | 75,60 | 77,00 | 57,60 | 70,40 | 17,82 | 15,89 |
| EXL3-8.0bpw | 9,49 | 72,00 | 75,60 | 77,40 | 58,60 | 70,90 | 17,81 | 15,88 |

El ruido entre ejecuciones del harness es de aproximadamente ±0,3 puntos (BF16 puntuado dos veces: ARC 73,38 / 73,63). Las cifras de la model card original del modelo base (54,35 / 58,40 / 72,91 / 51,48) no son comparables con esta tabla porque los prompts exactos de BILGEM no estan publicados; solo PIQA-TR se reproduce con cercania.

## Requisitos de hardware

- VRAM estimada para inferencia (incluye pesos y overhead de contexto): aproximadamente 5-6 GB para la variante de 3.0 bpw, 6-7 GB para 4.0 bpw, 7-8 GB para 5.0 bpw, 8-9 GB para 6.0 bpw y 10-11 GB para 8.0 bpw, segun el tamano de los ficheros y el overhead habitual de ExLlamaV3.
- GPU recomendadas: RTX 4090 (24 GB) para todas las variantes con contexto amplio; RTX 4080, 4070 Ti o 3090 para las variantes de 3.0 a 6.0 bpw; A100 o H100 para despliegues con alta concurrencia o contextos muy largos.
- Cabe en GPU consumer: si, la variante de 4.0 bpw (5,57 GB) es viable en GPUs de 8 GB o mas; las variantes superiores requieren 12 GB o mas.
- Opciones de despliegue: ExLlamaV3 y TabbyAPI son los soportes nativos del formato EXL3. No es compatible con llama.cpp, Ollama ni vLLM en su formato actual, ya que estos esperan GGUF o safetensors estandar.
- Latencia y throughput: no disponibles en la informacion proporcionada. El rendimiento dependera de la GPU, la tasa de bits y la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| risorc-Bilge-9B-EXL3 (4.0 bpw) | 9B | no disponible | tr, en | bilge-community-1.0 | EXL3, 5,57 GB |
| BILGEM-AI/Bilge-9B-base (BF16) | 9B | no disponible | tr, en | bilge-community-1.0 | safetensors, 18,06 GB |
| Otros modelos turcos de ~9B | no disponible | no disponible | tr, en | no disponible | no disponible |

La comparacion mas directa es con el modelo base original en BF16, del que esta cuantizacion deriva. Frente a el, la variante de 4.0 bpw reduce el peso de 18,06 GB a 5,57 GB (un 69 % menos) manteniendo una media de 70,35 frente a 65,93 en el harness del autor, aunque la diferencia de subconjuntos de evaluacion impide una conclusion definitiva. No se dispone de datos de otros modelos turcos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo base sin plantilla de chat: no responde como asistente y requiere prompts de continuacion o few-shot para tareas de pregunta-respuesta.
- La cuantizacion es no oficial y no esta respaldada, probada ni soportada por TÜBİTAK ni por TÜBİTAK BİLGEM; los pesos han sido modificados respecto al original.
- La licencia bilge-community-1.0 (Apache-2.0 con terminos adicionales) incluye condiciones de uso aceptable que afectan al uso comercial; es necesario revisar LICENSE, NOTICE y TRADEMARK.md antes de desplegar en produccion.
- "Tübitak Bilge" es una marca registrada de TÜBİTAK BİLGEM y solo puede usarse para identificar el origen del modelo.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan evaluaciones de veracidad ni de sesgo.
- Cobertura limitada a turco e ingles; el rendimiento en otros idiomas no esta documentado.
- La longitud de contexto no se especifica en la informacion disponible, lo que impide planificar despliegues con ventanas largas.
- El uso de repetition_penalty 1.1 degrada gravemente el rendimiento en matematicas y codigo (la puntuacion GSM8K-TR cae por debajo de 1), por lo que debe desactivarse en esas tareas.
- El formato EXL3 limita el despliegue a ExLlamaV3 y TabbyAPI; no es compatible con ecosistemas GGUF (llama.cpp, Ollama) ni con vLLM.
- Las metricas EXL3 se calculan sobre subconjuntos de 500 items, por lo que no son directamente comparables con las cifras del modelo base ni con otras tablas de leaderboards.

## Enlaces

- Repositorio Hugging Face de la cuantizacion: https://huggingface.co/risorc/risorc-Bilge-9B-EXL3
- Modelo base original: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Coleccion de todas las cuantizaciones de risorc: https://huggingface.co/risorc
- Dataset de benchmarks y scripts: https://huggingface.co/datasets/risorc/risorc-Bilge-9B-quantization-benchmarks
- Repositorio de ExLlamaV3: https://github.com/turboderp-org/exllamav3
- Licencia Bilge: https://bilge.gov.tr/license
- Dataset ARC-Challenge-TR: https://huggingface.co/datasets/BILGEM-AI/ARC-Challenge-TR
- Dataset Hellaswag-TR: https://huggingface.co/datasets/BILGEM-AI/Hellaswag-TR
- Dataset PIQA-TR: https://huggingface.co/datasets/BILGEM-AI/PIQA-TR
- Dataset GSM8K-TR: https://huggingface.co/datasets/BILGEM-AI/GSM8K-TR
