# voxor-ai/qnn-encoders

## Resumen

`voxor-ai/qnn-encoders` es una coleccion de binarios de contexto QNN (Qualcomm AI Engine Direct 2.50, backend HTP) que empaquetan los codificadores de audio de cinco familias de modelos de reconocimiento automatico del habla (ASR): Qwen3-ASR 0.6B, Qwen3-ASR 1.7B, Whisper small, Whisper large-v3-turbo, Cohere Transcribe Arabic, Cohere Transcribe 2.0 nano y Cohere Transcribe 2.0. El objetivo es ejecutar la parte de codificacion de audio de estos modelos directamente sobre la NPU Hexagon de los Snapdragon, en lugar de en CPU o GPU, lo que permite transcripcion en dispositivo con menor consumo y latencia.

Los binarios estan compilados por arquitectura Hexagon: v69 (Snapdragon 8 Gen 1), v73 (8 Gen 2 y 7 Gen 4), v75 (8 Gen 3), v79 (8 Elite) y v81 (8 Elite Gen 5). Cada uno contiene un grafo con una ventana fija (30 s en la mayoria de casos, 35 s en Cohere Transcribe 2.0), con entradas y salidas en float32 o cuantizadas segun declare el propio binario. No son modelos completos: solo cubren el encoder, por lo que el decodificador debe ejecutarse aparte.

El repositorio ocupa 53,7 GB y los ficheros de mas de 1 MB estan comprimidos con zstd (extension `.zst`). Es relevante ahora porque permite desplegar ASR de ultima generacion (Qwen3-ASR, Whisper large-v3-turbo, Cohere Transcribe 2.0) en moviles y dispositivos embebidos con NPU Hexagon, un nicho con poca oferta de binarios precompilados listos para usar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoders de audio transformer (Whisper, Qwen3-ASR, Cohere Transcribe) compilados como grafos QNN para Hexagon HTP |
| Parametros totales | No disponible (solo se distribuye el encoder; no se indica recuento de parametros de los binarios) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana fija de audio: 30 s en Qwen3-ASR 0.6B/1.7B, Whisper small, Whisper large-v3-turbo y Cohere Transcribe Arabic; 35 s en Cohere Transcribe 2.0 nano y Cohere Transcribe 2.0 |
| Tipos de cuantizacion | fp16 (pesos y activaciones en 16 bits) y w8a16 (pesos de 8 bits calibrados, activaciones de 16 bits) |
| Idiomas soportados | No disponible de forma explicita; la evaluacion cubre en, de, ar, hi y 14 idiomas en Cohere Transcribe 2.0 nano |
| Licencia | Per-model, con licencia propia por directorio (Apache 2.0 en Qwen3-ASR, Whisper small, Whisper large-v3-turbo, Cohere Transcribe Arabic y Cohere Transcribe 2.0 nano; el resto segun LICENSE del directorio) |
| Formato de pesos | Binarios QNN `.bin` (`encoder.bin` o `chunk00.bin`-`chunk05.bin`), comprimidos con zstd (`.zst`) |

Detalle por modelo incluido:

| Modelo | Directorio | Variantes Hexagon | Entrada | Salida |
|---|---|---|---|---|
| Qwen3-ASR 0.6B | `qwen3-asr-0.6b/` | v69, v73, v75, v79, v81 en fp16; v73 en w8a16 | `mel` [1, 128, 3000], `length` [1] int32 | [1, 390, 1024] |
| Qwen3-ASR 1.7B | `qwen3-asr-1.7b/` | v69, v73, v75, v79, v81 en fp16 | `mel` [1, 128, 3000], `length` [1] int32 | [1, 390, 2048] |
| Whisper small | `whisper-small/` | v69, v73, v75, v79, v81 en fp16; v73 en w8a16 | `mel` [1, 80, 3000] | [1, 1500, 768] |
| Whisper large-v3-turbo | `whisper-large-v3-turbo/` | v75, v79, v81 en fp16 | `mel` [1, 128, 3000] | [1, 1500, 1280] |
| Cohere Transcribe Arabic | `cohere-transcribe-arabic/` | v73, v75, v79, v81 en w8a16 | `mel` [1, 128, 3000], `length` [1] int32 por chunk | [1, 375, 1280] y [1, 375, 1024] |
| Cohere Transcribe 2.0 nano | `cohere-transcribe-2-nano/` | v69, v73, v75, v79, v81 en fp16 | `mel` [1, 128, 3500], `length` [1] int32 | [1, 438, 1024] |
| Cohere Transcribe 2.0 | `cohere-transcribe-2/` | v69, v73, v75, v79, v81 en fp16 | `mel` [1, 128, 3500], `length` [1] int32 por chunk | [1, 438, 1280] |

## Arquitectura y entrenamiento

