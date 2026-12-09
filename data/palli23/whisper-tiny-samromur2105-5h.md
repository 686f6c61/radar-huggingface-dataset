# palli23/whisper-tiny-samromur2105-5h

## Resumen

whisper-tiny-samromur2105-5h es un ajuste fino del modelo de reconocimiento automático del habla Whisper Tiny (39 millones de parámetros) desarrollado por Páll Rúnarsson en el HUMI Laboratory (Language and Voice Laboratory) de la Universidad de Reikiavik. El modelo está especializado en islandés y se ha entrenado sobre un subconjunto anidado de 5 horas del corpus Samrómur 21.05, un conjunto de datos de habla islandesa creado mediante crowdsourcing.

El modelo forma parte de un conjunto de checkpoints de escalado construidos para el artículo «Scaling Smaller ASR Models Against Multilingual ASR Giants for Low-Resource Languages: A Comprehensive Evaluation for Icelandic», actualmente en revisión para ICASSP 2027. El objetivo del trabajo es evaluar hasta qué punto modelos ASR pequeños y especializados pueden competir con modelos multilingües de gran tamaño en lenguas con pocos recursos, como el islandés.

Se trata, por tanto, de un modelo de nicho orientado a investigación: no es un modelo de propósito general ni un asistente conversacional, sino un componente ASR ligero pensado para experimentación sobre eficiencia de datos y escalado en entornos de bajos recursos. Su relevancia radica en que permite estudiar la curva de rendimiento frente al volumen de datos de entrenamiento con un coste computacional mínimo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder) |
| Parámetros totales | 37.760.640 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (Whisper Tiny usa ventanas de audio de 30 s) |
| Tipos de cuantización | no disponible en la información proporcionada; compatible con cuantización estándar de Whisper (int8, fp16) por el formato de pesos |
| Idiomas soportados | islandés (is) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la de Whisper Tiny, un transformer encoder-decoder con atención estándar y procesamiento de audio en ventanas de 30 segundos convertidas a espectrogramas log-Mel. El modelo parte de los pesos preentrenados de Whisper Tiny y se ajusta de forma supervisada sobre un subconjunto de 5 horas del corpus Samrómur 21.05, un pool de datos de habla islandesa independientemente entrenado y utilizado para experimentos de escalado.

La model card no detalla la composición exacta del subconjunto, el número de tokens de audio procesados, ni si se aplicaron técnicas de aumento de datos, regularización o ajuste de hiperparámetros específicos. Tampoco se indica si hubo etapas de destilación, decodificación especulativa u otras innovaciones técnicas. El modelo se presenta como un checkpoint intermedio dentro de una serie de experimentos de escalado, y los resultados de WER y CER se remiten al artículo en revisión.

## Capacidades

- Reconocimiento automático del habla (ASR) en islandés, transcribiendo audio a texto.
- Transcripción de segmentos de audio de hasta 30 segundos por ventana, según la arquitectura Whisper.
- Capacidad multilingüe limitada al islandés; no se ha entrenado para otros idiomas.
- No dispone de soporte documentado de tool calling ni de function calling.
- No está diseñado para razonamiento multi-paso, agentes ni generación de texto libre.
- No incluye modo de razonamiento explícito ni capacidades de visión o audio más allá del ASR.
- No se documentan capacidades de traducción, diarización de hablantes ni detección de idioma.

## Casos de uso

