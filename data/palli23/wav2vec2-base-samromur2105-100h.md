# palli23/wav2vec2-base-samromur2105-100h

## Resumen

wav2vec2-base-samromur2105-100h es un modelo de reconocimiento automático del habla (ASR) para islandés, desarrollado por Páll Rúnarsson en el laboratorio HUMI (Language and Voice Laboratory) de la Universidad de Reikiavik. Se trata de un ajuste fino de la arquitectura wav2vec2-base sobre 100 horas de audio del corpus Samrómur, y forma parte del conjunto de checkpoints de escalado «samromur-21.05», concebido para el artículo «Scaling Smaller ASR Models Against Multilingual ASR Giants for Low-Resource Languages: A Comprehensive Evaluation for Icelandic», en revisión para ICASSP 2027.

El modelo aborda un problema clásico en lenguas de bajos recursos: la disyuntiva entre emplear modelos multilingües masivos (tipo Whisper) o entrenar modelos monolingües pequeños y especializados. Con 94,4 millones de parámetros y un repositorio de solo 0,4 GB, este checkpoint sirve como punto de referencia para medir cuánto rendimiento se puede obtener con un presupuesto de datos limitado (100 horas) frente a alternativas mucho mayores.

Es relevante ahora porque permite desplegar ASR islandés en hardware modesto, con un consumo de recursos muy inferior al de los modelos multilingües de referencia, y porque su publicación acompaña a una evaluación sistemática del escalado de datos en condiciones de bajos recursos. El modelo es monolingüe (islandés) y se distribuye con licencia CC BY-SA 4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2-base (transformer encoder sobre representaciones convolucionales de audio) |
| Parametros totales | 94.403.241 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; ventana de entrada típica de wav2vec2, no especificada en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización no documentada por el autor) |
| Idiomas soportados | islandés (is) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura wav2vec2-base: un extractor de características convolucional que procesa la forma de onda cruda y un encoder transformer que produce representaciones contextualizadas del audio, sobre las que se aplica una cabeza de clasificación CTC para la transcripción. El checkpoint parte de los pesos preentrenados de wav2vec2-base y se ajusta de forma supervisada para ASR en islandés.

El entrenamiento se realizó sobre 100 horas de audio del corpus Samrómur, un conjunto de habla leída en islandés recogido de forma colaborativa. La model card no detalla la composición exacta del subconjunto, el número de épocas, la tasa de aprendizaje ni si se aplicaron técnicas de aumento de datos o regularización. Tampoco se documenta el uso de RLHF ni de decodificación especulativa; se trata de un ajuste supervisado estándar con CTC. El checkpoint forma parte de una serie de escalado (samromur-21.05) que permite comparar el efecto del volumen de datos de entrenamiento sobre el rendimiento final.

## Capacidades

- Reconocimiento automático del habla en islandés a partir de audio en forma de onda.
- Transcripción de habla leída, correspondiente al dominio del corpus Samrómur.
- Salida a nivel de carácter o subpalabra mediante decodificación CTC (según la configuración estándar de wav2vec2).
- Modelo monolingüe: no soporta otros idiomas.
- No dispone de tool calling, function calling ni capacidades de agente.
- No dispone de modo de razonamiento (thinking), visión ni audio generativo.
- No es un modelo de generación de texto: su única tarea es la transcripción de audio.

## Casos de uso

