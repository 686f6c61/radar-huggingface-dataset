# ShayenCH/sapc2-streaming-asr-verifier-tunned

## Resumen

sapc2-streaming-asr-verifier-tunned es un checkpoint de reconocimiento automático del habla (ASR) creado por el usuario ShayenCH y publicado en Hugging Face el 26 de diciembre de 2026. Se trata de un ajuste fino (fine-tune) del modelo vanshnawander/sapc2-streaming-fastconformer-114m-low-latency, un FastConformer de 114 millones de parámetros orientado a transcripción en streaming con baja latencia, según indican los metadatos del repositorio.

El modelo está empaquetado con la librería NeMo de NVIDIA y el repositorio incluye, además del checkpoint acústico en formato `.nemo`, un flujo de verificación completo basado en Docker que recibe un WAV mono PCM16 a 16 kHz y un JSON con la transcripción de primera pasada (segmentos, marcas temporales por palabra en muestras y puntuaciones de confianza). El sistema devuelve por `stdout` una lista de segmentos revisados con texto y motivo de verificación.

Su relevancia práctica radica en que propone una etapa de verificación posterior al ASR en lugar de un simple decodificador: permite corregir transcripciones de primera pasada usando las propias marcas temporales y confidencias por palabra, algo útil en pipelines de subtitulado o transcripción con requisitos de precisión y de baja latencia. La información pública disponible es escasa: no se documentan idiomas, licencia ni resultados de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (NeMo), explicitado en el nombre del modelo base; detalles completos no disponibles |
| Parametros totales | ~114 M (según el nombre del modelo base) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible; la entrada de audio del flujo de verificación admite hasta 28 segundos por WAV |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible en los metadatos del modelo; el modelo base se publica como CC BY 4.0 |
| Formato de pesos | Checkpoint NeMo (`.nemo`); el repositorio incluye además un entorno Docker y fichero `SHA256SUMS` |

## Arquitectura y entrenamiento

El modelo deriva de vanshnawander/sapc2-streaming-fastconformer-114m-low-latency, un FastConformer de 114 millones de parámetros diseñado para transcripción en streaming con baja latencia. La arquitectura FastConformer combina el bloque Conformer con downsampling por módulos conformes para reducir la secuencia de entrada y soportar inferencia incremental en streaming, lo que explica el sufijo "streaming" y "low-latency" del modelo base.

Este checkpoint concreto corresponde a un ajuste fino orientado a tarea de verificación: además del checkpoint acústico (`.nemo`), el repositorio aporta un flujo Docker que consume transcripciones de primera pasada con marcas temporales por palabra en muestras, puntuaciones de confianza por palabra y, opcionalmente, entradas `prior` con `[word_offset, text]`. La salida es una lista JSON con `text` y `reason`, lo que indica una tarea de detección y corrección de errores sobre la transcripción inicial. No se dispone de información sobre volumen de datos de entrenamiento, composición del dataset, técnicas de alineamiento ni uso de RLHF o DPO.

## Capacidades

- Reconocimiento automático del habla (pipeline `automatic-speech-recognition`) con la librería NeMo.
- Inferencia en streaming con baja latencia, heredada de su modelo base.
- Verificación de transcripciones de primera pasada: procesa segmentos con marcas temporales por palabra (en muestras desde el inicio del audio) y una entrada de confianza por palabra.
- Manejo de entradas `prior` opcionales en formato `[word_offset, text]` para incorporar contexto previo.
- Salida estructurada en JSON por `stdout` con los campos `text` y `reason` por segmento, apta para consumo automatizado en pipelines.
- Procesamiento de WAV mono PCM16 a 16 kHz de hasta 28 segundos por fichero.
- Ejecución reproducible y sin red: el contenedor Docker se ejecuta con `--network none` y verifica integridad con `SHA256SUMS`.
- Soporte de *tool calling*, agentes, visión, audio bidireccional o modo de razonamiento: no disponible o no documentado.

## Casos de uso