- Transcripción de audio en islandés para investigación lingüística: el modelo permite generar transcripciones automáticas de grabaciones en islandés con un coste computacional muy bajo, útil para anotación asistida de corpus.
- Evaluación de eficiencia de datos en ASR: al ser un checkpoint de 5 horas dentro de una serie de escalado, sirve para comparar curvas de WER frente al tamaño del conjunto de entrenamiento en experimentos controlados.
- Prototipado rápido de aplicaciones de voz en islandés: su tamaño reducido (0,2 GB de repo) permite desplegarlo en entornos con recursos limitados para validar pipelines de ASR antes de pasar a modelos mayores.
- Benchmarking de modelos pequeños frente a gigantes multilingües: se puede usar como línea base en comparativas de rendimiento entre Whisper Tiny ajustado y modelos multilingües de mayor tamaño para islandés.
- Subtitulado automático de contenido audiovisual en islandés: adecuado para material con vocabulario acotado y calidad de audio aceptable, con revisión humana posterior.
- Docencia y experimentación académica: su licencia abierta y su reducido tamaño lo hacen apto para prácticas de ajuste fino y evaluación de ASR en cursos universitarios.
- Integración en dispositivos de borde: con 37,7 millones de parámetros, es viable ejecutarlo en CPU o en GPUs de gama baja para tareas de transcripción en tiempo casi real, aunque la latencia exacta no está documentada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite explícitamente al artículo en revisión para ICASSP 2027 para consultar los resultados de WER y CER.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (37,7 M de parámetros, aproximadamente 150 MB de pesos); en fp16 alrededor de 75 MB, más memoria para activaciones y buffers de audio.
- GPU recomendadas: cualquier GPU moderna es suficiente; no se requiere A100 ni H100. Una RTX 4090 o incluso una GPU integrada puede ejecutar el modelo sin problemas.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer con al menos 1-2 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: transformers (pipeline de ASR), faster-whisper, whisper.cpp, Ollama (si se convierte a GGUF), vLLM con soporte de Whisper y TGI con backend compatible.
- Latencia y throughput estimados: no disponibles en la información proporcionada; dependerá del hardware y del backend. En CPU moderna se espera un rendimiento en tiempo real o superior para audio de 30 segundos, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-tiny-samromur2105-5h | 37,7 M | ventana de 30 s | islandés | CC-BY-SA-4.0 | Hugging Face |
| Whisper Tiny original (OpenAI) | 39 M | ventana de 30 s | multilingüe (99 idiomas) | MIT | Hugging Face |
| Whisper Small (OpenAI) | 244 M | ventana de 30 s | multilingüe | MIT | Hugging Face |
| Wav2Vec2-base (ajustado a islandés) | 95 M | no disponible | islandés | variable según checkpoint | Hugging Face |

No se dispone de datos de rendimiento comparativo (WER/CER) en la información proporcionada para establecer una comparación cuantitativa con estos modelos. La comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- El modelo solo está entrenado para islandés; su uso en otros idiomas producirá transcripciones incorrectas o alucinaciones.
- El ajuste fino sobre solo 5 horas de datos implica un riesgo elevado de sobreajuste y de degradación ante dominios, acentos o condiciones acústicas no representadas en el corpus Samrómur.
- Riesgo de alucinación en pasajes de audio con ruido, silencios largos o habla solapada, comportamiento conocido en la familia Whisper.
- La licencia CC-BY-SA-4.0 exige atribución y compartir bajo la misma licencia las obras derivadas, lo que puede ser restrictivo para uso comercial propietario.
- No hay información publicada sobre sesgos demográficos, de género o de acento en el corpus de entrenamiento.
- La model card no documenta el pipeline de inferencia ni los parámetros de decodificación recomendados, lo que dificulta la reproducibilidad.
- Los resultados de WER y CER no están disponibles en la información proporcionada; no debe asumirse un rendimiento concreto sin consultar el artículo.
- El modelo tiene 38 descargas y 0 likes, lo que sugiere escasa validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/palli23/whisper-tiny-samromur2105-5h
- Glóð (financiador): https://glod.ai
- Whisper Tiny original de OpenAI: https://huggingface.co/openai/whisper-tiny
- Repositorio de Whisper de OpenAI: https://github.com/openai/whisper
- faster-whisper: https://github.com/SYSTRAN/faster-whisper
- whisper.cpp: https://github.com/ggerganov/whisper.cpp