Este repositorio no entrena modelos: convierte y compila los codificadores de audio ya entrenados por terceros a grafos ejecutables sobre la NPU Hexagon mediante Qualcomm AI Engine Direct 2.50 con el backend HTP. Cada grafo implementa un encoder de audio de tipo transformer con ventana fija de log-mel (30 s o 35 s) y produce una secuencia de estados ocultos que alimenta al decodificador correspondiente del modelo original, que no forma parte del paquete.

Los modelos con encoders divididos en varios grafos (Cohere Transcribe Arabic en tres chunks, Cohere Transcribe 2.0 en seis chunks de ocho bloques de unos 680 MB cada uno) incluyen mascaras explicitas (`key_mask` y `pad_mask`) y una formula de filas validas basada en `length`, lo que indica que la particion responde a limites de memoria de la NPU por generacion de Hexagon. Whisper large-v3-turbo solo dispone de variantes para v75, v79 y v81 porque el grafo excede la memoria de NPU disponible en v69 y v73. Las variantes fp16 se destinan a HTP que computan en fp16 (serie 8), y las w8a16 a generaciones sin fp16 nativo.

## Capacidades

- Codificacion de audio log-mel para ASR en ventanas de 30 s (o 35 s en Cohere Transcribe 2.0).
- Compatibilidad con las familias Qwen3-ASR 0.6B y 1.7B, Whisper small, Whisper large-v3-turbo, Cohere Transcribe Arabic, Cohere Transcribe 2.0 nano y Cohere Transcribe 2.0.
- Ejecucion sobre la NPU Hexagon (backend HTP) de Snapdragon 8 Gen 1 a 8 Elite Gen 5.
- Variantes cuantizadas w8a16 calibradas para generaciones sin soporte fp16.
- No incluye decodificador ni tokenizador: la generacion de transcripciones requiere el modelo original del que procede el encoder.
- No se declaran capacidades de tool calling, agentes, vision ni audio-a-audio en la informacion disponible.

## Casos de uso

- Transcripcion en dispositivo en moviles Snapdragon: el encoder se ejecuta en la NPU Hexagon y el decodificador (Qwen3-ASR, Whisper o Cohere Transcribe) en CPU o GPU, reduciendo consumo y latencia frente a ejecutar todo el modelo en CPU.
- Aplicaciones de notas de voz y dictado offline: Whisper small o Qwen3-ASR 0.6B en fp16 caben en las generaciones v69-v81 y procesan ventanas de 30 s, adecuado para dictado sin conexion.
- Transcripcion de reuniones por tramos: el encoder Whisper large-v3-turbo o Cohere Transcribe 2.0 procesa ventanas de 30-35 s, de modo que un pipeline por segmentos cubre grabaciones largas sin requerir contexto de audio mayor.
- Atencion al cliente con ASR embebido en kioscos o dispositivos IoT con Snapdragon: Qwen3-ASR 0.6B en w8a16 (v73) reduce el ancho de banda de memoria cuando la NPU no soporta fp16.
- Subtitulado de video en tiempo casi real: Cohere Transcribe 2.0 nano con ventana de 35 s y salida de 438 filas permite segmentos mas largos y reduce el numero de cortes.
- Procesamiento de audio en arabe: Cohere Transcribe Arabic en w8a16 para v73, v75, v79 y v81, con un WER en FLEURS Arabic de 4,20 % frente a 4,02 % del encoder sin convertir.
- Validacion de pipelines en PC de desarrollo: aunque no hay variantes x86, los binarios permiten preparar y empaquetar el flujo ASR antes de compilar sobre silicio objetivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible en formato MMLU, HumanEval, GSM8K ni similares. La model card si reporta metricas de fidelidad y WER/CER frente al encoder original:

| Modelo y variante | Metrica | Resultado |
|---|---|---|
| Qwen3-ASR 0.6B fp16 | Similitud coseno frente a encoder PyTorch fp32 | 0,9994 media, 0,9885 minima |
| Qwen3-ASR 0.6B fp16 | FLEURS (en, de, ar, hi; 240 clips) | -0,37 a +0,39 puntos WER/CER frente al encoder sin convertir |
| Qwen3-ASR 0.6B w8a16 | FLEURS (en, de, ar, hi; 240 clips) | -0,46 a +0,92 puntos WER/CER |
| Qwen3-ASR 1.7B fp16 | FLEURS (en, de, ar, hi; 240 clips) | -0,27 a +0,33 puntos WER/CER (58/60 clips en ingles identicos) |
| Whisper small fp16 | FLEURS (en, de; 120 clips) | +0,07 a +0,38 puntos WER |
| Whisper small w8a16 | FLEURS (en, de; 120 clips) | +0,30 a +0,36 puntos WER |
| Whisper large-v3-turbo fp16 | FLEURS (en, de; 120 clips) | -0,14 a +0,00 puntos WER (58/60 y 57/60 clips identicos) |
| Cohere Transcribe Arabic w8a16 | FLEURS Arabic (60 clips) | 4,20 % WER frente a 4,02 % del encoder sin convertir |
| Cohere Transcribe 2.0 nano fp16 | Similitud coseno frente a encoder fp32 | 0,998 mean (v69, v73, v75) y 0,999 mean (v79, v81), 33 clips en 14 idiomas |
| Cohere Transcribe 2.0 nano v75 fp16 | FLEURS (150 en_us + 150 de_de) | 4,20 % / 3,75 % WER, identico al encoder fp32 (296/300 transcripciones identicas) |

