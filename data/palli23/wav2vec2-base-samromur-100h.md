# palli23/wav2vec2-base-samromur-100h

## Resumen

wav2vec2-base-samromur-100h es un modelo de reconocimiento automático del habla (ASR) para islandés, desarrollado por Páll Rúnarsson en el HUMI Laboratory (Language and Voice Laboratory) de la Universidad de Reikiavik. Se trata de un ajuste fino del checkpoint base de wav2vec2 (94 millones de parámetros) sobre un subconjunto anidado de 100 horas del corpus Samrómur, que forma parte del pool de escalado Miljón/samromur-500h.

El modelo se enmarca en el trabajo de investigación "Scaling Smaller ASR Models Against Multilingual ASR Giants for Low-Resource Languages: A Comprehensive Evaluation for Icelandic", pendiente de revisión para ICASSP 2027. Su relevancia radica en explorar si modelos ASR pequeños y especializados pueden competir con sistemas multilingües de gran escala en lenguas de bajos recursos como el islandés, un idioma con pocos hablantes y recursos limitados.

Al ser un checkpoint de la serie de escalado, forma parte de un conjunto de modelos entrenados con distintas cantidades de datos (100h, presumiblemente otras duraciones) para estudiar la relación entre volumen de datos y calidad de transcripción. El modelo está disponible en formato safetensors con licencia CC-BY-SA-4.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | wav2vec2 (transformer convolucional + encoder transformer) |
| Parámetros totales | 94.402.472 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | islandés (is) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura wav2vec2, un sistema de representación auto-supervisada del habla que combina un extractor de características convolucional con un encoder transformer. La versión base cuenta con 94 millones de parámetros. El ajuste fino se realizó sobre 100 horas de audio del corpus Samrómur, un subconjunto anidado (nested subset) del pool de escalado mayor de 500 horas.

El entrenamiento se enmarca en un estudio sistemático de escalado que compara modelos ASR pequeños especializados con modelos multilingües de gran escala para el islandés. La model card no detalla el número exacto de tokens de audio, la composición del dataset ni si se aplicaron técnicas de aumento de datos o regularización específicas. Tampoco se especifican innovaciones técnicas adicionales como decodificación especulativa o atención lineal. Los resultados de WER y CER se remiten al artículo asociado, que está pendiente de revisión.

## Capacidades

- Reconocimiento automático del habla (ASR) para islandés: transcripción de audio a texto en islandés.
- Modelo especializado en una única lengua, optimizado para las particularidades fonéticas y léxicas del islandés.
- Entrenado sobre corpus Samrómur, que recoge habla leída y espontánea de hablantes nativos.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas ni visión.
- No soporta tool calling ni function calling.
- No está diseñado para agentes ni razonamiento multi-paso.
- Capacidades multilingües: limitadas al islandés; no se documenta soporte para otras lenguas.
- No se documentan modos especiales como thinking mode, audio generation ni otras capacidades adicionales.

## Casos de uso

