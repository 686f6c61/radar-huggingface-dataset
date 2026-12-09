# palli23/wav2vec2-base-samromur2105-50h

## Resumen

wav2vec2-base-samromur2105-50h es un modelo de reconocimiento automatico del habla (ASR) en islandes, desarrollado por Páll Rúnarsson en el HUMI Laboratory (Language and Voice Laboratory) de la Universidad de Reikiavik. Se trata de un ajuste fino de la arquitectura wav2vec2-base sobre el corpus Samrómur, concretamente sobre un subconjunto de 50 horas de audio, y forma parte del conjunto de checkpoints de escalado "samromur-21.05" empleado en el articulo "Scaling Smaller ASR Models Against Multilingual ASR Giants", en revision para ICASSP 2027.

El modelo aborda el problema clasico de las lenguas de bajos recursos: los sistemas ASR multilingues de gran escala suelen rendir por debajo de lo deseable en idiomas con pocos datos, mientras que un modelo pequeno especializado y entrenado con datos nativos puede resultar competitivo con un coste computacional mucho menor. Con 94,4 millones de parametros y un repositorio de 0,4 GB, es un modelo ligero pensado para inferencia economica en islandes.

Su relevancia actual reside en que sirve como punto de referencia empirico sobre cuanto rendimiento ASR se puede obtener con un presupuesto de datos reducido (50 horas) frente a alternativas multilingues masivas, y en que su licencia CC BY-SA 4.0 permite reutilizacion y adaptacion con atribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2-base (transformer encoder sobre representaciones convolucionales de audio) |
| Parametros totales | 94.403.241 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; ventana de entrada determinada por la configuracion de wav2vec2) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | islandes (is) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura wav2vec2-base: una pila de capas convolucionales que transforma la forma de onda de audio en representaciones latentes, seguida de un encoder transformer de 12 capas y dimension oculta 768 (configuracion estandar de la variante base). El ajuste fino se realiza sobre el corpus Samrómur, un conjunto de habla islandesa crowdsourced, en este caso limitado a 50 horas de audio, lo que lo convierte en el punto de menor volumen de datos del conjunto de checkpoints de escalado samromur-21.05.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de audio, la composicion exacta del dataset, el esquema de aumentacion de datos ni si se aplicaron tecnicas de post-procesado como decodificacion con modelo de lenguaje. Tampoco se documentan innovaciones tecnicas adicionales mas alla del propio ajuste fino supervisado de la arquitectura preentrenada. El articulo asociado (en revision) es la referencia para la metodologia completa y los resultados comparativos.

## Capacidades

- Reconocimiento automatico del habla (ASR) en islandes: transcripcion de audio a texto.
- Modelo especializado en un unico idioma, entrenado con habla nativa islandesa.
- Inferencia ligera: 94,4 millones de parametros permiten ejecucion en CPU y GPU de gama baja.
- Formato safetensors, compatible con las librerias habituales de transformers y pipelines de ASR.
- No soporta tool calling ni function calling.
- No dispone de modo de razonamiento multi-paso ni capacidades de agente.
- No soporta vision, audio generativo ni otras modalidades mas alla de la transcripcion.
- Capacidad multilingue: no disponible; el modelo esta restringido al islandes.

## Casos de uso

- Transcripcion de reuniones y actas en islandes: el modelo convierte grabaciones de audio en texto para su posterior indexacion o resumen, con un coste de inferencia bajo gracias a su tamano reducido.
- Subtitulado automatico de contenido audiovisual islandes: adecuado para generar subtitulos preliminares que despues se revisan manualmente, dado que el modelo esta entrenado sobre habla nativa del corpus Samrómur.
- Investigacion en ASR de bajos recursos: sirve como checkpoint de referencia para estudiar el efecto del volumen de datos (50 horas) en el rendimiento de modelos wav2vec2 pequenos frente a sistemas multilingues grandes.
- Procesamiento por lotes de archivos de audio en servidores sin GPU: al tener solo 94 millones de parametros, puede ejecutarse en CPU con throughput aceptable para tareas no interactivas.
- Creacion de corpus y anotacion asistida: transcripcion inicial de nuevos audios islandeses para acelerar la anotacion humana en proyectos de recogida de datos.
- Despliegue en dispositivos con recursos limitados: prototipos de asistentes de voz o dictado en islandes donde no es viable alojar un modelo ASR de miles de millones de parametros.
- Evaluacion comparativa de licencias abiertas: su licencia CC BY-SA 4.0 permite integrarlo en proyectos academicos y derivados con atribucion y compartir igual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision FP32 (94,4 millones de parametros, aproximadamente 0,38 GB de pesos), con margen adicional para activaciones y buffers de audio.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria; una RTX 3060, RTX 4090, A100 o H100 son sobredimensionadas para este modelo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna e incluso en GPUs integradas.
- Ejecucion en CPU: viable, al ser un modelo de menos de 100 millones de parametros.
- Opciones de despliegue: pipeline de ASR de Hugging Face Transformers, ONNX Runtime, o exportacion a otros runtimes ligeros. No se documenta soporte especifico para vLLM o TGI, orientados a modelos generativos.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wav2vec2-base-samromur2105-50h | 94,4 M | no disponible | islandes | CC BY-SA 4.0 | Hugging Face |
| wav2vec2-base (original, Meta) | ~95 M | no disponible | multilingue (preentrenado) | MIT | Hugging Face |
| Whisper small | ~244 M | 30 s de audio | multilingue | MIT | Hugging Face / OpenAI |
| Whisper large-v3 | ~1.550 M | 30 s de audio | multilingue | MIT | Hugging Face / OpenAI |

La comparacion con Whisper small y large-v3 es relevante porque el articulo asociado evalua precisamente modelos pequenos especializados frente a sistemas multilingues grandes. Este checkpoint tiene menos de la mitad de parametros que Whisper small y un orden de magnitud menos que large-v3, a cambio de estar especializado exclusivamente en islandes. No se dispone de cifras de WER comparativas en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado unicamente con 50 horas de audio islandes; el rendimiento fuera de ese dominio (acentos, ruido, otros registros) puede degradarse notablemente.
- No soporta otros idiomas; su uso con audio en castellano u otras lenguas producira transcripciones sin sentido.
- Riesgo de alucinacion y errores de transcripcion inherente a los modelos ASR, especialmente en audio con ruido o habla solapada.
- Sesgos potenciales derivados del corpus Samrómur: posible sobrerrepresentacion de determinados perfiles de hablantes y condiciones de grabacion.
- Licencia CC BY-SA 4.0: permite uso comercial, pero obliga a atribucion y a compartir las obras derivadas bajo la misma licencia, lo que puede ser incompatible con productos propietarios que no quieran liberar sus adaptaciones.
- Modelo en fase de investigacion (articulo en revision); no hay garantias de mantenimiento ni de soporte.
- No se documentan caracteristicas de robustez, calibracion ni evaluacion en dominios fuera del corpus de entrenamiento.
- El pipeline no esta declarado en Hugging Face, por lo que puede requerir configuracion manual del pipeline de ASR.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/palli23/wav2vec2-base-samromur2105-50h
- Glóð: https://glod.ai
- Corpus Samrómur: no disponible en la informacion proporcionada
- Articulo "Scaling Smaller ASR Models Against Multilingual ASR Giants" (ICASSP 2027, en revision): no disponible en la informacion proporcionada
- Repositorio del autor: no disponible en la informacion proporcionada
