# officialmobai/Persian-meow

## Resumen

Persian-meow es una conversión no oficial al formato GGUF del modelo SeyedAli/Persian-Speech-Transcription-Wav2Vec2-V1, un sistema de reconocimiento automático del habla (ASR) especializado en persa (farsi). Lo publica el usuario officialmobai y su único valor añadido respecto al modelo original es el cambio de formato: empaqueta los pesos en GGUF para poder ejecutarlos con el motor CrispASR mediante su backend `wav2vec2`. Todos los méritos del entrenamiento corresponden al autor original.

El modelo se basa en la arquitectura wav2vec2, un transformer convolucional diseñado para procesar audio en bruto y transcribirlo a texto. Con 315.478.568 parámetros (aproximadamente 315 M), se sitúa en la gama media de los modelos ASR y está pensado para transcripción de audio en persa, no para generación de texto libre ni razonamiento. Su relevancia es acotada: cubre un nicho lingüístico poco atendido (persa) y ofrece una vía de despliegue ligera mediante cuantización GGUF.

La ficha resulta útil para quien necesite transcripción en persa con un modelo de menos de 1 GB en disco y quiera evaluar si la cuantización q5_k o q4_k conserva calidad suficiente. No obstante, el autor advierte explícitamente de que la precisión de los ficheros cuantizados no se ha medido, por lo que cualquier uso en producción exige validación propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 (transformer convolucional para audio) |
| Parametros totales | 315.478.568 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo procesa ventanas de audio; la model card no especifica límite) |
| Tipos de cuantizacion | f16, q8_0, q5_k, q4_k (GGUF) |
| Idiomas soportados | persa (fa) |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La arquitectura es wav2vec2, un modelo que combina un extractor de características convolucional con un transformer que opera sobre las representaciones latentes del audio. Está entrenado para la tarea de reconocimiento automático del habla: recibe una señal de audio y produce la secuencia de texto correspondiente. La model card de esta conversión no aporta detalles sobre el número de tokens de audio, la composición del corpus de entrenamiento ni si se aplicaron técnicas de ajuste fino supervisado o decodificación con modelo de lenguaje; esa información, si existe, residiría en el repositorio del modelo base SeyedAli/Persian-Speech-Transcription-Wav2Vec2-V1.

La única innovación técnica de esta ficha es la propia conversión a GGUF mediante el conversor de CrispASR y la herramienta `crispasr-quantize`, sin matriz de importancia. Se ofrecen cuatro niveles de cuantización: f16 como referencia, q8_0 casi sin pérdida, q5_k como equilibrio entre tamaño y calidad, y q4_k como la variante más pequeña. El autor no ha medido la degradación de precisión de las variantes cuantizadas.

## Capacidades

- Transcripción de audio en persa a texto (ASR) mediante el backend `wav2vec2` de CrispASR.
- Procesamiento de audio en bruto sin necesidad de un pipeline separado de extracción de características.
- Ejecución en formato GGUF con distintos niveles de cuantización para ajustar el consumo de recursos.
- No soporta generación de texto libre, razonamiento, código ni matemáticas: es un modelo puramente acústico-a-texto.
- No dispone de tool calling ni function calling.
- No está diseñado para razonamiento multi-paso ni para uso como agente.
- Capacidad multilingüe limitada al persa; no se documentan otros idiomas.

## Casos de uso

- Transcripción de reuniones y entrevistas en persa: el modelo convierte grabaciones de audio en texto plano, adecuado para actas o resúmenes posteriores con un modelo de lenguaje aparte.
- Subtitulado de vídeo en persa: se puede integrar en un pipeline que extraiga la pista de audio y genere subtítulos con marcas de tiempo, usando la variante q5_k para equilibrar tamaño y calidad.
- Archivado y búsqueda de contenido audiovisual: transcribir un archivo de audio en persa permite indexarlo y hacerlo buscable por texto.
- Atención al cliente con voz en persa: transcripción de llamadas grabadas para su análisis posterior o para alimentar un sistema de análisis de sentimiento.
- Investigación lingüística: generación de corpus transcritos de persa hablado para estudios fonéticos o de procesamiento del lenguaje natural.
- Despliegue en entornos con recursos limitados: la variante q4_k, con un repositorio de 0,9 GB, permite ejecutar transcripción en máquinas sin GPU dedicada, siempre que se valide la precisión en el audio objetivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que la precisión de los ficheros cuantizados no se ha medido, y la model card no incluye métricas de WER (word error rate) ni comparaciones con otros sistemas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por el tamaño del modelo (315 M de parámetros) cabe holgadamente en GPUs de consumo, pero no se documentan cifras.
- GPU recomendadas: no disponible; cualquier GPU con al menos unos pocos GB de VRAM debería bastar, aunque no se confirma.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del modelo y las cuantizaciones q5_k y q4_k, pero no hay confirmación del autor.
- Opciones de despliegue: CrispASR con backend `wav2vec2`, según el comando de ejemplo de la model card (`crispasr --backend wav2vec2 -m persian-wav2vec2-v1-q5_k.gguf -f audio.wav -l fa`).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Persian-meow (esta ficha) | 315 M | no disponible | MIT | GGUF | Conversion no oficial para CrispASR |
| SeyedAli/Persian-Speech-Transcription-Wav2Vec2-V1 | 315 M | no disponible | no disponible | safetensors | Modelo base original |
| Otros ASR persas (p. ej. variantes Whisper) | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la informacion proporcionada |

No se dispone de información suficiente para comparar rendimiento (WER) con alternativas, ya que no se han publicado métricas en la documentación disponible.

## Limitaciones y advertencias

- Conversión no oficial: el repositorio solo cambia el formato de los pesos; cualquier problema de calidad proviene del modelo base o de la cuantización.
- Precisión de las cuantizaciones no medida: el autor advierte que no ha evaluado la exactitud de q8_0, q5_k ni q4_k; hay que probarlas con audio propio antes de usarlas en producción.
- Sesgos desconocidos: no se documenta la composición del corpus de entrenamiento, por lo que no se pueden evaluar sesgos de acento, género, edad o registro.
- Riesgo de alucinación en ASR: como todo sistema de reconocimiento, puede producir transcripciones incorrectas en audio con ruido, solapamiento de voces o acentos no representados en el entrenamiento.
- Limitación de idioma: solo persa; no se debe esperar buen rendimiento en otros idiomas.
- Licencia MIT: permite uso comercial, pero conviene verificar la licencia del modelo base, que no se detalla en la información disponible.
- Sin métricas publicadas: no hay WER ni comparaciones que permitan estimar la calidad objetiva frente a alternativas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/officialmobai/Persian-meow
- Modelo base: https://huggingface.co/SeyedAli/Persian-Speech-Transcription-Wav2Vec2-V1
- CrispASR (motor de inferencia): https://github.com/CrispStrobe/CrispASR