- Transcripción de audio islandés en local: el modelo puede ejecutarse en CPU o GPU modesta para convertir grabaciones en texto, gracias a sus 94,4 millones de parámetros y a un repositorio de 0,4 GB.
- Subtitulado automático de contenido audiovisual en islandés: adecuado para material con habla leída y calidad de audio razonable, que es el dominio de entrenamiento.
- Investigación en ASR de bajos recursos: sirve como línea base monolingüe pequeña para comparar contra modelos multilingües grandes en experimentos académicos.
- Evaluación del escalado de datos: al formar parte de una serie de checkpoints con distintos volúmenes de horas, permite estudiar la curva de rendimiento frente a datos de entrenamiento.
- Preservación y accesibilidad lingüística: transcripción de archivos orales islandeses (entrevistas, documentos sonoros) para su indexación y búsqueda textual.
- Prototipado de asistentes de voz para islandés: integración como componente ASR en pipelines de voz a texto antes de un componente de comprensión o traducción.
- Anotación asistida de corpus: generación de transcripciones preliminares que revisores humanos corrigen, reduciendo el coste de etiquetado de nuevos datos de habla islandesa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona el artículo en revisión para ICASSP 2027, pero no incluye cifras de WER, CER ni comparaciones numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión FP32 (94,4 millones de parámetros, aproximadamente 0,38 GB de pesos); en FP16, alrededor de 0,2 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria; el modelo es sobradamente pequeño para tarjetas de consumo como RTX 3060, RTX 4060 o superiores. También puede ejecutarse en CPU con latencia aceptable para lotes pequeños.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna e incluso en placas integradas con suficiente memoria compartida.
- Opciones de despliegue: transformers (pipeline de ASR), ONNX Runtime, TorchScript y servidores de inferencia compatibles con modelos de transformers. No se documenta compatibilidad explícita con vLLM, llama.cpp u Ollama, que están orientados a modelos generativos de texto.
- Latencia y throughput: no disponibles en la información proporcionada; dependen del hardware y de la longitud del audio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wav2vec2-base-samromur2105-100h | 94,4 M | audio, ventana no especificada | islandés | CC BY-SA 4.0 | Hugging Face |
| wav2vec2-base (original) | 94,4 M | audio, ventana de wav2vec2 | multilingüe (preentrenado, sin ASR directo) | MIT / Apache 2.0 según checkpoint | Hugging Face, fairseq |
| Whisper large-v3 | 1.550 M | audio de 30 s por ventana | multilingüe, incluye islandés | MIT | Hugging Face, OpenAI |
| Whisper small | 244 M | audio de 30 s por ventana | multilingüe, incluye islandés | MIT | Hugging Face, OpenAI |

La comparación de rendimiento (WER) entre estos modelos para islandés no está disponible en la información proporcionada. La diferencia principal radica en el tamaño: este checkpoint es entre 2,5 y 16 veces menor que las variantes de Whisper citadas, lo que reduce los requisitos de hardware a costa de una cobertura lingüística limitada al islandés.

## Limitaciones y advertencias

- Modelo monolingüe: solo transcribe islandés; el audio en otros idiomas producirá salidas incorrectas.
- Dominio restringido: entrenado sobre habla leída del corpus Samrómur, por lo que el rendimiento puede degradarse con habla espontánea, acentos marcados, ruido de fondo o audio telefónico.
- Riesgo de alucinación y errores de transcripción: como todo modelo CTC, puede omitir palabras, repetirlas o producir caracteres incorrectos, especialmente en segmentos ruidosos o con solapamiento de hablantes.
- Sesgos demográficos: la composición del corpus Samrómur (recogida colaborativa) puede sobrerrepresentar ciertos perfiles de hablantes; no se documenta un análisis de sesgos por edad, género o región.
- Licencia CC BY-SA 4.0: permite uso comercial, pero obliga a atribuir y a compartir las obras derivadas bajo la misma licencia, lo que puede ser incompatible con productos propietarios que no quieran liberar sus adaptaciones.
- Sin datos de evaluación pública: al no publicarse cifras de WER, no es posible estimar la calidad esperada en producción sin una evaluación propia.
- Fecha de creación futura en los metadatos (2026): conviene verificar la vigencia y el estado de revisión del artículo asociado antes de citarlo.
- No apto para tareas generativas: no genera texto libre, no responde preguntas ni ejecuta herramientas.

## Enlaces

- Hugging Face: https://huggingface.co/palli23/wav2vec2-base-samromur2105-100h
- Glóð (financiación): https://glod.ai
- Corpus Samrómur: no disponible en la información proporcionada
- Artículo ICASSP 2027: no disponible (en revisión)
- Repositorio de código: no disponible en la información proporcionada
