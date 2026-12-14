# Rekody/rekody-streaming-en-0.6b-160ms-int8

## Resumen

rekody-streaming-en-0.6b-160ms-int8 es una conversión a ONNX con cuantización int8 del modelo de reconocimiento automático del habla (ASR) en streaming Nemotron Speech Streaming 0.6B de NVIDIA, en su checkpoint de marzo de 2026. La publica Rekody (con conversión atribuida a Tony Kipkemboi), el equipo detrás de la herramienta de dictado por voz local para macOS del mismo nombre, y está empaquetada específicamente para dictado en streaming sobre dispositivo con una latencia de chunk de 160 ms.

El modelo resuelve el problema de la transcripción de voz en tiempo real sin enviar audio a la nube: es un modelo cache-aware, de modo que el encoder arrastra su caché entre chunks y puede emitir texto mientras el usuario habla. Frente al artefacto hermano de 560 ms, este perfil `[70,1]` produce dos frames de encoder por llamada (cada frame son 80 ms), lo que reduce la latencia pero empeora ligeramente la tasa de error de palabra.

La relevancia práctica está en que el artefacto se ejecuta sobre el execution provider de CPU de ONNX Runtime, sin GPU, y en que el perfil de latencia está grabado en el grafo y expuesto en los metadatos del encoder, de forma que los consumidores que lean esos metadatos (por ejemplo `parakeet-rs` >= 0.3.7) se adaptan automáticamente. El repositorio ocupa 0,9 GB y consta de cuatro ficheros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RNN-T (encoder cache-aware de tipo Nemotron/FastConformer + decoder joint), exportado a ONNX |
| Parametros totales | 0,6B (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; streaming cache-aware con chunk de 160 ms (2 frames de encoder de 80 ms) |
| Tipos de cuantizacion | int8 dinamica (QInt8 sobre MatMul y LSTM); tabla de embeddings en fp32 |
| Idiomas soportados | ingles (en) |
| Licencia | PolyForm Shield 1.0.0 para la conversion; NVIDIA Open Model License para los pesos base (se deben cumplir ambas) |
| Formato de pesos | ONNX (`encoder.onnx` int8 de 880 MB, `decoder_joint.onnx` int8 de 11 MB), `tokenizer.model` (SentencePiece) y `config.json` |

## Arquitectura y entrenamiento

El modelo base es un sistema ASR de tipo RNN-T con encoder cache-aware, pensado para streaming: el encoder mantiene una caché que se transporta entre chunks, de modo que cada llamada procesa únicamente audio nuevo. El perfil de contexto derecho de atención R fija cuántos frames de encoder se producen por llamada; en este repositorio R = 1, es decir, 2 frames por chunk (160 ms). El decoder joint es independiente del perfil de latencia del encoder, y de hecho el fichero `decoder_joint.onnx` resultó bit-idéntico al del repositorio de 560 ms, lo que sirve como verificación de que el pipeline reprodujo la conversión anterior.

La conversión se generó con el mismo pipeline que el artefacto de 560 ms, cambiando únicamente `--right-context`: misma revisión fijada del checkpoint, mismo script de exportación de NeMo 2.7.3 y misma llamada `quantize_dynamic` QInt8 de `onnxruntime` 1.23.2 sobre operaciones MatMul y LSTM. La exportación se validó por paridad contra el propio paso de streaming de NeMo sobre las mismas entradas, con una diferencia absoluta máxima de 0,0. La cobertura de cuantización es de 217 `MatMulInteger`, 170 `DynamicQuantizeLinear`, 0 `ConvInteger` y 77 `Conv` en fp32 en el encoder, y 2 `DynamicQuantizeLSTM` y 3 `MatMulInteger` en el decoder. No se documenta en la información disponible el volumen de tokens ni la composición del dataset de entrenamiento original.

## Capacidades

- Transcripción de voz a texto en inglés en modo streaming, emitiendo hipótesis mientras se habla con chunks de 160 ms.
- Procesamiento cache-aware: el encoder mantiene estado entre chunks, sin necesidad de reenviar el audio previo.
- Ejecución en CPU mediante el execution provider de ONNX Runtime, sin requisito de GPU.
- Inferencia totalmente local: el audio no sale de la máquina.
- Carga directa con `onnxruntime` o con el crate `parakeet-rs` (>= 0.3.7 para lectura automática del perfil).
- Perfil de latencia autodescriptivo: los `metadata_props` del encoder exponen `chunk_size_output_frames` = 2 y `pre_encode_cache` = 9, de los que se derivan 25 frames mel por llamada (2560 muestras de audio nuevo a 16 kHz).
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio más allá de ASR ni modo de razonamiento.

## Casos de uso

- Dictado por voz en macOS: es el modelo que hay detrás de Rekody, pensado para transcribir mientras el usuario habla con chunks de 160 ms y sin enviar audio fuera del equipo; encaja por su baja latencia y su ejecución en CPU.
- Aplicaciones de notas de voz en local: integración en apps de escritorio que transcriben grabaciones o dictado en tiempo real manteniendo la privacidad del audio, aprovechando que solo requiere ONNX Runtime.
- Subtitulado en directo de reuniones o clases en inglés: el perfil de 160 ms reduce el retardo percibido respecto al de 560 ms, a costa de una penalización media de +0,60 pp de WER en el conjunto de Open ASR Leaderboard.
- Asistentes de voz con activación por habla: la emisión incremental permite alimentar un pipeline de intenciones o comandos sin esperar al final de la frase.
- Herramientas de accesibilidad: entrada de texto por voz para usuarios con dificultades motoras en entornos sin conexión o con requisitos de confidencialidad.
- Transcripción en dispositivos de borde sin GPU: al correr sobre el EP de CPU de ONNX Runtime, es viable en portátiles y equipos de gama media donde no hay acelerador dedicado.
- Preprocesado de audio para pipelines de NLP: conversión de audio a texto en local antes de pasarlo a otros modelos, manteniendo el audio fuera de servicios externos.

## Benchmarks y rendimiento

Los datos de WER proceden de NVIDIA (model card del modelo base) y se reproducen aquí como dato upstream, no como medición de Rekody. Corresponden a los ocho conjuntos de Open ASR Leaderboard.

| Chunk | R | Media | AMI | Earnings22 | Gigaspeech | LS-clean | LS-other | SPGI | TEDLIUM | VoxPopuli |
|---|---|---|---|---|---|---|---|---|---|---|
| 0,56 s | 6 | 7,07 | 11,88 | 12,82 | 9,78 | 2,46 | 5,07 | 3,03 | 3,54 | 8,00 |
| 0,16 s | 1 | 7,67 | 14,71 | 13,01 | 10,34 | 2,56 | 5,57 | 3,25 | 3,77 | 8,18 |

La diferencia media de +0,60 pp no se reparte de forma uniforme: AMI (reuniones multipartitas en campo lejano) aporta por sí sola +2,83 pp. Excluyendo AMI, la media de los siete conjuntos restantes pasa de 6,39 % a 6,67 %, es decir, +0,28 pp, que es la cifra relevante para dictado de un solo hablante en campo cercano.

Sobre el coste de la cuantización int8, medido en la exportación de 560 ms sobre LibriSpeech test-clean (n = 2620): diferencia de +0,072 pp de WER frente a la exportación fp32 de origen, con intervalo de confianza bootstrap pareado al 95 % de [-0,004, +0,150], que incluye el cero. Rekody no ha vuelto a ejecutar Open ASR Leaderboard en este perfil, por lo que no publica tabla medida por Rekody.

## Requisitos de hardware

- VRAM: no aplica en el caso previsto; el artefacto está pensado para el execution provider de CPU de ONNX Runtime.
- Tamaño en disco: repositorio de 0,9 GB, con `encoder.onnx` de 880 MB y `decoder_joint.onnx` de 11 MB.
- GPU: no se documenta ninguna GPU recomendada en la información disponible; el diseño es CPU-first.
- Cabe en cualquier equipo de consumo con suficiente RAM para cargar el encoder int8 de 880 MB y el resto del runtime; no requiere GPU de consumo.
- Despliegue: `onnxruntime` (>= 1.23.2 para reproducir la cuantización) o el crate `parakeet-rs` >= 0.3.7; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia: chunk de 160 ms (2 frames de 80 ms), 25 frames mel por llamada, equivalentes a 2560 muestras de audio nuevo a 16 kHz.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Perfil de latencia | WER medio (Open ASR LB) | Licencia | Formato |
|---|---|---|---|---|---|
| rekody-streaming-en-0.6b-160ms-int8 (este) | 0,6B | 160 ms (R = 1) | 7,67 (dato NVIDIA del base) | PolyForm Shield 1.0.0 + NVIDIA Open Model License | ONNX int8 |
| Rekody rekody-streaming-en-0.6b-int8 | 0,6B | 560 ms (R = 6) | 7,07 (dato NVIDIA del base) | PolyForm Shield 1.0.0 + NVIDIA Open Model License | ONNX int8 |
| nvidia/nemotron-speech-streaming-en-0.6b | 0,6B | perfiles R = 0, 1, 6, 13 | 7,07 a 0,56 s; 7,67 a 0,16 s | NVIDIA Open Model License | NeMo / checkpoint original |

No se dispone en la información proporcionada de comparaciones con otros sistemas ASR de streaming de otros fabricantes.

## Limitaciones y advertencias

- Solo admite inglés; no hay soporte multilingüe documentado.
- Este artefacto no es intercambiable con el de 560 ms: si se le pasa un chunk de 560 ms (65 frames mel), devuelve solo los 2 primeros frames de salida y descarta en silencio cinco séptimos del audio, sin lanzar error. Los consumidores deben leer el perfil de los metadatos o fijar el chunk correcto.
- La penalización de precisión frente al perfil de 560 ms se concentra en AMI (reuniones multipartitas en campo lejano), donde el WER sube de 11,88 a 14,71; para ese escenario conviene el artefacto de 560 ms.
- No se han publicado mediciones propias de Rekody sobre Open ASR Leaderboard en este perfil.
- La licencia PolyForm Shield 1.0.0 es de no competencia: permite cualquier uso salvo ofrecer un producto que compita con el software del licenciante o con sus productos construidos sobre él. Además, los pesos base siguen bajo la NVIDIA Open Model License y deben cumplirse ambas.
- Riesgo de alucinación y de errores de transcripción inherente a un modelo ASR de 0,6B; no se documentan sesgos específicos en la información disponible.
- El modelo está empaquetado para dictado en campo cercano; su rendimiento en audio en campo lejano o con múltiples hablantes es notablemente peor.
- Solo se ha validado el pipeline de cuantización contra el artefacto de 560 ms; cambios en la versión de `onnxruntime` o en el script de exportación pueden alterar el comportamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rekody/rekody-streaming-en-0.6b-160ms-int8
- Repositorio del perfil de 560 ms: https://huggingface.co/Rekody/rekody-streaming-en-0.6b-int8
- Modelo base: https://huggingface.co/nvidia/nemotron-speech-streaming-en-0.6b
- Producto Rekody: https://rekody.com
- ONNX Runtime: https://onnxruntime.ai
- Crate parakeet-rs: https://crates.io/crates/parakeet-rs
- Licencia PolyForm Shield 1.0.0: https://polyformproject.org/licenses/shield/1.0.0
- NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Perfil de Tony Kipkemboi en Hugging Face: https://huggingface.co/Tonykip
