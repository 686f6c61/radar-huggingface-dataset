# whisperstream/cohere-transcribe-2-nano-int8

## Resumen

whisperstream/cohere-transcribe-2-nano-int8 es una exportación a ONNX Runtime en cuantización INT8 del modelo de reconocimiento automático del habla CohereLabs/cohere-transcribe-2.0-nano, publicada por el usuario whisperstream para la aplicación de dictado Whisperstream. El modelo original lo desarrolla Cohere Labs y esta variante lo reempaqueta para ejecutarse en CPU con ONNX Runtime, sin necesidad de GPU.

La cuantización aplica bloques de 32 pesos con su propia escala (`MatMulNBits`) sobre las matrices MatMul del encoder y del decoder, lo que reduce el peso del repositorio a 1,9 GB manteniendo una precisión prácticamente idéntica a la versión FP32: en 1.125 de las 1.140 muestras evaluadas el texto normalizado coincide exactamente con el modelo sin cuantizar. Soporta 14 idiomas (árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino) y se distribuye bajo licencia Apache 2.0.

Su relevancia radica en que permite desplegar un ASR multilingüe de calidad en entornos sin GPU (portátiles, servidores modestos, aplicaciones de escritorio) gracias a los grafos ONNX separados por etapa (preprocesador, encoder, decoder y cabezas de alineamiento temporal) y a la decodificación con caché KV explícita.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer para ASR (familia Cohere Transcribe 2.0), exportado a grafos ONNX Runtime; incluye cabezas de alineamiento CTC y de fronteras de palabra |
| Parámetros totales | No disponible (el repositorio pesa 1,9 GB en INT8; el tamaño exacto del modelo base no se indica) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | INT8 con bloques de 32 y escala por bloque (`MatMulNBits`) en encoder y decoder; cabezas de alineamiento en FP32 |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (INT8 para encoder y decoder; FP32 para `alignment_head.onnx` y `preprocessor.onnx`) |

## Arquitectura y entrenamiento

El modelo es un sistema ASR encoder-decoder de la familia Cohere Transcribe 2.0 (versión "nano"), cuya arquitectura interna concreta (número de capas, dimensión, mecanismo de atención exacto) no se detalla en la información disponible. La exportación divide la inferencia en cuatro grafos ONNX: `preprocessor.onnx` convierte una onda mono de 16 kHz en características log-mel de forma `(1, T, 128)`; `encoder.int8.onnx` produce las claves y valores de cross-attention apiladas (`cross_k`, `cross_v`), una máscara aditiva `cross_bias` y los estados `ctc_states`/`boundary_states` que leen las cabezas de alineamiento; `decoder.int8.onnx` ejecuta un paso de decodificación con caché KV de self-attention explícita; y `alignment_head.onnx` calcula las probabilidades de la cabeza CTC sobre tramas de 80 ms y las puntuaciones log-sigmoid de inicio y fin de palabra sobre tramas de 10 ms.

La decodificación se realiza de forma voraz con un prompt específico: `▁ <|startofcontext|> <|startoftranscript|> <|pnc|>`, seguido de `<|clean|>` o `<|verbatim|>`, el token de idioma (por ejemplo `<|en|>`) y decodificación hasta `<|endoftext|>`. Los tiempos de palabra se obtienen forzando el alineamiento de las etiquetas CTC del transcript sobre las tramas de 80 ms y refinando después el inicio y el fin de cada palabra a 10 ms con las puntuaciones de frontera, siguiendo `CohereAsrV2Processor.align_word_timestamps` de transformers. No se dispone de datos sobre el entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO o técnicas de regularización).

## Capacidades

- Reconocimiento automático del habla multilingüe en 14 idiomas (árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino).
- Modos de transcripción `clean` (texto limpio) y `verbatim` (transcripción literal), seleccionables mediante el prompt del decoder.
- Control de puntuación y capitalización mediante el token `<|pnc|>`.
- Marcas de tiempo a nivel de palabra con resolución de 10 ms, gracias a la combinación de la cabeza CTC (tramas de 80 ms) y la cabeza de fronteras de palabra (tramas de 10 ms).
- Ejecución en CPU con ONNX Runtime, sin requerir GPU.
- Compatibilidad con CPU antiguas sin VNNI: en 149 de 152 clips evaluados bajo el emulador Intel SDE el texto fue idéntico al de una CPU más reciente.
- No se menciona soporte de tool calling, agentes, visión, audio de salida ni modo de razonamiento, al tratarse de un modelo específicamente de transcripción.

## Casos de uso

- Aplicaciones de dictado en escritorio: el modelo está pensado para la app Whisperstream y se ejecuta en CPU con ONNX Runtime, por lo que puede integrarse en aplicaciones de escritorio o portátiles sin GPU para transcribir voz a texto en tiempo real o por lotes.
- Transcripción multilingüe de reuniones y llamadas: con 14 idiomas y soporte de marcas de tiempo por palabra a 10 ms, permite generar actas con segmentos temporales precisos para reuniones en inglés, español, alemán, francés, etc.
- Subtitulado y alineamiento de audio: las cabezas de alineamiento (`alignment_head.onnx` y `alignment_tokenizer.json`) permiten obtener inicio y fin de cada palabra, lo que facilita la generación de subtítulos sincronizados.
- Procesamiento por lotes en servidores sin GPU: al ser un export ONNX INT8 de 1,9 GB, se puede desplegar en servidores CPU para transcribir grandes volúmenes de audio (por ejemplo, archivos de atención al cliente) con un coste de infraestructura reducido.
- Transcripción en dispositivos con recursos limitados: la cuantización INT8 en bloques de 32 mantiene la precisión del FP32 (texto idéntico en 1.125 de 1.140 clips), lo que permite usarlo en equipos modestos o en el borde.
- Análisis de grabaciones con pausas y silencios: la versión de diciembre de 2026 corrige la pérdida de precisión en grabaciones con silencio, por lo que es adecuada para dictados que empiezan y terminan con pausas (evaluado con 2 segundos de ruido antes y después del habla).
- Investigación y evaluación de ASR: al estar bajo Apache 2.0 y con grafos separados por etapa, es útil como base para experimentos de cuantización, alineamiento temporal o integración en pipelines propios.

