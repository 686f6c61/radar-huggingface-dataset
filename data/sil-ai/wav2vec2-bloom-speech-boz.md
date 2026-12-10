# sil-ai/wav2vec2-bloom-speech-boz

## Resumen

wav2vec2-bloom-speech-boz es un modelo de reconocimiento automatico del habla (ASR) desarrollado por SIL AI, la division de inteligencia artificial de SIL International, una organizacion dedicada a la documentacion y preservacion de lenguas minoritarias. El modelo esta afinado especificamente para el boz, una lengua hablada en Mali, y forma parte del proyecto Bloom Speech, una iniciativa que busca llevar capacidades de procesamiento de voz a idiomas con pocos recursos digitales.

El modelo se construye sobre la arquitectura wav2vec2, un transformer disenado originalmente por Facebook AI para el preentrenamiento autosupervisado de representaciones de audio, y se ha afinado para la tarea de transcripcion de voz a texto en boz. Con un tamano de repositorio de 7,6 GB, corresponde a una variante de gran tamano de la familia wav2vec2 (probablemente la version large o xls-r), aunque la model card no especifica el numero exacto de parametros.

Su relevancia radica en que el boz es una lengua con escasisimos recursos computacionales, y este modelo representa uno de los pocos sistemas ASR publicos disponibles para ella. El acceso esta restringido (gated), lo que requiere aceptar condiciones en Hugging Face antes de su descarga, y la licencia es de tipo "other", lo que obliga a revisar los terminos especificos antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 (transformer para ASR) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; ventana tipica wav2vec2 de ~10 s por fragmento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | boz (lengua bozo, Mali) |
| Licencia | other (acceso restringido, requiere aceptar condiciones) |
| Formato de pesos | pytorch (safetensors/bin segun transformers) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura wav2vec2, que combina un extractor de caracteristicas convolucional que procesa la forma de onda de audio en bruto con un transformer que modela las representaciones contextuales. El preentrenamiento original de wav2vec2 se realiza de forma autosupervisada sobre audio sin transcribir, y posteriormente se afina con datos etiquetados (audio y transcripcion) para la tarea de ASR. En este caso, el afinamiento se ha realizado sobre el conjunto de datos bloom_speech, en su subconjunto para el idioma boz.

La model card indica que el modelo fue generado con la libreria `transformers` mediante el flujo `generated_from_trainer`, lo que sugiere un afinamiento estandar supervisado sobre una base wav2vec2 preentrenada. No se dispone de informacion detallada sobre el numero de horas de audio de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de aumento de datos o regularizacion especificas. Tampoco se documenta el uso de RLHF ni de decodificacion especulativa, innovaciones que no aplican de forma habitual en modelos ASR de esta familia.

## Capacidades

- Transcripcion de voz a texto en lengua boz (reconocimiento automatico del habla).
- Procesamiento de audio en bruto (forma de onda) sin necesidad de extraccion manual de caracteristicas.
- Afinamiento especifico sobre el corpus Bloom Speech para el dominio y la variedad linguistica del boz.
- Integracion con el pipeline `automatic-speech-recognition` de Hugging Face Transformers.
- Compatibilidad con endpoints de inferencia (tag `endpoints_compatible`).
- No se documentan capacidades de traduccion, sintesis de voz, diarizacion de hablantes ni tool calling.

## Casos de uso

- Documentacion linguistica de la lengua boz: investigadores y linguistas pueden transcribir grabaciones de campo de hablantes nativos para crear corpus textuales anotados, aprovechando que el modelo esta afinado especificamente en esta lengua.
- Preservacion digital de patrimonio oral: archivos sonoros de tradicion oral boz (cuentos, cantos, historia oral) pueden convertirse en texto searchable para su conservacion y estudio.
- Subtitulado y transcripcion de materiales audiovisuales en boz: organizaciones locales pueden generar subtitulos para videos educativos o divulgativos dirigidos a comunidades bozohablantes.
- Herramientas de alfabetizacion: aplicaciones de aprendizaje de la lectoescritura en boz que conviertan el habla del alumno en texto para su evaluacion, aunque con las cautelas propias del WER del modelo.
- Investigacion en ASR de bajos recursos: sirve como linea base y punto de comparacion para el desarrollo de nuevos modelos ASR en lenguas malienses y otras lenguas africanas de bajos recursos.
- Analisis de datos de encuestas orales: transcripcion semiautomatica de entrevistas y encuestas realizadas en boz para su posterior analisis cualitativo o cuantitativo, con revision humana dada la tasa de error.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Metrica | Valor | Conjunto |
|---|---|---|
| Test WER | 30,78 % | Bloom Speech boz (test) |
| Test CER | 8,35 % | Bloom Speech boz (test) |

