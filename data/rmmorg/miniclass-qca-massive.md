# rmmorg/MiniClass-QCA-Massive

## Resumen

MiniClass-QCA-Massive es un clasificador de texto para deteccion de intenciones (intent detection) con 60 clases, entrenado sobre el conjunto de datos Amazon Massive (AmazonScience/massive y mteb/massive_intent). Lo desarrolla el usuario rmmorg y su proposito declarado es demostrar el funcionamiento de la arquitectura Linear QCA (Quantum-inspired Classifier Architecture, segun la nomenclatura del autor) en tareas de clasificacion de texto. Se distribuye bajo licencia Apache 2.0 y soporta los idiomas ruso e ingles.

El modelo se publica como una alternativa de tipo mini a los clasificadores transformer convencionales, con un enfoque en eficiencia computacional derivada de su arquitectura lineal. El repositorio tiene un tamano de 0.0 GB en el momento de la consulta, lo que sugiere un modelo de muy pocos parametros y pesos ligeros. No se especifican en la model card el numero de parametros, la longitud de contexto ni los resultados de evaluacion.

La relevancia de esta ficha es acotada: se trata de un modelo experimental con cero descargas y cero likes en el momento de la consulta, orientado a la validacion de una arquitectura mas que a su uso en produccion. Aun asi, resulta de interes para investigadores que quieran evaluar alternativas lineales a los transformers en tareas de clasificacion multilingue de intenciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Linear QCA (clasificador lineal inspirado en QCA) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ruso (ru), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (el repositorio figura con 0.0 GB) |
| Tarea | Token classification / text classification (intent detection) |
| Numero de clases | 60 |
| Datasets de entrenamiento | AmazonScience/massive, mteb/massive_intent |

## Arquitectura y entrenamiento

La arquitectura declarada es Linear QCA, descrita por el autor como una arquitectura lineal orientada a clasificacion de texto. La model card no detalla la composicion interna de capas, el mecanismo de atencion (si lo hubiera) ni la formulacion matematica del bloque QCA. Tampoco se especifica si se trata de un modelo puramente lineal, de un hibrido con componentes no lineales o de una variante de clasificador con transformaciones inspiradas en computacion cuantica. Toda esta informacion debe considerarse no disponible.

En cuanto al entrenamiento, la unica informacion proporcionada es el uso del dataset Amazon Massive, que contiene anotaciones de intenciones en multiples idiomas, y de la variante mteb/massive_intent. No se indican el numero de tokens de entrenamiento, la composicion exacta del dataset, la presencia de RLHF, DPO u otras tecnicas de alineacion, ni hiperparametros de entrenamiento. La model card tampoco documenta innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal explicita.

## Capacidades

- Clasificacion de texto en 60 clases de intencion, orientada a asistentes conversacionales y sistemas de dialogo.
- Deteccion de intenciones en ruso e ingles, segun los idiomas declarados en la model card.
- Tarea de token classification segun la etiqueta de pipeline de Hugging Face, aunque la descripcion funcional corresponde a clasificacion de secuencia (intent detection).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision ni audio.
- No se documenta modo de razonamiento (thinking mode) ni etiquetas think.

## Casos de uso

- Enrutamiento de intenciones en asistentes virtuales: el modelo clasifica una consulta de usuario en una de 60 categorias, lo que permite derivar la peticion al flujo de dialogo o al servicio backend adecuado. Su naturaleza ligera lo hace adecuado para preclasificacion de bajo coste antes de invocar un modelo generativo mayor.
- Moderacion y triaje de tickets de soporte: en un sistema de helpdesk en ruso o ingles, el clasificador asigna cada ticket entrante a una de las 60 intenciones predefinidas, facilitando el enrutamiento automatico al equipo correspondiente.
- Clasificacion de comandos de voz transcritos: integrado en pipelines de ASR, el modelo etiqueta la transcripcion con la intencion del usuario para activar acciones concretas en asistentes de voz domesticos o automocion.
- Filtrado previo en sistemas RAG: antes de recuperar documentos, el clasificador determina la intencion de la consulta y restringe la busqueda a un subconjunto de indices, reduciendo latencia y ruido en la recuperacion.
- Analitica de conversaciones: procesamiento por lotes de historiales de chat para etiquetar intenciones y construir dashboards de demanda de soporte, con coste computacional bajo gracias a la arquitectura lineal.
- Experimentacion academica: servir como linea base ligera frente a clasificadores transformer en estudios sobre eficiencia en deteccion de intenciones multilingue, especialmente para comparar arquitecturas lineales con modelos tipo BERT.
- Despliegue en dispositivos con recursos limitados: por su tamano reducido y arquitectura lineal, es candidato para inferencia en CPU o en entornos edge donde no cabe un transformer completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio figura con 0.0 GB, lo que sugiere un modelo muy pequeno que probablemente quepa en CPU y en cualquier GPU consumer.
- GPU recomendadas: no disponible. Por el tamano declarado, no se requiere GPU dedicada; una GPU integrada o CPU moderna deberia ser suficiente.
- Cabe en GPU consumer: previsiblemente si, dado el tamano del repositorio, aunque no se confirma en la model card.
- Opciones de despliegue: no documentadas. Al ser un modelo de Hugging Face con pipeline token-classification, es compatible con transformers y potencialmente con ONNX Runtime, pero no se confirma soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Tarea |
|---|---|---|---|---|---|
| MiniClass-QCA-Massive | no disponible | no disponible | ru, en | Apache 2.0 | Clasificacion de intenciones (60 clases) |
| mBERT (bert-base-multilingual-cased) | 178 M | 512 tokens | 104 idiomas | Apache 2.0 | Clasificacion y token classification |
| DistilBERT multilingue | 135 M | 512 tokens | 104 idiomas | Apache 2.0 | Clasificacion y token classification |
| XLM-RoBERTa base | 278 M | 512 tokens | 100 idiomas | MIT | Clasificacion y token classification |

La comparativa se limita a caracteristicas estructurales, ya que no se han publicado metricas de rendimiento para MiniClass-QCA-Massive. Los modelos transformer multilingues citados son las alternativas habituales para deteccion de intenciones con el dataset Massive, pero no se dispone de datos que permitan comparar precision, latencia o eficiencia.

## Limitaciones y advertencias

- No se han publicado resultados de evaluacion, por lo que se desconoce su precision real en las 60 clases y en cada idioma.
- El modelo solo declara soporte de ruso e ingles; no cubre el resto de idiomas del dataset Massive original (que incluye mas de 50).
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso en produccion ni validacion por parte de la comunidad.
- La model card esta redactada en ruso y no documenta sesgos conocidos, riesgos de alucinacion (aunque al ser un clasificador el riesgo se traduce en etiquetas incorrectas) ni limitaciones de contexto.
- No se especifica el formato de pesos ni el tamano real del modelo, lo que dificulta planificar el despliegue.
- La licencia Apache 2.0 permite uso comercial, pero al no haber evaluacion publicada se recomienda validar el modelo en el dominio objetivo antes de integrarlo.
- La etiqueta de pipeline (token-classification) no coincide exactamente con la tarea descrita (intent detection, clasificacion de secuencia), lo que puede generar confusion en la integracion con transformers.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rmmorg/MiniClass-QCA-Massive
- Dataset AmazonScience/massive: https://huggingface.co/datasets/AmazonScience/massive
- Dataset mteb/massive_intent: https://huggingface.co/datasets/mteb/massive_intent