- Subtitulado automático con control de calidad: se genera una primera transcripción con marcas temporales por palabra y el verificador revisa cada palabra o segmento y devuelve correcciones con motivo, lo que facilita auditar segmentos dudosos antes de publicar subtítulos.
- Transcripción de reuniones y llamadas: en un pipeline de ASR en dos etapas, la primera pasada produce texto y confidencias, y este verificador corrige nombres propios o términos técnicos mal reconocidos en segmentos de menos de 28 segundos.
- Post-procesado de transcripciones de baja confianza: filtrando por las confidencias por palabra incluidas en `segments.json`, solo se envían al verificador los segmentos con menor puntuación, reduciendo coste de cómputo.
- Archivado de audio legal o periodístico: la salida estructurada con `text` y `reason` por segmento permite dejar trazas de por qué se modificó cada fragmento de transcripción, útil en flujos con requisitos de auditoría.
- Integración en despliegues aislados: el paquete Docker con `--network none` y sin dependencias de red permite ejecutar la verificación en entornos con restricciones de conectividad, como instalaciones locales.
- Sistemas de subtitulado en directo o cuasi-directo: al heredar la naturaleza de streaming y baja latencia del FastConformer base, el modelo puede usarse en segundo plano mientras el decodificador principal emite la transcripción preliminar.
- Evaluación de motores ASR: el verificador sirve como referencia de corrección para medir la calidad de distintos decodificadores sobre el mismo audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no incluye métricas de WER, latencia ni comparativas en la model card, y la información proporcionada no contiene más datos. Tampoco hay throughput ni latencia medidos documentados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 114 millones de parámetros en el modelo base, la inferencia en precisión de 16 bits rondaría aproximadamente 0,2 a 0,5 GB de pesos, a lo que se sumaría el consumo del flujo de verificación (asignación estimada, no publicada por el autor).
- GPU recomendadas: el flujo de verificación está documentado para Linux con GPU NVIDIA y NVIDIA Container Toolkit, sin modelo concreto especificado.
- GPU consumer: por el tamaño del modelo base (114 M de parámetros), es plausible ejecutarlo en GPUs consumer como RTX 3060 o RTX 4090, aunque el autor no lo declara explícitamente.
- Opciones de despliegue: NeMo para el checkpoint `.nemo` y el contenedor Docker incluido en el repositorio (`docker build`, `docker run --gpus 1`). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

La información proporcionada no incluye datos de benchmarks ni de otros modelos de la misma categoría, por lo que la comparativa cuantitativa no está disponible. A título estructural, el propio modelo base actúa como referencia directa:

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ShayenCH/sapc2-streaming-asr-verifier-tunned | ~114 M (según modelo base) | Hasta 28 s por WAV en el flujo de verificación | No disponible | No disponible (base CC BY 4.0) | Hugging Face, librería NeMo |
| vanshnawander/sapc2-streaming-fastconformer-114m-low-latency | ~114 M | No disponible | No disponible | CC BY 4.0 | Hugging Face |

No hay otros modelos comparables identificados en la información disponible.

## Limitaciones y advertencias

- La model card no documenta idiomas soportados, dominio de entrenamiento ni composición del dataset; no es posible asumir cobertura multilingüe.
- No hay licencia declarada en los metadatos del checkpoint ajustado; aunque el modelo base es CC BY 4.0, el autor debe explicitar los términos del modelo derivado para uso comercial.
- El flujo de verificación está restringido a WAV mono PCM16 a 16 kHz de hasta 28 segundos por fichero, lo que obliga a segmentar audios más largos.
- El formato de entrada `segments.json` exige marcas temporales por palabra en muestras y una entrada de confianza por palabra; si el ASR de primera pasada no las proporciona, el verificador no puede usarse según lo documentado.
- El flujo Docker está documentado exclusivamente para Linux con GPU NVIDIA; no hay soporte declarado para macOS, Windows ni aceleradores alternativos.
- No se han publicado evaluaciones de WER ni de precisión de la corrección, por lo que el impacto real sobre la calidad de la transcripción es desconocido.
- Riesgo de alucinación en la corrección: al ser un modelo de verificación, puede introducir cambios no respaldados por el audio; la salida incluye el campo `reason`, que conviene revisar en producción.
- El repositorio tiene 0 likes y 721 descargas en el momento de la consulta; el modelo es muy reciente (creado el 26 de diciembre de 2026) y no ha sido validado de forma independiente.
- Sesgos conocidos: no disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ShayenCH/sapc2-streaming-asr-verifier-tunned
- Modelo base: https://huggingface.co/vanshnawander/sapc2-streaming-fastconformer-114m-low-latency
- Licencia del modelo base (CC BY 4.0): https://creativecommons.org/licenses/by/4.0/
- No se han encontrado en los datos proporcionados otros enlaces a papers, blogs, repositorios o demos.