## Benchmarks y rendimiento

Resultados de la model card (tasas de error en %, menor es mejor). "Full precision" es el mismo modelo en FP32 ONNX ejecutado con el mismo código y los mismos clips. FLEURS, 60 clips por idioma:

| Idioma | Full precision | Este modelo | Full precision con ruido | Este modelo con ruido |
|---|---:|---:|---:|---:|
| Árabe | 14,0 | 14,0 | 14,1 | 14,1 |
| Chino * | 7,3 | 7,1 | 9,7 | 9,7 |
| Neerlandés | 7,7 | 7,6 | 7,6 | 7,6 |
| Inglés | 5,1 | 5,1 | 4,9 | 4,9 |
| Francés | 7,9 | 7,9 | 7,2 | 7,2 |
| Alemán | 4,0 | 3,8 | 5,3 | 5,3 |
| Griego | 9,2 | 9,3 | 8,9 | 8,9 |
| Italiano | 3,9 | 3,9 | 4,0 | 4,0 |
| Japonés * | 5,4 | 5,4 | 6,7 | 6,7 |
| Coreano * | 2,5 | 2,5 | 1,9 | 1,9 |
| Polaco | 8,9 | 9,1 | 9,9 | 10,1 |
| Portugués | 4,3 | 4,3 | 3,4 | 3,4 |
| Español | 4,6 | 4,4 | 3,9 | 3,6 |
| Vietnamita | 7,0 | 6,7 | 6,2 | 6,1 |

\* Tasa de error de caracteres; el resto de idiomas usan tasa de error de palabras. Las columnas con ruido usan 25 clips por idioma con 2 segundos de ruido suave antes y después del habla.

Conjuntos en inglés del Open ASR Leaderboard, 60 clips cada uno:

| Conjunto | Full precision | Este modelo |
|---|---:|---:|
| LibriSpeech clean | 2,1 | 2,1 |
| LibriSpeech other | 2,9 | 2,9 |
| AMI | 10,5 | 10,9 |
| Earnings22 | 9,5 | 9,5 |
| VoxPopuli | 6,9 | 6,9 |

En 1.125 de los 1.140 clips de ambas tablas el texto normalizado es idéntico al de la versión FP32. El autor advierte de que son muestras pequeñas para comprobar la cuantización y no son comparables con puntuaciones publicadas de leaderboards. El texto se normalizó con `whisper-normalizer` y la transcripción usó el prompt `<|clean|>`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo está diseñado para ejecutarse en CPU con ONNX Runtime y el repositorio ocupa 1,9 GB en disco (encoder INT8 de unos 537 MB de datos más 956 KB de grafo, decoder INT8 de unos 152 MB, cabeza de alineamiento FP32 de unos 54 MB y preprocesador de 1,2 MB).
- GPU recomendadas: no se especifican; el caso de uso principal es CPU. Al ser grafos ONNX, podría ejecutarse en GPU con los proveedores de ejecución de ONNX Runtime, pero no hay datos de rendimiento.
- ¿Cabe en GPU de consumo? No hay datos de VRAM; por el tamaño en disco (1,9 GB) cabría en cualquier GPU de consumo, pero el autor no documenta esta ruta.
- CPU: funciona en CPU con ONNX Runtime; se ha verificado en CPU antiguas sin VNNI mediante el emulador Intel SDE (149 de 152 clips con texto idéntico a una CPU más reciente).
- Opciones de despliegue: ONNX Runtime (librería declarada `onnxruntime`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la información disponible. Como referencia, el propio modelo base CohereLabs/cohere-transcribe-2.0-nano (FP32) es la alternativa directa: misma arquitectura y misma licencia Apache 2.0, pero sin cuantizar y sin exportación ONNX, por lo que requiere más recursos y no está optimizado para CPU con ONNX Runtime. No hay datos sobre otros modelos comparables (por ejemplo, Whisper) en la información proporcionada.

## Limitaciones y advertencias

- Las evaluaciones de precisión de la cuantización se basan en muestras pequeñas (60 clips por idioma en FLEURS y 60 por conjunto en inglés) y no son comparables con puntuaciones publicadas de leaderboards.
- El modelo base es la versión "nano" de Cohere Transcribe 2.0; no se documentan sesgos conocidos ni tasas de alucinación en la información disponible.
- La versión original de la exportación (commit `80666d48...`) podía perder precisión en algunos idiomas y en grabaciones con silencio; se recomienda usar la actualización de diciembre de 2026 (commit `7f020ff4...`). Se puede verificar comparando el SHA-256 de `encoder.int8.onnx` y `decoder.int8.onnx`.
- El modelo está pensado para transcripción; no soporta tool calling, agentes, visión ni otras capacidades generativas.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de licencia; no se indican restricciones adicionales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una exportación de terceros (whisperstream) sobre el modelo de CohereLabs, no un modelo oficial de Cohere.
- No se dispone de información sobre longitud máxima de audio, latencia en producción ni comportamiento con audio de muy baja calidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/whisperstream/cohere-transcribe-2-nano-int8
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Dataset Open ASR Leaderboard: https://huggingface.co/datasets/hf-audio/open-asr-leaderboard
