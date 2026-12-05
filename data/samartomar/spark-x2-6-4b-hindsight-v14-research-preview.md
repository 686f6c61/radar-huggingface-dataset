# samartomar/spark-x2.6-4b-hindsight-v14-research-preview

## Resumen

spark-x2.6-4b-hindsight-v14-research-preview es un adaptador LoRA de tipo PEFT desarrollado por el usuario samartomar sobre el modelo base XHToken/Spark-X2.6-4B. No es un modelo completo, sino un ajuste fino especializado en tareas de memoria estructurada para el sistema Hindsight (hindsight.vectorize.io): extraccion de hechos, consolidacion de observaciones, actualizacion de paginas de memoria y redaccion de respuestas estructuradas en local. El adaptador anade 65 millones de parametros (260 MB) al modelo base de 4B y se entreno con 2.857 ejemplos repartidos en 11 roles de tarea.

El proyecto es una research preview (estado a 16 de noviembre de 2026) y el propio autor recomienda la version V14 frente a la posterior 1.1, que rindio peor en flujos multi-paso. La relevancia actual reside en su enfoque: un modelo pequeno (4B) especializado mediante LoRA que, segun las mediciones del autor, comete menos errores criticos que modelos hosted como Claude Haiku 5.5 o Claude Sonnet 5.5 en 30 flujos encadenados de Hindsight, con 5 errores criticos frente a 23 y 26 respectivamente.

La ficha se basa exclusivamente en la informacion publicada en la model card y en los metadatos de Hugging Face; los datos de benchmarks son los reportados por el autor y no han sido verificados de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer base XHToken/Spark-X2.6-4B |
| Parametros totales | 4B en el modelo base; adaptador LoRA de 65M parametros (260 MB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA, libreria peft) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado sobre el checkpoint de instrucciones XHToken/Spark-X2.6-4B. El proyecto anade 65 millones de parametros (260 MB) al modelo base mediante 2.857 ejemplos de entrenamiento distribuidos en 11 roles de tarea de Hindsight: extraccion de hechos (retain), consolidacion, creacion inicial de pagina, actualizacion de pagina, extraccion final estructurada, reescritura de consultas, argumentos de herramientas de seguimiento, acortamiento de respuestas, deduplicacion, retraccion de afirmaciones y respuesta de cierre.

No se detalla en la informacion disponible la composicion del dataset de entrenamiento, el numero de tokens vistos ni si se aplicaron tecnicas de RLHF o DPO. El autor indica que una etapa adicional de entrenamiento sobre V14 no mejoro los resultados (462 de 495 casos de desarrollo frente a 463 de V14, por debajo del umbral de 471 fijado de antemano), por lo que el entrenamiento se detuvo. El objetivo del ajuste es la adherencia estricta a instrucciones en tareas de memoria estructurada, con salidas en formato JSON y actualizaciones de paginas de memoria.

## Capacidades

- Extraccion de hechos (fact extraction / retain) a partir de documentos fuente.
- Consolidacion de observaciones y deduplicacion de registros.
- Creacion inicial de paginas de memoria y actualizacion de paginas existentes.
- Retraccion de afirmaciones (claim retraction) y sustitucion de valores.
- Reescritura de consultas (query rewriting) para recuperacion.
- Generacion de argumentos de herramientas de seguimiento (follow-up tool arguments).
- Extraccion final estructurada en formato JSON.
- Acortamiento de respuestas y redaccion de respuestas de cierre multi-parte.
- Salida estructurada (structured-output) como capacidad central del adaptador.
- Soporte de tool calling en el contexto del pipeline Hindsight.
- Capacidad multilingue limitada al ingles segun la model card.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito (thinking mode).

## Casos de uso

- Memoria persistente para agentes conversacionales: el adaptador extrae y consolida hechos de las conversaciones para mantener paginas de memoria actualizadas, aprovechando su entrenamiento especifico en las 11 tareas de Hindsight.
- Sistemas RAG con memoria evolutiva: se usa para reescribir consultas, deduplicar registros y actualizar paginas de memoria cuando llega informacion nueva, reduciendo la necesidad de un modelo hosted.
- Procesamiento local de datos sensibles: al ejecutarse sobre un modelo base de 4B en una RTX 3090 (probado por el autor), permite gestionar memoria de documentos sin enviar datos a la nube.
- Extraccion estructurada de documentos: la tarea de extraccion final estructurada alcanza el 100% de adherencia en los 495 casos de desarrollo reportados, adecuada para pipelines que necesitan JSON validado.
- Gestion de registros con valores reemplazados: la retraccion de afirmaciones (100% en desarrollo) y la actualizacion de paginas (95%) lo hacen util para bases de conocimiento donde los datos cambian con el tiempo.
- Preprocesamiento de memoria en pipelines de agentes multi-paso: puede encadenarse en flujos de ocho etapas (retain, consolidate, create page, update, delete, refresh, respuesta final) como demuestra la evaluacion del autor con 30 flujos encadenados.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre 495 casos de desarrollo (adherencia estricta a instrucciones, mismos prompts y decodificacion):

