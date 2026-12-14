# nileagi/nileagi-suk-mt

## Resumen

nileagi-suk-mt es un modelo de traduccion automatica neuronal desarrollado por nileagi, especializado en el par de idiomas suajili (sw) y sukuma (suk), dos lenguas bantues habladas en el este de Africa. El modelo se construye sobre la arquitectura m2m_100 de Meta AI, un transformer encoder-decoder disenado originalmente para traduccion multilingue masiva, y se ha adaptado especificamente para un par de lenguas de bajos recursos. Con 1.372.097.536 parametros, se posiciona como un modelo de tamano medio dentro de la familia m2m_100, probablemente derivado de la variante m2m_100_1.2B.

La relevancia de este modelo radica en su enfoque en lenguas africanas de bajos recursos, un ambito historicamente desatendido por los grandes modelos de traduccion comerciales. El sukuma, hablado por varios millones de personas en Tanzania, cuenta con escasisimos recursos digitales y herramientas de traduccion automatica. Este modelo busca cubrir esa laguna ofreciendo traduccion bidireccional suajili-sukuma, aprovechando el suajili como lengua puente de mayor recursos dentro de la familia bantue.

El modelo se distribuye bajo licencia CC BY-NC-SA 4.0, lo que restringe su uso comercial, y requiere aceptar condiciones de acceso en Hugging Face (modelo gated). Su pipeline es text2text-generation y es compatible con la libreria transformers, lo que facilita su integracion en flujos de trabajo existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | m2m_100 (transformer encoder-decoder) |
| Parametros totales | 1.372.097.536 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | sw (suajili), suk (sukuma) |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura m2m_100, un transformer encoder-decoder con atencion multi-cabeza estandar, disenado originalmente por Meta AI para traduccion multilingue directa entre 100 idiomas sin depender del ingles como pivote. La variante de 1.2B parametros emplea 24 capas de encoder y 24 de decoder, con una dimension de modelo de 1024 y 16 cabezas de atencion, aunque estos detalles concretos no se confirman en la informacion disponible para esta adaptacion especifica.

No se dispone de informacion detallada sobre el proceso de entrenamiento de esta adaptacion concreta: no se especifica el numero de tokens utilizados, la composicion del dataset de suajili-sukuma, ni si se emplearon tecnicas de ajuste fino supervisado, destilacion o RLHF. Dado el caracter de bajos recursos del sukuma, es probable que el entrenamiento haya partido de los pesos preentrenados de m2m_100 y se haya realizado un fine-tuning sobre un corpus paralelo limitado, pero esta informacion no esta confirmada en los metadatos proporcionados.

## Capacidades

