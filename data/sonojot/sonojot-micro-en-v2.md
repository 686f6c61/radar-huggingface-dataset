# SonoJot/sonojot-micro-en-v2

## Resumen

SonoJot Micro EN v2 (`sonojot-micro-en-v2`) es un paquete de reconocimiento automático del habla (ASR) en inglés, ultraligero, publicado por SonoJot. Combina un backbone FastConformer-TDT Micro v3.4 de 69,06 MB (derivado de `nvidia/parakeet-tdt_ctc-110m`) con un formateador Byte-CNN dinámico en INT8 de 2,90 MB (`FHv2-T`) que añade puntuación e inversión de normalización de texto (ITN). El payload total son cinco ficheros binarios y de vocabulario que suman 71,96 MB.

El modelo está pensado para ASR en el borde (edge-asr): se distribuye en ONNX cuantizado a 8 bits y conserva los nombres de fichero exactos que esperan `sherpa-onnx` y `@sonojot/transcribe`, lo que permite desplegarlo en CPU sin recompilar. Su relevancia actual radica en que ofrece transcripción con formato (puntuación y normalización) en un tamaño inferior a 72 MB, con verificación de audio largo hasta 95,0 s (1.188 frames del encoder) y métricas publicadas de rendimiento en CPU.

La información disponible es la de la model card del autor; no se han publicado datos sobre arquitectura interna detallada del formateador, composición del dataset de entrenamiento ni benchmarks estándar comparables (MMLU, etc.), que no aplican a un modelo ASR.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer-TDT (transducer TDT) para el backbone ASR + Byte-CNN dinámico INT8 para el formateador de texto |
| Parametros totales | No disponible (el backbone deriva de un modelo de 110M parámetros; el bundle pesa 71,96 MB en ONNX INT8) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible como ventana de tokens; verificado audio de hasta 95,0 s (1.188 frames del encoder) con `pe_len=1250` |
| Tipos de cuantizacion | INT8 (ONNX); el formateador usa INT8 dinámico |
| Idiomas soportados | Inglés (`en`) |
| Licencia | CC-BY-4.0 (backbone) / Apache-2.0 (formateador FHv2-T) |
| Formato de pesos | ONNX (`encoder.b128_pe1250.int8.onnx`, `decoder.int8.onnx`, `joiner.int8.onnx`, `fhv2_text_dyn_int8.onnx`) + `tokens.txt` |

## Arquitectura y entrenamiento

El componente ASR es un transducer FastConformer-TDT (Token-and-Duration Transducer) de la familia Parakeet, en su variante Micro v3.4 con `pe_len=1250` (posición de embedding ampliada para soportar audio largo). Se distribuye como tres grafos ONNX cuantizados a INT8 (encoder, decoder y joiner) más el vocabulario `tokens.txt`. El segundo componente es `FHv2-T`, un formateador Byte-CNN de vocabulario abierto con cuantización INT8 dinámica que aplica puntuación e ITN sobre la salida del ASR; su licencia es Apache-2.0 y su tamaño 2,90 MB.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo ajuste con RLHF/DPO. La model card indica que el backbone es un modelo derivado de `nvidia/parakeet-tdt_ctc-110m` y que el bundle se verificó con `beam-4` y ORT 1.32.0 sobre un Ryzen 9 9900X. Se recomienda validar todos los ficheros contra `SHA256SUMS` antes de la inferencia.

## Capacidades

- Reconocimiento automático del habla en inglés con salida de texto.
- Puntuación e inversión de normalización de texto (ITN) mediante el formateador `FHv2-T` (números, formatos, etc.).
- Decodificación con `beam-4` (beam search de anchura 4) y decodificación TDT.
- Procesamiento de audio largo: verificado hasta 95,0 s / 1.188 frames del encoder.
- Ejecución en CPU con `sherpa-onnx` y `@sonojot/transcribe`, con nombres de fichero OTA preservados.
- Modo de seguridad del formateador (`style_id=0`, `delete_ids=[0]*L`) para evitar borrados incorrectos.
- No se indica soporte de tool calling, agentes, visión, audio de entrada distinto de voz ni modo de razonamiento.

## Casos de uso

- Transcripción en el dispositivo (edge): el bundle de 71,96 MB cabe en dispositivos con poca memoria y se ejecuta en CPU mediante `sherpa-onnx`, ideal para aplicaciones de escritorio o móviles que requieren ASR sin conexión.
- Subtitulado y notas de voz: el formateador `FHv2-T` añade puntuación e ITN, de modo que la salida es directamente legible sin postprocesado adicional.
- Dictado y entrada de voz en aplicaciones: la integración con `@sonojot/transcribe` y los nombres de fichero OTA permiten sustituir el modelo sin cambiar el pipeline de despliegue.
- Transcripción de audio largo: con `pe_len=1250` y verificación hasta 95,0 s, es adecuado para grabaciones de reuniones o llamadas de duración media-alta en una sola pasada.
- Procesamiento por lotes en servidor CPU: el rendimiento medido en `sherpa-onnx` con 4 hilos (115,45x para 10 s y 122,68x para 60 s, con `VmHWM` de 439,43 MiB) lo hace viable para colas de transcripción en máquinas sin GPU.
- Filtrado de voz y detección de silencio: `HushBench-90` reporta 0,00 w/hr en modo RAW y con E7-Silero, útil en pipelines que deben descartar audio sin habla.
- Reconocimiento de voz en entornos con ruido o habla baja: la pantalla de habla silenciosa (`A0`/`A6`) reporta 11,95 % / 15,11 %, lo que permite usarlo en escenarios de volumen bajo con degradación acotada.