| Tarea | Base Spark-X2.6-4B | V14 |
|---|---:|---:|
| Extraccion de hechos (retain) | 20,6% | 85,3% |
| Consolidacion | 22,3% | 91,3% |
| Respuesta de cierre | 42,6% | 96,3% |
| Creacion inicial de pagina | 35,2% | 98,1% |
| Extraccion final estructurada | 75,0% | 100,0% |
| Reescritura de consultas | 100,0% | 91,7% |
| Argumentos de herramientas de seguimiento | 83,3% | 66,7% |
| Acortamiento de respuestas | 91,7% | 100,0% |
| Deduplicacion | 87,5% | 100,0% |
| Actualizacion de paginas | 65,0% | 95,0% |
| Retraccion de afirmaciones | 31,2% | 100,0% |

Adherencia global a instrucciones: 46,3% a 93,1%. Correccion en tareas fuente: 72,9% a 98,2%.

Comparativa en 30 flujos encadenados de Hindsight (240 salidas de etapa juzgadas a ciegas):

| Escritor | Salidas correctas / incompletas / erroneas (de 240) | Flujos con error critico (de 30) | Flujos correctos en las 8 etapas |
|---|---:|---:|---:|
| V14 | 219 / 6 / 15 | 5 (rango 4-5) | 18 |
| Claude Haiku 5.5 | 120 / 17 / 103 | 23 (rango 18-23) | 3 |
| Claude Sonnet 5.5 | 69 / 2 / 169 | 26 (rango 7-26) | 0 |
| 1.1 con thinking | 109 / 52 / 79 | 27 | 0 |
| 1.1 sin thinking | 122 / 37 / 81 | 26 | 0 |

Por tipo de tarea (salidas correctas, lectura estricta a mas laxa): V14 obtiene 113-118 de 120 en hechos y consolidacion, 83 de 90 en paginas y 23 de 30 en respuestas finales. El autor senala que la respuesta final es la etapa mas debil y que un modelo hosted escribiendo solo las respuestas finales corrigio esa carencia en dos pruebas pequenas. Limitaciones declaradas: un unico conjunto de 30 flujos construidos en torno a nombres similares y valores reemplazados, y V14 fue entrenado en esas operaciones mientras los modelos hosted no recibieron prompts especificos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. El modelo base es de 4B; en FP16 requiere aproximadamente 8 GB solo para pesos, y en cuantizacion de 4 bits alrededor de 2,5-3 GB, mas el adaptador LoRA de 260 MB y el overhead de contexto.
- GPU probada por el autor: RTX 3090 (24 GB).
- GPU recomendadas: RTX 3090, RTX 4090, A100 o H100 para mayor throughput; el modelo base de 4B cabe en GPUs de consumo con cuantizacion.
- Despliegue: al ser un adaptador PEFT, requiere cargar el modelo base XHToken/Spark-X2.6-4B y aplicar el adaptador con la libreria peft (transformers). No se documentan integraciones especificas con vLLM, llama.cpp, Ollama o TGI; para vLLM seria necesario fusionar el adaptador en el modelo base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en flujos Hindsight (errores criticos de 30) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| spark-x2.6-4b-hindsight-v14 | 4B + LoRA 65M | no disponible | 5 | apache-2.0 | Hugging Face |
| spark-x2.6-4b-hindsight-1.1 | 4B + LoRA | no disponible | 26-27 | apache-2.0 | Hugging Face |
| Claude Haiku 5.5 | no disponible | no disponible | 23 | propietaria | API hosted |
| Claude Sonnet 5.5 | no disponible | no disponible | 26 | propietaria | API hosted |

La comparativa se limita a los datos publicados por el autor; no se dispone de informacion sobre parametros ni contexto de los modelos Claude en la informacion proporcionada. No se han identificado otros adaptadores LoRA publicos especializados en memoria Hindsight para comparar.

## Limitaciones y advertencias

- Research preview: el autor advierte explicitamente que es una version de investigacion y que la version 1.1 posterior rindio peor; no debe tratarse como un modelo estable de produccion.
- Resultados no verificados de forma independiente: las cifras de benchmarks proceden del autor y de un juez automatico con lecturas alternativas (rangos en los datos).
- Evaluacion limitada: un unico conjunto de 30 flujos construidos en torno a nombres similares y valores reemplazados, con posible sesgo por el entrenamiento del modelo en esas operaciones.
- Etapa mas debil: la respuesta final; V14 dejo 5 respuestas incompletas y 2 erroneas de 30 en la evaluacion. El autor sugiere combinar con un modelo hosted para esa etapa.
- Regresiones frente al modelo base: reescritura de consultas (91,7% frente a 100%) y argumentos de herramientas de seguimiento (66,7% frente a 83,3%).
- Errores de retirada de memoria en flujos end-to-end no resueltos, segun el autor.
- Idioma: solo ingles; no se documenta soporte multilingue.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; el modelo esta disenado para extraer hechos de documentos fuente, pero no se detallan tasas de alucinacion.
- Sesgos: no documentados en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero al derivar del modelo base XHToken/Spark-X2.6-4B conviene verificar la licencia y condiciones de dicho modelo base.
- Dependencia del pipeline Hindsight: el adaptador esta especializado en sus 11 tareas y su rendimiento fuera de ese contexto no esta evaluado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/samartomar/spark-x2.6-4b-hindsight-v14-research-preview
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B
- Release 1.1 (peor rendimiento segun el autor): https://huggingface.co/samartomar/spark-x2.6-4b-hindsight-1.1-research-preview
- Hindsight memory: https://hindsight.vectorize.io/
- Metodologia y resultados completos: EVALUATION_HISTORY.md (referenciado en el repositorio del modelo)
- Datos de comparacion: BASE_COMPARISON.json (referenciado en el repositorio del modelo)
