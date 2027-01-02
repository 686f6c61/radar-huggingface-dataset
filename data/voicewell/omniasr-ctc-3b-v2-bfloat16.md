# voicewell/omniasr-ctc-3b-v2-bfloat16

## Resumen

`voicewell/omniasr-ctc-3b-v2-bfloat16` es una versión en precisión bfloat16 del modelo de reconocimiento automático del habla (ASR) `hf-audio/omniasr-ctc-3b-v2`, republicada por el usuario `voicewell` en Hugging Face. Emplea la arquitectura `omniasr_ctc` y está orientado a la transcripción multilingüe de voz a texto en más de mil quinientos códigos de idioma ISO 639-3, lo que lo convierte en una herramienta poco habitual para lenguas con pocos recursos.

El modelo resuelve el problema de la transcripción automática de audio en un contexto masivamente multilingüe: en lugar de especializarse en un puñado de idiomas mayoritarios, cubre un espectro amplísimo de lenguas, incluidas muchas de África, Asia y Oceanía. Con 3.081.398.832 parámetros totales (aproximadamente 3,1 mil millones) y pesos en formato safetensors, se posiciona como un modelo de tamaño medio-grande para ASR, adecuado para despliegue en servidores con GPU dedicada.

Es relevante ahora porque demuestra que es viable entrenar y publicar modelos ASR abiertos con cobertura lingüística global bajo licencia Apache 2.0, lo que facilita su integración en productos y en investigación lingüística sin restricciones comerciales. Además, la disponibilidad en bfloat16 reduce el peso del repositorio a 6,2 GB, facilitando su carga en GPUs con memoria de precisión mixta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | omniasr_ctc (familia OmniASR / Omnilingual ASR) |
| Parametros totales | 3.081.398.832 (aproximadamente 3,08 mil millones) |
| Parametros activos | no disponible (no es un modelo MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en bfloat16) |
| Idiomas soportados | más de 1500 códigos ISO 639-3, incluidos `eng`, `spa`, `fra`, `deu`, `por`, `ara`, `hin`, `cmn`, `swh`, `yor`, `amh`, `hau` y muchos más |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (precisión bfloat16) |

## Arquitectura y entrenamiento

La arquitectura declarada en los metadatos es `omniasr_ctc`, correspondiente a la familia Omnilingual ASR desarrollada en el proyecto `hf-audio/omniasr-ctc-3b-v2`. El sufijo `ctc` indica que el modelo utiliza una cabeza de Connectionist Temporal Classification para alinear secuencias de audio y texto sin necesidad de segmentación previa, lo que simplifica el entrenamiento con datos no alineados a nivel de fotograma. El tamaño de 3,08 mil millones de parámetros corresponde a un transformer codificador de audio de escala media, con pesos almacenados en bfloat16 en este repositorio concreto.

Los datos de entrenamiento provienen, según los metadatos del repositorio, del corpus `facebook/omnilingual-asr-corpus`, asociado al artículo arXiv 2511.09690. No se dispone en la información proporcionada de detalles sobre el número exacto de horas de audio, la composición por idioma, la proporción de datos sintéticos ni la existencia de etapas de ajuste fino con RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas más allá del uso de una cabeza CTC sobre una arquitectura de tipo transformer para ASR multilingüe.

## Capacidades

- Reconocimiento automático del habla (ASR) en más de 1500 códigos de idioma ISO 639-3, lo que incluye tanto lenguas mayoritarias como lenguas de bajos recursos.
- Transcripción de audio a texto con alineación temporal implícita mediante la cabeza CTC.
- Procesamiento de audio de diversa duración, sujeto a los límites de entrada del modelo (no documentados en la información disponible).
- Capacidad multilingüe global sin necesidad de indicar explícitamente el idioma en muchos casos, aunque no se especifica en la información disponible si el modelo realiza identificación automática de idioma.
- No dispone de capacidades de generación de texto libre, razonamiento, código, visión ni tool calling: es un modelo especializado exclusivamente en ASR.

## Casos de uso

