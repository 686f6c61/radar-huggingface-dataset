# rootonchair/cohere-transcribe-2.0-nano

## Resumen

Cohere Transcribe 2.0 nano es un modelo de reconocimiento automático del habla (ASR) en modo offline, es decir, transcribe la locución completa de una vez en lugar de hacerlo de forma streaming. Lo desarrolla Cohere Labs y esta ficha corresponde a una conversión a GGUF publicada por el usuario rootonchair a partir del checkpoint original `CohereLabs/cohere-transcribe-2.0-nano`.

El modelo combina un encoder conformer de 24 capas y 768 dimensiones con un decoder Transformer de 4 capas y 1024 dimensiones, sumando 442,5 millones de parámetros. Acepta entradas de audio de 16 kHz representadas como 128 bins log-mel de hasta 35 segundos y genera tokens BPE de un vocabulario de 16384 entradas, con puntuación incluida.

Su relevancia práctica está en que ofrece transcripción multilingüe (14 idiomas, incluido el español) con un tamaño reducido y licencia Apache-2.0, lo que facilita su despliegue en entornos con recursos limitados. La conversión a GGUF añade formatos Q8_0 y bf16 para integrarlo en pipelines propios, aunque con la advertencia de que estos ficheros no son compatibles con llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder conformer (24 capas, 768 de ancho) + decoder Transformer (4 capas, 1024 de ancho) |
| Parametros totales | 442.536.960 (442,5 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como contexto de texto; la entrada de audio admite hasta 35 s |
| Tipos de cuantizacion | Q8_0 (474 MB) y bfloat16 (885 MB) |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (Q8_0 y bf16); el checkpoint original en safetensors |
| Entrada | 128 bins log-mel, 16 kHz, hasta 35 s |
| Salida | 16384 tokens BPE |
| Decodificacion | Locucion completa de una vez (offline) |

## Arquitectura y entrenamiento

El modelo sigue un esquema encoder-decoder: un encoder conformer de 24 capas con dimensión 768 procesa la representación log-mel del audio (128 bins, 16 kHz) y un decoder Transformer de 4 capas con dimensión 1024 produce la secuencia de tokens BPE. La decodificación es offline, es decir, se procesa la locución entera de una vez, con un límite de 35 segundos de audio por entrada.

La model card de la conversión no detalla el volumen de datos de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; esos datos corresponden al checkpoint original de Cohere Labs y no están disponibles en la información proporcionada. La conversión GGUF conserva los hiperparámetros, el tokenizer y los pesos con los nombres originales de los tensores, y registra el sha256 del `model.safetensors` original en la clave `cohere-transcribe-2.source.sha256`. Se han omitido las cabezas `aux_ctc.*` (por lo que no hay timestamps por palabra), el filterbank y la ventana (que se calculan) y los contadores de entrenamiento.

## Capacidades

- Reconocimiento automático del habla offline (locución completa) en 14 idiomas: árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino.
- Generación de transcripciones con puntuación.
- Procesamiento de audio de hasta 35 segundos por entrada a 16 kHz.
- Tokenizer BPE de 16384 entradas.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documenta modo thinking ni capacidades de visión o audio generativo.
- No se documenta detección de idioma ni timestamps por palabra (las cabezas `aux_ctc.*` se han excluido en esta conversión).

## Casos de uso

- Transcripción de reuniones y llamadas: con entradas de hasta 35 segundos, el modelo puede transcribir fragmentos de audio segmentados previamente por un VAD, generando texto con puntuación en 14 idiomas.
- Subtitulado y archivado de contenido audiovisual: la salida con puntuación y el soporte multilingüe permiten generar transcripciones legibles para vídeos y podcasts, segmentando el audio en bloques de 35 segundos o menos.
- Atención al cliente con grabaciones: permite transcribir llamadas grabadas en español y otros idiomas para su posterior análisis, búsqueda o cumplimiento normativo.
- Pipelines de accesibilidad: conversión de audio a texto para personas con discapacidad auditiva, con un modelo de 442,5 M de parámetros desplegable en hardware modesto.
- Generación de datos de entrenamiento ASR: transcripción de corpus de audio multilingüe para construir datasets etiquetados en 14 idiomas.
- Transcripción en el borde (edge) o en servidores sin GPU: la versión Q8_0 de 474 MB permite ejecutar la inferencia en CPU o en GPUs de gama baja, útil para despliegues con presupuesto de memoria reducido.
- Análisis de encuestas de voz y notas de campo: transcripción de grabaciones cortas en múltiples idiomas para su posterior procesamiento con modelos de lenguaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que la precisión del fichero Q8_0 no se ha medido en un conjunto de test.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB para el fichero Q8_0 (474 MB) y alrededor de 0,9 GB para el bf16 (885 MB), más el overhead de activaciones y del runtime.
- GPU recomendadas: no se especifican en la información disponible; por tamaño, el modelo cabe en cualquier GPU consumer con 2 GB o más de VRAM (por ejemplo, GTX 1650, RTX 3050, RTX 4090) y en GPUs de datacenter como A100 o H100 sin problemas.
- Cabe en GPU consumer: sí, dado su tamaño de 442,5 M de parámetros.
- Opciones de despliegue: los ficheros GGUF no cargan en llama.cpp (arquitectura `cohere-transcribe-2` con claves propias y encoder y decoder en un mismo fichero). No se documentan otras opciones de despliegue en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de benchmarks ni de otros modelos comparables en la información disponible. A modo orientativo, el modelo se sitúa en la categoría de ASR multilingüe de tamaño pequeño (442,5 M de parámetros), pero no se dispone de cifras de rendimiento para compararlo con alternativas como Whisper small/medium u otros modelos ASR de Cohere.

| Modelo | Parametros | Contexto/entrada | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 nano (esta ficha) | 442,5 M | Audio hasta 35 s | 14 | Apache-2.0 | GGUF (Q8_0, bf16) |
| Alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Los ficheros GGUF no son compatibles con llama.cpp: usan la arquitectura `cohere-transcribe-2` con claves propias y encoder y decoder en un mismo fichero.
- La precisión del fichero Q8_0 no se ha medido en un conjunto de test, por lo que su calidad respecto al checkpoint original no está verificada.
- No se generan timestamps por palabra, ya que las cabezas `aux_ctc.*` se han excluido en la conversión.
- Límite de 35 segundos de audio por entrada: audios más largos deben segmentarse previamente.
- Es un modelo offline (whole-utterance), no apto para transcripción en streaming de baja latencia.
- No se documentan sesgos conocidos ni tasas de alucinación en la información disponible.
- Restricciones de licencia: Apache-2.0, permite uso comercial con las obligaciones de atribución y aviso de licencia correspondientes.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 24 de diciembre de 2026; conviene verificar la integridad y el mantenimiento de la conversión antes de usarla en producción.

## Enlaces

- Hugging Face (conversión GGUF): https://huggingface.co/rootonchair/cohere-transcribe-2.0-nano
- Checkpoint original: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