- Transcripción de audio en islandés para subtitulado automático: el modelo puede convertir grabaciones de voz en texto para generar subtítulos en islandés, aprovechando su especialización en el idioma y su entrenamiento sobre habla nativa del corpus Samrómur.
- Digitalización de archivos orales islandeses: útil para transcribir entrevistas, programas de radio o archivos históricos en islandés, facilitando su indexación y búsqueda.
- Asistentes de voz para islandés: integración en sistemas de dictado o comandos de voz en aplicaciones dirigidas a hablantes de islandés, donde los modelos multilingües genéricos rinden peor.
- Investigación lingüística y fonética: generación de transcripciones para análisis de corpus orales, estudios de variación dialectal o análisis de habla espontánea en islandés.
- Evaluación comparativa de escalado de datos: uso como checkpoint de referencia en experimentos que estudian cómo varía el WER/CER con el volumen de datos de entrenamiento (100h frente a otros tamaños del pool).
- Accesibilidad: transcripción automática de contenido audiovisual para personas con discapacidad auditiva en el contexto islandés.
- Sistemas de atención al cliente en islandés: transcripción de llamadas o mensajes de voz para su procesamiento posterior en flujos de soporte, aunque con las limitaciones propias de un modelo de 94M.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite al artículo "Scaling Smaller ASR Models Against Multilingual ASR Giants for Low-Resource Languages: A Comprehensive Evaluation for Icelandic" (pendiente de revisión para ICASSP 2027) para consultar los resultados de WER y CER.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 94M de parámetros, en precisión FP32 requiere aproximadamente 0,4 GB solo para los pesos, más el overhead de activaciones y buffers de audio. En FP16, alrededor de 0,2 GB para los pesos.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; una RTX 3060, RTX 4090, A100 o H100 funcionarán sin problema, aunque el modelo es tan pequeño que la GPU no es un cuello de botella.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna (GTX 1060 en adelante) e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime, o conversión a otros formatos. No se documentan integraciones específicas con vLLM, llama.cpp u Ollama (estas herramientas están orientadas a modelos de lenguaje, no a ASR).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wav2vec2-base-samromur-100h | 94M | no disponible | islandés | CC-BY-SA-4.0 | Hugging Face |
| wav2vec2-base (original) | 94M | no disponible | multilingüe (preentrenado) | Apache 2.0 / MIT (según checkpoint) | Hugging Face |
| Modelos multilingües de gran escala (p. ej. Whisper) | variable (desde 39M hasta 1.5B) | 30 s de audio | multilingüe | MIT (Whisper) | Hugging Face / OpenAI |

La comparación directa con Whisper u otros sistemas multilingües requiere los datos de WER/CER del artículo asociado, no disponibles en esta ficha. El modelo se posiciona explícitamente frente a "gigantes multilingües" en el estudio de escalado, pero sin cifras publicadas no es posible establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: al entrenarse sobre el corpus Samrómur, el modelo puede reflejar los sesgos demográficos, dialectales y de estilo de dicho corpus (posible sobrerrepresentación de ciertas variedades o registros).
- Riesgo de alucinación: como todo sistema ASR, puede producir transcripciones incorrectas o inventar palabras en segmentos con ruido, acentos no representados o audio de baja calidad.
- Limitaciones de idioma: el modelo está especializado exclusivamente en islandés; su rendimiento en otras lenguas no está documentado y probablemente sea deficiente.
- Limitaciones de contexto: no se documenta la longitud máxima de audio procesable; wav2vec2 suele procesar ventanas de audio de duración limitada, lo que puede requerir segmentación previa.
- Restricciones de licencia: CC-BY-SA-4.0 permite uso comercial con atribución y obliga a compartir las obras derivadas bajo la misma licencia (copyleft). Esto puede ser restrictivo para productos propietarios.
- Caveat para producción: el modelo tiene solo 36 descargas y 0 likes, lo que sugiere poca validación comunitaria; se recomienda evaluar el WER en el dominio objetivo antes de desplegarlo.
- El artículo asociado está pendiente de revisión, por lo que los resultados de rendimiento no han sido validados por pares.
- El tamaño del repositorio (16,5 GB) es desproporcionado para un modelo de 94M parámetros, lo que podría indicar la presencia de múltiples checkpoints o artefactos de entrenamiento; conviene revisar los archivos antes de la descarga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/palli23/wav2vec2-base-samromur-100h
- Glóð (financiador): https://glod.ai
- Corpus Samrómur (referencia del dataset): no disponible en la información proporcionada
- Artículo "Scaling Smaller ASR Models Against Multilingual ASR Giants for Low-Resource Languages: A Comprehensive Evaluation for Icelandic" (pendiente de revisión para ICASSP 2027): no disponible enlace directo en la información proporcionada
- HUMI Laboratory, Universidad de Reikiavik: no disponible enlace directo en la información proporcionada
