# Tahir64506/marian-ru-en

## Resumen

Marian Roman Urdu to English translation es un modelo de traduccion automatica neuronal desarrollado por Tahir64506 (NLP Lab OEL, asignatura AIN472-L, Iqra University). Se trata de un fine-tuning del modelo base Helsinki-NLP/opus-mt-mul-en sobre el corpus RUWV-NSR (Ahmed 2024, Mendeley Data), un conjunto de pares roman urdu-ingles extraidos de comentarios de redes sociales. El objetivo es cubrir la traduccion de roman urdu (urdu escrito con alfabeto latino, habitual en redes sociales) hacia ingles, una direccion poco atendida por los modelos multilingues genericos.

El modelo emplea la arquitectura Marian (transformer encoder-decoder de traduccion, originalmente de MarianNMT) con 77.058.732 parametros en formato safetensors, y un tamano de repositorio de 0,3 GB. La model card reporta una mejora sustancial sobre el modelo base en el conjunto de evaluacion reservado de 2.338 pares: BLEU pasa de 2,26 a 19,07 y chrF de 18,69 a 43,39.

Es relevante por dos motivos: primero, demuestra que un fine-tuning relativamente barato sobre un modelo de traduccion existente puede recuperar decenas de puntos de BLEU en un dominio especifico (texto informal de redes sociales); segundo, expone con claridad las limitaciones del propio benchmark, ya que el autor advierte que los pares de evaluacion no son resenas de producto y, por tanto, las metricas no miden directamente la calidad en ese dominio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder para traduccion automatica) |
| Parametros totales | 77.058.732 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | ur (roman urdu), en |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors |
| Modelo base | Helsinki-NLP/opus-mt-mul-en |
| Dataset de fine-tuning | RUWV-NSR (Ahmed 2024, Mendeley Data, DOI 10.17632/v5jfhsvtmd.5, CC BY 4.0) |
| Tamano del repositorio | 0,3 GB |
| Pipeline | translation |

## Arquitectura y entrenamiento

El modelo es un MarianNMT estandar, es decir, un transformer encoder-decoder con atencion completa, disenado especificamente para traduccion automatica. Parte de Helsinki-NLP/opus-mt-mul-en, un modelo multilingue a ingles entrenado sobre corpus OPUS, y se afina sobre el corpus RUWV-NSR de roman urdu. No se documenta en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF, DPO o decodificacion especulativa; al tratarse de un modelo de traduccion, lo habitual en esta familia es entrenamiento supervisado sobre pares paralelos, sin etapas de alineacion por preferencias.

La innovacion principal no esta en la arquitectura, sino en el dominio: el roman urdu es una variante escrita del urdu con alfabeto latino, muy frecuente en redes sociales y practicamente ausente de los corpus paralelos clasicos. El fine-tuning sobre RUWV-NSR (comentarios de redes sociales) adapta el modelo base a esa variante ortografica. El autor advierte explicitamente que los pares de evaluacion son comentarios de redes sociales y no resenas de producto tipo Daraz, de modo que las metricas reportadas no deben extrapolarse sin validacion a otros registros.

## Capacidades

- Traduccion de roman urdu a ingles en el pipeline `translation`.
- Manejo de texto informal propio de redes sociales (ortografia no normalizada, abreviaturas, mezcla de idiomas).
- Traduccion unidireccional ur (roman urdu) a en; no se documenta la direccion inversa.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingue mas alla de los pares ur-en; el modelo base es multilingue a ingles, pero el fine-tuning se limita al par declarado.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Moderacion de contenido en redes sociales: traduccion de comentarios en roman urdu a ingles para que los equipos de moderacion puedan revisarlos con herramientas en ingles, aprovechando que el modelo fue afinado precisamente sobre ese registro.
- Analisis de sentimiento y opinion: preprocesado de comentarios en roman urdu hacia ingles para alimentar pipelines de NLP entrenados en ingles (clasificadores, modelos de embeddings), tal como sugiere el repositorio del autor (nlp-review-analyzer).
- Investigacion en NLP de bajo recursos: punto de partida o baseline para experimentos sobre roman urdu, con metricas de referencia publicadas (BLEU 19,07; chrF 43,39) sobre 2.338 pares reservados.
- Localizacion de contenido generado por usuarios: traduccion de comentarios y mensajes de comunidades de habla urdu que escriben en alfabeto latino, para publicacion o analisis en ingles.
- Enriquecimiento de datasets: generacion de traducciones al ingles de corpus en roman urdu para aumentar el volumen de datos paralelos disponibles en proyectos de investigacion.
- Despliegue ligero en CPU: con 77 millones de parametros y 0,3 GB de pesos, el modelo puede servirse en entornos sin GPU para tareas de traduccion por lotes de baja latencia, siempre que se valide la calidad en el dominio concreto de destino.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre 2.338 pares reservados (comentarios de redes sociales), comparando el modelo afinado con el modelo base:

| Metrica | Modelo base (opus-mt-mul-en) | Modelo afinado |
|---|---|---|
| BLEU | 2,26 | 19,07 |
| chrF | 18,69 | 43,39 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni comparaciones con otros sistemas de traduccion roman urdu-ingles.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,31 GB solo para pesos; en la practica, con overhead de activaciones y tokenizador, menos de 1 GB.
- VRAM estimada en FP16: aproximadamente 0,15 GB para pesos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria; el modelo es viable en GTX 1650, RTX 3050, RTX 4090, A100 o H100 sin problema, aunque las GPU de gama alta no aportan ventaja significativa por el reducido tamano.
- Cabe holgadamente en GPU de consumo e incluso en CPU; es un candidato claro para despliegue en contenedores ligeros.
- Opciones de despliegue: transformers (pipeline `translation`), servidores de inferencia compatibles con modelos Marian (por ejemplo, Hugging Face Inference Endpoints o TGI si soporta la arquitectura), y exportacion a otros runtimes si se convierte desde safetensors. No se documentan pesos GGUF ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano, se espera un throughput alto en CPU y muy alto en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Tahir64506/marian-ru-en | 77,1 M | no disponible | ur (roman), en | CC BY 4.0 | Fine-tuning especifico sobre RUWV-NSR; BLEU 19,07 en su conjunto de evaluacion |
| Helsinki-NLP/opus-mt-mul-en | no disponible en la informacion | no disponible | multilingue a en | no disponible en la informacion | Modelo base; BLEU 2,26 en el mismo conjunto de evaluacion |
| Otros modelos de traduccion roman urdu-ingles | no disponible | no disponible | no disponible | no disponible | No se han identificado alternativas comparables en la informacion proporcionada |

La comparacion con el modelo base es la unica disponible con cifras; no se han publicado comparaciones con sistemas comerciales (Google Translate, DeepL) ni con otros fine-tunings de roman urdu.

## Limitaciones y advertencias

- El propio autor advierte que los pares de evaluacion son comentarios de redes sociales y no resenas de producto, por lo que las metricas no miden calidad en dominios como resenas de comercio electronico.
- El rendimiento en dominios formales (documentos, prensa, texto tecnico) no esta evaluado y podria degradarse respecto al modelo base.
- Traduccion unidireccional: no se documenta la direccion ingles a roman urdu.
- El roman urdu carece de ortografia estandar, lo que introduce variabilidad en la calidad segun el estilo del usuario.
- Riesgo de alucinacion y de traducciones literalmente incorrectas en frases idiomaticas o con mezcla de idiomas, comun en redes sociales.
- Sesgos: al entrenarse sobre comentarios de redes sociales, puede heredar sesgos de ese corpus; no se documenta ninguna evaluacion de sesgo.
- Licencia CC BY 4.0: permite uso comercial con atribucion, pero conviene revisar las condiciones del corpus RUWV-NSR y del modelo base por si imponen requisitos adicionales.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni validacion independiente.
- No se documentan pesos cuantizados ni formatos alternativos a safetensors, lo que limita el despliegue en runtimes que solo aceptan GGUF.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tahir64506/marian-ru-en
- Codigo del autor: https://github.com/Tahir64506/nlp-review-analyzer
- Dataset RUWV-NSR (referencia): DOI 10.17632/v5jfhsvtmd.5 (Mendeley Data, Ahmed 2024)
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-mul-en