- **Transcripción de archivos de audio históricos en lenguas minoritarias**: el modelo cubre más de 1500 códigos de idioma, lo que permite transcribir grabaciones de campo en lenguas africanas, asiáticas u oceánicas que no tienen modelos ASR dedicados, facilitando proyectos de documentación lingüística.
- **Subtitulado y accesibilidad para medios multilingües**: una plataforma de vídeo puede enviar el audio de cada pieza a este modelo para generar subtítulos en el idioma detectado del audio, aprovechando la cobertura amplia de idiomas y la licencia Apache 2.0 para uso comercial.
- **Transcripción de atención al cliente en centros multilingües**: un contact center con llamadas en decenas de idiomas puede desplegar el modelo en un servidor con GPU para generar transcripciones que alimenten sistemas de análisis de sentimiento o búsqueda, evitando contratar modelos específicos por idioma.
- **Investigación en lingüística computacional comparada**: investigadores que necesitan transcripciones homogéneas de un corpus multilingüe pueden usar el mismo modelo para todos los idiomas, reduciendo el sesgo metodológico que introduce usar modelos distintos por lengua.
- **Preprocesado de datos para entrenamiento de modelos de voz**: el modelo puede generar transcripciones pseudo-etiquetadas sobre audio no anotado en lenguas de bajos recursos, sirviendo como paso previo para entrenar modelos TTS o ASR más pequeños y especializados.
- **Sistemas de búsqueda por voz en archivos de audio**: una organización con un archivo de grabaciones multilingües (por ejemplo, entrevistas o reuniones) puede transcribir todo el fondo con este modelo y después indexar el texto para búsqueda por palabras clave, aprovechando la cobertura idiomática amplia.
- **Monitorización de medios de comunicación en múltiples países**: un servicio de seguimiento de medios puede transcribir emisiones de radio y televisión en distintos idiomas con un único modelo, simplificando la infraestructura de despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: con 3,08 mil millones de parámetros en bfloat16, se requieren aproximadamente 6,2 GB solo para los pesos; con estados intermedios, buffers de atención y audio de entrada, se recomienda al menos 10-12 GB de VRAM para inferencia en bfloat16.
- **GPU recomendadas**: NVIDIA A100 (40 o 80 GB), H100, L40S o A10G para despliegue en servidores; en el ámbito profesional, cualquier GPU con al menos 12-16 GB de VRAM.
- **¿Cabe en GPU de consumo?**: sí, en GPUs como RTX 3090 (24 GB), RTX 4090 (24 GB) o RTX 4080 (16 GB) en bfloat16 o float16; en GPUs con 8-12 GB sería necesario recurrir a cuantización a int8 o int4, no documentada en este repositorio.
- **Opciones de despliegue**: el modelo se carga con la librería `transformers` mediante la tarea `automatic-speech-recognition`. No se documenta soporte específico para vLLM, llama.cpp, Ollama o TGI en la información disponible, aunque al ser un modelo de `transformers` podría integrarse en servidores de inferencia compatibles con esta librería.
- **Latencia y throughput estimados**: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / cobertura | Licencia | Disponibilidad |
|---|---|---|---|---|
| voicewell/omniasr-ctc-3b-v2-bfloat16 | 3,08 mil millones | más de 1500 códigos ISO 639-3; longitud de contexto no disponible | apache-2.0 | Hugging Face, tarea ASR |
| hf-audio/omniasr-ctc-3b-v2 (modelo base) | 3,08 mil millones (según el repositorio derivado) | misma cobertura lingüística; longitud de contexto no disponible | no especificada en la información disponible | Hugging Face, tarea ASR |
| whisper-large-v3 (referencia de la categoría) | aproximadamente 1,55 mil millones | alrededor de 99 idiomas; contexto de 30 segundos por ventana | MIT / Apache 2.0 según versión | Hugging Face, ampliamente desplegado |
| MMS (Meta) | entre 300 millones y 1 mil millones según variante | más de 1100 idiomas | CC-BY-NC 4.0 (uso no comercial) | Hugging Face |

La comparativa con Whisper y MMS se ofrece como referencia de la categoría; los datos de esos modelos no provienen de la información proporcionada para esta ficha y deben verificarse en sus respectivas páginas antes de usarse en decisiones de producción.

## Limitaciones y advertencias

- **Repositorio derivado sin métricas propias**: `voicewell/omniasr-ctc-3b-v2-bfloat16` es una republicación en bfloat16 del modelo `hf-audio/omniasr-ctc-3b-v2`; no se han publicado evaluaciones específicas de esta versión cuantizada/converida, por lo que el rendimiento puede diferir ligeramente respecto al original.
- **Sesgos y calidad desigual por idioma**: al cubrir más de 1500 idiomas, es esperable que el rendimiento varíe mucho entre lenguas mayoritarias y lenguas con pocos datos de entrenamiento; no se documentan tasas de error por idioma en la información disponible.
- **Riesgo de alucinación en ASR**: como todo modelo CTC, puede producir transcripciones incorrectas en audio con ruido, acentos fuertes o solapamiento de hablantes; no se documentan mecanismos de detección de confianza.
- **Contexto y duración de audio**: la longitud máxima de audio procesable no está documentada; los audios largos probablemente deban segmentarse antes de la inferencia.
- **Licencia**: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; sin embargo, conviene verificar la licencia del modelo base `hf-audio/omniasr-ctc-3b-v2` y del corpus `facebook/omnilingual-asr-corpus` para confirmar que no imponen restricciones adicionales.
- **Despliegue**: no se documenta soporte nativo para motores de inferencia de alto rendimiento como vLLM o TGI; el despliegue en producción requerirá validar la integración con `transformers` o adaptar el modelo a otros motores.
- **Fecha y autoría**: el repositorio fue creado en 2027-01-02 por el usuario `voicewell`, sin documentación adicional en la model card sobre el proceso de conversión a bfloat16.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/voicewell/omniasr-ctc-3b-v2-bfloat16
- Modelo base: https://huggingface.co/hf-audio/omniasr-ctc-3b-v2
- Corpus de entrenamiento: https://huggingface.co/datasets/facebook/omnilingual-asr-corpus
- Artículo asociado: https://arxiv.org/abs/2511.09690