No se han publicado en la informacion disponible resultados comparativos con otros modelos en MMLU, HumanEval, GSM8K ni otros benchmarks estandar, dado que se trata de un modelo ASR y no de un modelo de lenguaje general.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por el tamano del repositorio (7,6 GB) se trata previsiblemente de una variante grande de wav2vec2, que en fp32 puede requerir del orden de 4-8 GB de VRAM, aunque esta cifra es orientativa y no esta confirmada por el autor.
- GPU recomendadas: no especificadas por el autor; para una variante wav2vec2 large, una GPU con al menos 8-16 GB de VRAM (RTX 3090, RTX 4090, A10, A100) seria adecuada.
- Cabe en GPU de consumo: probablemente si en tarjetas con 8 GB o mas, segun la variante exacta y la precision empleada, si bien no hay confirmacion oficial.
- Opciones de despliegue: pipeline de Transformers, Hugging Face Inference Endpoints (tag `endpoints_compatible`), y potencialmente ONNX o torchscript si se exporta; no se documenta soporte explicito para vLLM, llama.cpp ni Ollama (herramientas orientadas a modelos de lenguaje, no a ASR).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Como referencia cualitativa, la familia wav2vec2 de Facebook AI (variantes base, large y XLS-R) es la base arquitectonica sobre la que se construye este modelo, y existen otros modelos ASR multilingues como MMS (Meta) o Whisper (OpenAI), pero no se aportan datos de rendimiento comparables para el boz en la informacion disponible.

| Modelo | Parametros | Contexto | WER (boz) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wav2vec2-bloom-speech-boz | no disponible | no disponible | 30,78 % | other (gated) | Hugging Face (restringido) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Tasa de error de palabra (WER) del 30,78 % en el conjunto de test, lo que implica que aproximadamente una de cada tres palabras puede transcribirse de forma incorrecta; no es apto para produccion sin revision humana.
- El modelo esta especializado exclusivamente en la lengua boz; no soporta otros idiomas ni code-switching.
- No se documentan sesgos especificos, pero al entrenarse sobre un corpus limitado (Bloom Speech) puede presentar sesgos hacia las variedades, hablantes o dominios representados en dicho corpus.
- Riesgo de alucinacion y de transcripciones erroneas, especialmente con audio ruidoso, acentos no representados o vocabulario fuera del dominio de entrenamiento.
- Licencia "other" con acceso restringido: es imprescindible revisar los terminos de uso en la pagina de Hugging Face antes de cualquier uso, incluido el comercial; no se garantiza permiso de uso comercial.
- El modelo requiere aceptar condiciones (gated) para su descarga, lo que anade una dependencia de aprobacion por parte del autor.
- No se dispone de informacion sobre el numero exacto de parametros, horas de audio de entrenamiento ni composicion del dataset, lo que dificulta evaluar su robustez.
- Fecha de creacion en 2022 y actualizacion de metadatos en 2026; conviene verificar si existen versiones posteriores o correcciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sil-ai/wav2vec2-bloom-speech-boz
- Dataset Bloom Speech: https://huggingface.co/datasets/sil-ai/bloom-speech
- Organizacion SIL AI en Hugging Face: https://huggingface.co/sil-ai
- Paper original de wav2vec2 (Facebook AI): no disponible en la informacion proporcionada
- Blog o repositorio del proyecto Bloom Speech: no disponible en la informacion proporcionada