## Benchmarks y rendimiento

Datos publicados en la model card (beam-4, ORT 1.32.0, Ryzen 9 9900X):

| Metrica | Valor |
|---|---|
| `test10` (18.288 utts) OA-7 / Pooled-8 / Fast-5 | 7,220 % / 8,336 % / 7,597 % |
| `Barcode` (120/80 canónico): val400 / test100 | 71,50 % / 87,00 % (+28,0 pp vs Micro v2) |
| Pantalla de habla silenciosa (A0 / A6) | 11,95 % / 15,11 % (-2,36 pp vs Micro v2 en A6) |
| `HushBench-90` (RAW / E7-Silero) | 0,00 / 0,00 w/hr |
| `sherpa-onnx` CPU 4T (beam-4, 10 s / 60 s) y `VmHWM` (+FHv2-T) | 115,45x / 122,68x, 439,43 MiB |
| Seguridad del formateador `FHv2-T` modo C (`style_id=0`, `delete_ids=[0]*L`) | 0,0 borrados erróneos / 1k, 0/0/0 mutaciones protegidas, -0,025 pp de deriva en Meet |
| Verificación de audio largo `pe_len=1250` (95,0 s / 1.188 frames) | PASS (337 palabras, 68,8x RTFx) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que no son aplicables a un modelo ASR.

## Requisitos de hardware

- VRAM estimada: no aplica en el modo CPU; el payload en disco es de 71,96 MB y el pico de memoria residente medido (`VmHWM`) es de 439,43 MiB con `sherpa-onnx` en CPU.
- GPU recomendadas: no se especifican; el modelo está orientado a CPU (`sherpa-onnx`), aunque los grafos ONNX podrían ejecutarse en GPU con un runtime ONNX compatible (no verificado en la información disponible).
- Cabe en GPU de consumo: sí, por tamaño (menos de 72 MB de pesos), aunque no se reportan pruebas en GPU de consumo.
- Opciones de despliegue: `sherpa-onnx` (CPU, 4 hilos probados), `@sonojot/transcribe`; cualquier runtime ONNX compatible con los grafos encoder/decoder/joiner y el formateador.
- Latencia y throughput estimados: 115,45x RTFx para audio de 10 s y 122,68x RTFx para 60 s en CPU con 4 hilos; 68,8x RTFx en la verificación de 95,0 s. No se reportan latencias absolutas en milisegundos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SonoJot Micro EN v2 | Backbone derivado de 110M; bundle 71,96 MB INT8 | Hasta 95,0 s verificados (1.188 frames) | 7,220 % OA-7 en `test10`; 115-123x RTFx en CPU | CC-BY-4.0 / Apache-2.0 | Hugging Face (49 descargas) |
| `nvidia/parakeet-tdt_ctc-110m` (modelo base) | 110M | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha | Hugging Face (referenciado como base) |
| Micro v2 (versión anterior de SonoJot) | No disponible | No disponible | Referencia de mejora: +28,0 pp en Barcode, -2,36 pp en A6 | No disponible | No disponible en esta ficha |

No se dispone de datos suficientes para comparar con otros modelos ASR de la misma categoría (p. ej. Whisper small/tiny) más allá de la referencia al modelo base y a Micro v2.

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües.
- El tamaño del modelo (71,96 MB) implica una capacidad limitada frente a modelos ASR mayores; los errores en `test10` (7,220 % OA-7) y en `Barcode` (71,50 % en val400) son indicativos de esa restricción.
- Riesgo de alucinación en ASR: no se reportan métricas específicas de inserciones en silencio más allá de `HushBench-90` (0,00 w/hr en RAW y E7-Silero).
- El formateador `FHv2-T` tiene licencia Apache-2.0 mientras el backbone es CC-BY-4.0; para uso comercial deben respetarse ambas licencias y la atribución correspondiente.
- El modo de seguridad del formateador (`style_id=0`, `delete_ids=[0]*L`) debe configurarse explícitamente para evitar borrados erróneos; la model card reporta 0,0 borrados erróneos por 1k en ese modo.
- Se recomienda verificar todos los ficheros contra `SHA256SUMS` antes de la inferencia.
- No se dispone de información sobre sesgos conocidos, composición del dataset de entrenamiento ni evaluaciones fuera de los conjuntos reportados.
- La ventana de audio verificada es de 95,0 s; para audios más largos no hay datos de comportamiento en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/SonoJot/sonojot-micro-en-v2
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt_ctc-110m
- No se han encontrado en la información proporcionada otros enlaces a papers, blogs, repositorios o demos.