- Traduccion bidireccional entre suajili y sukuma (sw a suk y suk a sw).
- Generacion de texto condicionada a tarea (text2text-generation) mediante prefijos de idioma, siguiendo el paradigma de m2m_100.
- Manejo de texto en lenguas bantues con morfologia aglutinante y concordancia de clases nominales.
- Compatibilidad con la libreria transformers y el ecosistema Hugging Face (pipeline de translation).
- Soporte de inferencia por lotes y integracion en endpoints compatibles.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Traduccion de documentacion administrativa y sanitaria: el modelo puede traducir materiales de salud publica y tramites administrativos del suajili al sukuma para comunidades de Tanzania donde el sukuma es la lengua vehicular, aprovechando que el suajili actua como lengua franca de referencia.
- Localizacion de contenido educativo: traduccion de materiales escolares y recursos de aprendizaje en suajili al sukuma, permitiendo que docentes y alumnos accedan a contenidos en su lengua materna sin depender de traducciones manuales costosas.
- Atencion ciudadana en servicios publicos: integracion en sistemas de comunicacion institucional para responder consultas de hablantes de sukuma, traduciendo plantillas y respuestas desde el suajili.
- Preservacion linguistica y documentacion: uso del modelo para generar versiones en sukuma de textos digitalizados, apoyando iniciativas de documentacion y revitalizacion de la lengua.
- Traduccion de noticias y contenido informativo: adaptacion de articulos y boletines redactados en suajili para su difusion en medios locales que publican en sukuma.
- Investigacion en linguistica computacional: el modelo sirve como linea base para estudiar traduccion entre lenguas bantues de bajos recursos, evaluar tecnicas de aumento de datos y comparar con enfoques multilingues mas amplios.
- Subtitulado y transcripcion asistida: traduccion de guiones y transcripciones en suajili a sukuma para produccion de subtitulos en medios audiovisuales locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 5,5 GB solo para pesos, mas memoria para activaciones y cache de atencion; en la practica se recomienda al menos 8-12 GB.
- VRAM estimada en fp16/bf16: aproximadamente 2,7-3 GB para pesos, con overhead adicional; cabe en GPUs consumer de 8 GB o mas.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 1,4-2 GB para pesos.
- GPUs recomendadas: NVIDIA RTX 3090, RTX 4090, A100 o H100 para inferencia de alta concurrencia; GPUs consumer como RTX 3060 (12 GB) o RTX 4070 son suficientes para inferencia individual.
- Cabe en GPU consumer: si, en modelos con 8 GB o mas de VRAM en fp16, y en 4-6 GB con cuantizacion.
- Opciones de despliegue: transformers con pipeline de translation, Text Generation Inference (TGI), vLLM (si soporta la arquitectura m2m_100 en la version utilizada), y exportacion a ONNX. No se confirma soporte de llama.cpp u Ollama por tratarse de un modelo encoder-decoder.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nileagi-suk-mt | 1.372 M | no disponible | sw, suk | CC BY-NC-SA 4.0 | Gated en Hugging Face |
| m2m_100 1.2B (Meta) | 1.200 M aprox. | 1024 tokens aprox. | 100 idiomas | MIT | Abierto en Hugging Face |
| NLLB-200 distilled 1.3B (Meta) | 1.300 M aprox. | 512 tokens aprox. | 200 idiomas | CC BY-NC 4.0 | Abierto en Hugging Face |
| Helsinki-NLP opus-mt-sw-* | variable (aprox. 70-300 M) | 512 tokens aprox. | pares especificos | CC BY 4.0 (variable) | Abierto en Hugging Face |

La comparativa se basa en caracteristicas generales de modelos conocidos de traduccion; no se dispone de resultados de benchmarks comparativos directos para nileagi-suk-mt. El modelo se distingue por su especializacion en el par suajili-sukuma, frente a modelos multilingues mas amplios que pueden tener cobertura limitada o nula del sukuma.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohibido el uso comercial sin autorizacion expresa; cualquier trabajo derivado debe compartirse bajo la misma licencia.
- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos.
- Modelo especializado en un unico par de idiomas; no es adecuado para traduccion general ni para otros pares bantues sin ajuste adicional.
- Riesgo de alucinacion y de traducciones inexactas, especialmente en terminologia tecnica, nombres propios y expresiones idiomaticas del sukuma, dada la escasez de corpus paralelos de calidad.
- Sesgos potenciales derivados de los datos de entrenamiento: posible infrarrepresentacion de variantes dialectales del sukuma y del suajili, y sesgos de genero o culturales presentes en los corpus utilizados.
- Longitud de contexto no documentada; se recomienda fragmentar textos largos en segmentos para evitar degradacion.
- Sin datos publicados de evaluacion (BLEU, chrF, COMET) que permitan estimar la calidad real de la traduccion.
- Escasa traccion en la comunidad (0 descargas, 0 likes en el momento de la consulta), lo que limita la validacion independiente y el soporte.
- No se documentan capacidades de tool calling ni de razonamiento multi-paso; no debe emplearse como modelo de proposito general.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nileagi/nileagi-suk-mt
- Paper de m2m_100 (Meta AI): https://arxiv.org/abs/2010.11125
- Repositorio m2m_100 en Hugging Face: https://huggingface.co/facebook/m2m100_1.2B
- Paper de NLLB-200 (Meta AI): https://arxiv.org/abs/2207.04672
- Documentacion de transformers para m2m_100: https://huggingface.co/docs/transformers/model_doc/m2m_100
