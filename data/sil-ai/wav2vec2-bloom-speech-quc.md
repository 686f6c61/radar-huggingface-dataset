# sil-ai/wav2vec2-bloom-speech-quc

## Resumen

wav2vec2-bloom-speech-quc es un modelo de reconocimiento automatico del habla (ASR) desarrollado por SIL AI, la division de inteligencia artificial de SIL International, una organizacion con larga trayectoria en documentacion linguistica. El modelo esta especializado en quiche (quc), una lengua maya hablada principalmente en Guatemala, y forma parte de la iniciativa Bloom Speech, orientada a construir tecnologia de voz para lenguas con pocos recursos digitales.

Tecnicamente se trata de un ajuste fino de la arquitectura wav2vec2 de Meta AI sobre el corpus Bloom Speech en quiche. wav2vec2 es un modelo auto-supervisado que aprende representaciones del audio sin transcripciones y despues se ajusta con datos etiquetados para tareas de transcripcion. El repositorio ocupa 3,8 GB, lo que corresponde a los pesos completos en precision flotante de 32 bits.

Su relevancia actual radica en que cubre una lengua para la que practicamente no existen sistemas ASR comerciales. Con un WER de 35,08 y un CER de 10,1 sobre el conjunto de test declarado por el autor, es un punto de partida funcional para investigacion y para aplicaciones de documentacion linguistica, aunque sus cifras de error siguen siendo altas para despliegues de produccion exigentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 (transformer convolucional + encoder transformer) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (audio de entrada, tipicamente segmentos de pocos segundos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | quiche (quc) |
| Licencia | other (licencia personalizada; acceso restringido en Hugging Face) |
| Formato de pesos | pytorch (checkpoint de transformers); safetensors no confirmado |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura wav2vec2: una pila de capas convolucionales que convierte la forma de onda de audio en una secuencia de representaciones latentes, seguida de un encoder transformer que modela el contexto. Sobre esta base se anade una cabeza de clasificacion CTC para producir transcripciones a nivel de caracter o subpalabra. El entrenamiento combina la fase auto-supervisada original de wav2vec2 (aprendizaje contrastivo sobre audio sin etiquetar) con un ajuste fino supervisado sobre el corpus Bloom Speech en quiche.

Los detalles concretos del volumen de datos, la composicion del corpus y si se aplicaron tecnicas de aumento de datos o decodificacion con modelo de lenguaje no estan disponibles en la informacion proporcionada. El modelo se genero con la libreria transformers y el framework Trainer, segun las etiquetas del repositorio, y se publico con registros de TensorBoard para el seguimiento del entrenamiento.

## Capacidades

- Transcripcion de audio a texto en quiche (quc).
- Reconocimiento de habla continua con salida CTC.
- Procesamiento de audio de entrada mediante el procesador wav2vec2 (remuestreo a 16 kHz).
- Integracion con la pipeline `automatic-speech-recognition` de transformers.
- Compatible con endpoints de Hugging Face (etiqueta endpoints_compatible).
- No soporta tool calling ni function calling.
- No dispone de modo de razonamiento multi-paso ni capacidades de agente.
- No es multimodal: solo procesa audio, no vision ni texto como entrada.
- Capacidad multilingue limitada exclusivamente al quiche.

## Casos de uso

- Documentacion linguistica de campo: investigadores que recogen grabaciones en quiche pueden transcribirlas automaticamente y revisar la salida, reduciendo el trabajo manual de transcripcion en una lengua sin herramientas comerciales.
- Subtitulado de material audiovisual comunitario: radios locales o proyectos culturales en Guatemala pueden generar subtitulos preliminares en quiche para archivos de audio y video.
- Preservacion del patrimonio oral: archivos de historia oral y tradicion maya pueden indexarse y hacerse buscables mediante transcripciones aproximadas.
- Investigacion en ASR de bajos recursos: sirve como linea base reproducible para experimentar con tecnicas de adaptacion, decodificacion con LM o aumento de datos en lenguas mayas.
- Herramientas educativas bilingues: apoyo a la ensenanza en quiche mediante transcripcion de lecciones orales, con revision humana posterior dado el nivel de error.
- Prototipos de asistentes de voz para comunidades quichehablantes: base para experimentar con interfaces de voz, siempre con supervision humana por el WER actual.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados de forma independiente):

| Metrica | Dataset | Valor |
|---|---|---|
| Test WER | Bloom Speech quc | 35,08 |
| Test CER | Bloom Speech quc | 10,1 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos sobre el mismo conjunto.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 3,8 GB en precision completa; en fp32 se necesita aproximadamente esa cantidad de memoria, y menos si se aplica cuantizacion dinamica o fp16.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para inferencia en fp32; A100 o H100 no son necesarias para uso individual.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares con VRAM suficiente.
- Opciones de despliegue: pipeline de transformers, vLLM no aplica (no es un modelo generativo de texto), TGI no aplica; para CPU puede usarse ONNX o la propia pipeline de transformers.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Idioma | Arquitectura | WER test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wav2vec2-bloom-speech-quc | quiche (quc) | wav2vec2 | 35,08 | other (restringida) | Hugging Face, gated |
| wav2vec2-base-960h | ingles | wav2vec2 | no disponible en esta ficha | Apache 2.0 | Hugging Face, abierta |
| whisper-small | multilingue (incluye varias lenguas, quiche no confirmado) | encoder-decoder transformer | no disponible en esta ficha | MIT | Hugging Face, abierta |

La comparacion directa con alternativas para quiche no esta disponible, ya que no se conocen otros modelos publicos para esta lengua en la informacion proporcionada.

## Limitaciones y advertencias

- WER de 35,08 en test: elevado para produccion; requiere revision humana o un modelo de lenguaje externo para mejorar la decodificacion.
- Entrenado unicamente en quiche; no generaliza a otras lenguas ni a variantes dialectales no representadas en Bloom Speech.
- Riesgo de alucinacion y errores sistematicos en audio con ruido, acentos no vistos o habla solapada.
- Sesgos potenciales derivados de la composicion del corpus Bloom Speech (hablantes, registro, dominio), no documentados en la informacion disponible.
- Licencia "other" con acceso restringido: es necesario aceptar condiciones en Hugging Face y verificar los terminos antes de cualquier uso comercial.
- Repositorio marcado como gated, lo que limita la distribucion y el despliegue automatizado sin gestion de credenciales.
- Sin datos publicados sobre cuantizacion ni latencia, lo que dificulta planificar despliegues en entornos con recursos limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sil-ai/wav2vec2-bloom-speech-quc
- Dataset Bloom Speech: https://huggingface.co/datasets/sil-ai/bloom-speech
- Organizacion SIL AI: https://huggingface.co/sil-ai
- Paper original de wav2vec2 (Meta AI): no disponible en la informacion proporcionada
- Repositorio o blog de Bloom Speech: no disponible en la informacion proporcionada