## Requisitos de hardware

- Hardware objetivo: NPU Hexagon integrada en Snapdragon 8 Gen 1 (v69), 8 Gen 2 y 7 Gen 4 (v73), 8 Gen 3 (v75), 8 Elite (v79) y 8 Elite Gen 5 (v81).
- VRAM de GPU no aplica: los binarios se ejecutan en la NPU, no en GPU discreta.
- Memoria de NPU: no se publica el consumo exacto; Whisper large-v3-turbo necesita mas memoria que la disponible en v69 y v73, lo que descarta esas generaciones.
- Tamano en disco: repositorio de 53,7 GB; cada chunk de Cohere Transcribe 2.0 ronda los 680 MB y los ficheros de mas de 1 MB se distribuyen comprimidos en zstd.
- No cabe en GPU consumer ni en CPU: son binarios QNN especificos del backend HTP de Hexagon.
- Opciones de despliegue: Qualcomm AI Engine Direct 2.50 (QNN) con backend HTP; el decodificador debe desplegarse por separado mediante el runtime del modelo original.
- Latencia y throughput: no disponible (no se publican mediciones por generacion de Hexagon).

## Comparativa con modelos similares

| Aspecto | voxor-ai/qnn-encoders | Encoders PyTorch originales (Qwen3-ASR, Whisper, Cohere Transcribe) | Runtimes ASR en CPU (whisper.cpp, ONNX Runtime) |
|---|---|---|---|
| Formato | Binarios QNN HTP (`encoder.bin`, chunks) | Pesos safetensors / PyTorch | GGUF o ONNX |
| Hardware objetivo | NPU Hexagon (v69-v81) | GPU o CPU | CPU, GPU o NPU via EP |
| Modelo completo | No, solo encoder | Si | No, solo encoder en algunos casos |
| Cuantizacion | fp16 y w8a16 calibrada | fp16, fp32, int8 segun toolchain | q4, q5, q8, fp16 |
| Licencia | Per-model por directorio (Apache 2.0 y MIT en varios casos) | Apache 2.0 / MIT segun modelo | Segun modelo y runtime |
| Facilidad de uso | Requiere silicio Snapdragon y QNN 2.50 | Multiplataforma | Multiplataforma |

La comparativa con modelos de la misma categoria no esta disponible en los datos proporcionados, ya que el repositorio no publica resultados frente a otros encoders ASR.

## Limitaciones y advertencias

- Solo se distribuye el encoder: sin el decodificador y tokenizador del modelo original no hay transcripcion.
- Dependencia total de la NPU Hexagon: los binarios no se ejecutan en CPU, GPU ni en generaciones de Snapdragon no listadas.
- Ventana fija de 30 s o 35 s: los audios mas largos deben segmentarse y las condiciones de corte pueden degradar el WER en fronteras.
- Whisper large-v3-turbo no tiene variante para v69 ni v73 por limite de memoria de NPU.
- Las variantes w8a16 degradan ligeramente la fidelidad (hasta +0,92 puntos WER/CER en Qwen3-ASR 0.6B).
- Los binarios estan comprimidos en zstd y deben descomprimirse antes de usar.
- La licencia es per-model y el enlace de licencia apunta a una ruta de otro usuario (`coffeecatai/qnn-encoders`): hay que revisar la LICENSE y NOTICE de cada directorio antes de uso comercial.
- No se declaran sesgos, idiomas soportados de forma explicita ni limites de alucinacion; la evaluacion publicada se limita a un conjunto reducido de idiomas y clips.
- La validacion se realizo contra el encoder sin convertir en el mismo pipeline, no contra un sistema ASR completo, por lo que no hay datos de calidad final de transcripcion extremo a extremo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/voxor-ai/qnn-encoders
- Licencia referenciada por el autor: https://huggingface.co/coffeecatai/qnn-encoders/tree/main
- Qwen3-ASR 0.6B original: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Qwen3-ASR 1.7B original: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Whisper original: https://github.com/openai/whisper
- Cohere Transcribe Arabic: https://huggingface.co/CohereLabs/cohere-transcribe-arabic-07-2026
- Cohere Transcribe 2.0 nano: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Cohere Transcribe 2.0: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
