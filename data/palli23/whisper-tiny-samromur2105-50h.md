# palli23/whisper-tiny-samromur2105-50h

## Resumen

whisper-tiny-samromur2105-50h es un modelo de reconocimiento automático del habla (ASR) en islandés, desarrollado por Páll Rúnarsson en el Laboratorio HUMI (Language and Voice Laboratory) de la Universidad de Reikiavik. Se trata de un ajuste fino del modelo Whisper Tiny de OpenAI sobre 50 horas del corpus Samrómur 21.05, y forma parte de un conjunto de checkpoints de escalado creado para el artículo "Scaling Smaller ASR Models Against Multilingual ASR Giants for Low-Resource Languages", pendiente de revisión para ICASSP 2027.

El modelo aborda un problema concreto: la transcripción de voz en islandés, una lengua de bajos recursos para la que los grandes modelos ASR multilingües rinden de forma desigual. La hipótesis del trabajo es que modelos pequeños especializados pueden competir con modelos multilingües mucho mayores cuando se entrenan con datos específicos del idioma. Con 37,7 millones de parámetros y un repositorio de solo 0,2 GB, es un modelo extremadamente ligero, pensado para despliegues con recursos limitados.

Es relevante ahora porque demuestra una estrategia de escalado reproducible (checkpoints con distintas cantidades de horas de entrenamiento) aplicada a una lengua de bajos recursos, y porque su tamaño permite ejecución en CPU o en GPUs de consumo, algo poco habitual en sistemas ASR de calidad. El modelo está publicado con licencia CC-BY-SA-4.0 y solo soporta islandés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder para ASR), variante Tiny |
| Parametros totales | 37.760.640 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (Whisper Tiny usa ventanas de audio de 30 s; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | islandés (is) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Whisper Tiny de OpenAI, un transformer encoder-decoder diseñado para transcripción de audio a texto. El encoder procesa representaciones log-Mel del audio y el decoder genera la transcripción de forma autorregresiva. Con 37,7 millones de parámetros, es la variante más pequeña de la familia Whisper.

El entrenamiento consistió en un ajuste fino sobre 50 horas del corpus Samrómur 21.05, un conjunto de habla leída en islandés. La model card no detalla la composición exacta del dataset, el número total de pasos de entrenamiento, la configuración de hiperparámetros ni si se aplicaron técnicas de aumento de datos o regularización. Tampoco se especifica si hubo etapas de ajuste adicionales más allá del fine-tuning supervisado estándar de ASR. El modelo forma parte de un conjunto de checkpoints de escalado, lo que sugiere que existen variantes entrenadas con otras cantidades de horas (el sufijo "50h" indica este punto de la curva).

## Capacidades

- Transcripción de voz a texto en islandés (speech-to-text).
- Reconocimiento de habla leída, dado que el corpus de entrenamiento es Samrómur, compuesto principalmente de lectura de textos.
- Ejecución ligera: 37,7 millones de parámetros permiten inferencia en CPU y en hardware de bajos recursos.
- No se documenta soporte de tool calling ni function calling.
- No se documenta capacidad de agentes ni razonamiento multi-paso.
- Multilingüismo: no; el modelo está especializado exclusivamente en islandés.
- No se documentan capacidades de visión, audio más allá de ASR, ni modo de razonamiento extendido.
- No se documenta traducción de voz a texto entre idiomas.

## Casos de uso

- Transcripción de reuniones y entrevistas en islandés: el modelo convierte grabaciones de audio en texto para actas y documentación, con un coste computacional mínimo gracias a sus 37,7 millones de parámetros.
- Subtitulado automático de contenido audiovisual islandés: adecuado para vídeos de habla clara y leída, que es el dominio del corpus Samrómur; puede integrarse en pipelines de postproducción para generar subtítulos preliminares que luego se revisan manualmente.
- Archivado y búsqueda de material oral: transcripción de archivos de audio históricos o institucionales en islandés para permitir búsqueda por texto sobre colecciones de voz.
- Asistentes de voz para islandés en dispositivos embebidos: su tamaño reducido permite ejecutarlo en Raspberry Pi o en CPUs de servidores modestos, habilitando comandos de voz locales sin depender de la nube.
- Investigación en ASR de bajos recursos: sirve como línea base y punto de comparación en estudios sobre escalado de datos para lenguas minoritarias, dado que forma parte de un conjunto de checkpoints con distintos volúmenes de entrenamiento.
- Accesibilidad: generación de transcripciones en tiempo casi real para personas con discapacidad auditiva en contextos donde el islandés es la lengua de uso, con despliegue local que evita enviar audio a servicios externos.
- Herramientas educativas: transcripción de clases y material didáctico en islandés para su posterior análisis o indexación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente referencia el artículo en revisión para ICASSP 2027, sin incluir tablas de WER (word error rate) ni comparaciones numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (37,7 millones de parámetros en float32 ocupan aproximadamente 150 MB); con cuantización a int8, alrededor de 40 MB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de memoria; tarjetas como RTX 3060, RTX 4090, A100 o H100 son sobredimensionadas para este modelo, pero funcionarán sin problema.
- Cabe en cualquier GPU de consumo, e incluso en CPU: es viable en Raspberry Pi 4/5 y en portátiles sin GPU dedicada.
- Opciones de despliegue: transformers (Hugging Face), pipelines de ASR de la librería transformers, whisper.cpp (previa conversión de pesos), y potencialmente ONNX Runtime. No se confirma soporte directo en vLLM ni TGI, orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada. Por el tamaño del modelo, se espera una latencia muy baja en GPU y aceptable en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-tiny-samromur2105-50h | 37,7 M | ventana de 30 s (Whisper Tiny) | islandés | CC-BY-SA-4.0 | Hugging Face |
| Whisper Tiny original (OpenAI) | 39 M | ventana de 30 s | multilingüe (99 idiomas) | MIT | Hugging Face, OpenAI |
| Whisper Small (OpenAI) | 244 M | ventana de 30 s | multilingüe | MIT | Hugging Face, OpenAI |
| Wav2Vec2-base (fine-tune islandés, si existe) | ~95 M | no disponible | islandés | variable | Hugging Face |

La comparación de rendimiento (WER) no está disponible: la model card no publica métricas. Frente a Whisper Tiny original, este modelo sacrifica cobertura multilingüe a cambio de especialización en islandés; frente a Whisper Small, ofrece un tamaño seis veces menor con la hipótesis (no verificada en la información disponible) de rendimiento comparable en el dominio islandés. La licencia CC-BY-SA-4.0 es más restrictiva que la MIT de los modelos originales de OpenAI.

## Limitaciones y advertencias

- Especializado exclusivamente en islandés: no transcribe otros idiomas y no debe usarse como ASR multilingüe.
- Entrenado sobre habla leída (Samrómur): el rendimiento en habla espontánea, con acentos marcados, ruido de fondo o solapamiento de hablantes puede degradarse notablemente; no hay datos publicados que lo cuantifiquen.
- Riesgo de alucinación: como todos los modelos Whisper, puede generar texto que no corresponde al audio, especialmente en segmentos silenciosos o con ruido.
- Licencia CC-BY-SA-4.0: permite uso comercial con atribución, pero obliga a compartir las obras derivadas bajo la misma licencia, lo que puede ser incompatible con productos propietarios.
- Sin métricas publicadas: no hay WER ni comparaciones verificables en la información disponible, por lo que la calidad real no puede evaluarse sin pruebas propias.
- Dataset de 50 horas: volumen limitado que puede provocar sobreajuste al estilo y vocabulario del corpus Samrómur.
- Sin soporte documentado de cuantización ni de formatos GGUF: el despliegue en whisper.cpp requeriría conversión manual no documentada.
- Advertencia sobre sesgos: no se documentan análisis de sesgo por género, edad o dialecto; el corpus Samrómur puede no representar toda la variación dialectal del islandés.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/palli23/whisper-tiny-samromur2105-50h
- Glóð (financiador): https://glod.ai
- Corpus Samrómur: no disponible en la información proporcionada
- Artículo "Scaling Smaller ASR Models Against Multilingual ASR Giants for Low-Resource Languages" (ICASSP 2027, en revisión): no disponible enlace directo
- Whisper Tiny original de OpenAI: no disponible enlace directo en la información proporcionada
- Laboratorio HUMI, Universidad de Reikiavik: no disponible enlace directo en la información proporcionada
