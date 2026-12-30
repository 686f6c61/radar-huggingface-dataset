# volantis-labs/parakeet

## Resumen
`volantis-labs/parakeet` es una redistribucion del modelo de reconocimiento automatico del habla (ASR) Parakeet TDT 0.6B v3 de NVIDIA, con los pesos del codificador cuantizados en ternario (2 bits) y empaquetados en tres formatos: Core ML, Metal y ONNX. Lo publica la organizacion volantis-labs bajo licencia CC BY 4.0, sin reentrenar los pesos, y esta pensado para ejecucion local en Apple Silicon y en entornos con ONNX Runtime. La arquitectura es la de Parakeet TDT 0.6B v3: codificador y decodificador con joiner de tipo Token-and-Duration Transducer (TDT), con un total de 0.6 mil millones de parametros. El problema que resuelve es la transcripcion de voz en dispositivo con huella de memoria reducida: el repositorio completo ocupa 0.7 GB y el codificador ternario pesa 209 MB en Core ML y 190 MB en ONNX. Es relevante ahora porque demuestra que un ASR de calidad gracias a un codificador de 2 bits puede alcanzar unas 126 veces tiempo real en una Apple M3 Max, con una tasa de error de palabra del 22.49% en el subconjunto de 62.9 minutos del corpus AMI. Aun asi, la precision medida es moderada para produccion y el modelo esta orientado a habla en ingles, aunque el README no explicita los idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Token-and-Duration Transducer (TDT): Preprocessor, Encoder, Decoder y JointDecision (joiner) |
| Parametros totales | 0.6B (segun el nombre del modelo, `parakeet-tdt-0.6b-v3`) |
| Parametros activos | No aplica: no es un modelo MoE |
| Longitud de contexto | No disponible (modelo ASR no autoregresivo sobre texto; el encoder procesa ventanas de audio, longitud no especificada) |
| Tipos de cuantizacion | Pesos ternarios de 2 bits en el encoder; resto de pesos en FP16 (formato Metal) o logits FP32 en el joiner de Core ML; ONNX usa MatMulNBits de 2 bits para el encoder |
| Idiomas soportados | No disponibles en la informacion proporcionada (el modelo base Parakeet TDT 0.6B v3 de NVIDIA suele cubrir ingles, pero no se confirma en el README) |
| Licencia | CC BY 4.0 |
| Formato de pesos | Core ML (`.mlmodelc` compilado), Metal (`.pkb`), ONNX (`encoder.onnx`, `decoder.onnx`, `joiner.onnx`, `vad.onnx`) |

## Arquitectura y entrenamiento
Se trata de un modelo de reconocimiento de voz de tipo Token-and-Duration Transducer (TDT), la evolucion de NVIDIA del RNN-T en la que el joiner predice conjuntamente el token y su duracion, lo que reduce el numero de pasos de decodificacion. El modelo se compone de un Preprocessor (log-mel), un Encoder de gran tamano (principal contribuyente a los parametros), un Decoder y un JointDecision/joiner. En esta redistribucion de volantis-labs el encoder esta cuantizado a ternario (2 bits) con escalas FP16, mientras que uniones, decoder y preprocessor se mantienen en FP16 salvo los logits del joiner en Core ML, que se devuelven en FP32. No se ha reentrenado ni afinado nada: los pesos provienen de NVIDIA y de "Moondream, Parakeet Redux ternary weights" segun attribution del autor. No hay datos sobre tokens de entrenamiento, composicion del dataset, ni uso de RLHF/DPO; es un modelo ASR supervisado y no un LLM generativo, por lo que esas tecnicas no aplican. Innovacion tecnica destacable: la cuantizacion ternaria del codificador reduce el peso del encoder a 209 MB en Core ML / 190 MB en ONNX frente a un parakeet-tdt-0.6b-v3 en FP16, habilitando inferencia en dispositivos Apple mediante Core ML/Metal con decodificacion en tiempo real (medido ~126x tiempo real en M3 Max). El paquete se acompaña de un modelo VAD (voice activity detection) en ONNX y de `tokens.txt` (vocabulario) y `SHA256SUMS` para verificacion de integridad.

## Capacidades
- Reconocimiento automatico del habla (ASR) en audio mono, con decodificacion TDT (emite tokens y duraciones).
- Transcripcion en tiempo real/en streaming si se usa con el flujo Core ML o Metal preproc+encoder+decoder; no se documenta streaming nativo pero el modelo TDT es compatible con chunking si se implementa en la app.
- Uso de un modelo VAD auxiliar (ONNX) para segmentar audio y filtrar silencios.
- Funcionamiento en dispositivos Apple (macOS 15 o posterior) via Core ML y via el motor de voz Metal de Moxie.
- Funcionamiento multiplataforma via ONNX Runtime (CPU/GPU/CoreML/WebGPU).
- No se documentan capacidades de tool calling, agentes, vision, audio a texto mas alla de ASR, ni modo de razonamiento (`thinking`). No es un LLM.

## Casos de uso
- Transcripcion en nibble local de reuniones y llamadas en Apple Silicon: con Core ML y el paquete VAD, el usuario graba y obtiene texto sin enviar audio a la nube; cabe en cualquier Mac con Apple Silicon por su footprint de 0.7 GB. A tener en cuenta el WER del 22.49% en AMI, adecuado solo para borradores o busqueda aproximada.
- Subtitulado y procesado de podcasts en escritorio: transcripcion offline de ficheros largos (ej. un audio de 60 minutos se procesa en torno a 30 segundos en M3 Max segun la tasa reportada de ~126x tiempo real).
- Asistentes por voz integrados en apps macOS o iOS: el paquete Core ML compilado y el VAD permiten pipelines "push-to-talk" sin dependencias externas, con el codificador de 209 MB para memoria acotada en apps.
- Sistemas de transcripcion en servidores sin GPU: el ONNX encoder de 190 MB con MatMulNBits corre en CPU con ONNX Runtime, util para batch de audios en arquitecturas x86 o ARM con baja memoria.
- Prototipado de ASR con cuantizacion ternaria en investigacion: permite estudiar la degradacion de precision al pasar a 2 bits en encoders Conformer/TDT con una licencia permisiva y todos los checksums publicados.
- Integracion en motores de audio nativos (Metal/Moxie): el fichero `.pkb` esta empaquetado para el motor de voz de Moxie, pensado para apps que quieran inferencia GPU sin Core ML.
- Filtros de voz para notas de voz en apps de mensajeria con VAD + ASR: el modelo VAD de 18 MB filtra silencios, luego el ASR transcribe fragmentos.

## Benchmarks y rendimiento

| Prueba | Valor |
|---|---|
| WER en subconjunto AMI (62.9 minutos) con Core ML en GPU | 22.49% |
| Velocidad de inferencia en Apple M3 Max | ~126x tiempo real (Core ML en GPU) |

No hay mas resultados de benchmarks MMLU, HumanEval, GSM8K u otros en la informacion disponible (no aplican al modelo). No hay datos de throughput en ONNX, ni de WER por otros corpus, ni de latencia absoluta.

## Requisitos de hardware
- VRAM/RAM estimada: ~0.7 GB en disco para el repo completo; el encoder ternario se mueve en ~190-210 MB, el decoder ~47 MB, el joiner ~25 MB y el VAD ~18 MB. En ejecucion cabe en dispositivos con 4-8 GB de RAM.
- GPU recomendadas: Apple M3 Max (medido), M1/M2/M3 en general via Core ML/Metal. En ONNX, cualquier CPU con AVX2 o GPU compatible con ONNX Runtime (CUDA, CoreML EP, DirectML).
- Cabe en GPU de consumo: si, por su tamano cabe en cualquier RTX/GTX con mas de 2 GB de VRAM, aunque no hay mediciones publicadas de rendimiento en consumer GPU.
- Opciones de despliegue: Core ML (macOS 15+), Metal via motor Moxie, ONNX Runtime (encoder/decoder/joiner/vad). No hay paquetes GGUF, ni soporte nativo en vLLM/llama.cpp (son motores de LLM, no ASR), ni pipelines de Hugging Face (pipeline no disponible).
- Latencia y throughput estimados: ~126x tiempo real en M3 Max con Core ML GPU (1 minuto de audio ~0.5 s). En CPU ONNX no hay datos publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/ventana | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| volantis-labs/parakeet (terna) | 0.6B (ASR) | No disponible | CC BY 4.0 | Core ML, Metal, ONNX | WER 22.49% en AMI (62.9 min); encoder 2-bit |
| NVIDIA parakeet-tdt-0.6b-v3 (original) | 0.6B | No disponible en esta ficha | NVIDIA Open Model License (tipico) | Hugging Face, NeMo | pesos en FP16/BF16, encoder ~1.2-2.4 GB; no disponible en esta busqueda confirmar licencia exacta |
| Whisper large-v3 (OpenAI) | 1.55B | 30 s por ventana | MIT | Transformers, Whisper, whisper.cpp | mas pesado, WER inferior en muchos corpus, sin versión ternaria oficial |
| Whisper small/medium | 244M / 769M | 30 s | MIT | Transformers, CTranslate2, whisper.cpp | alternativas en RAM similar; no comparable en WER en AMI sin datos |

Nota: los valores de WER de las alternativas frente al mismo subconjunto AMI de 62.9 minutos no se han publicado en la informacion disponible.

## Limitaciones y advertencias
- WER del 22.49% en el subconjunto AMI: es una precision moderada, insuficiente para transcripcion de calidad para actas o subtitulos publicables sin revision.
- Cuantizacion ternaria (2 bits): puede degradar la precision respecto al parakeet-tdt-0.6b-v3 original; no se publica comparativa WER original vs ternario.
- Idiomas no documentados: el README no indica que lengua cubre ni si es multilingue; no asumir soporte espanol sin pruebas.
- Sin pipeline declarado (`pipeline: no disponible`) ni ejemplos de inferencia en el repo; el uso requiere construir el codigo con Core ML o ONNX Runtime.
- Restriccion de licencia: CC BY 4.0 exige atribucion explicita a NVIDIA, Moondream/Parakeet Redux y Moxie (por los pesos y el empaquetado); permite uso comercial con atribucion.
- No se ha reentrenado: el rendimiento depende totalmente del modelo original de NVIDIA y de la fidelidad de la cuantizacion, sin garantias del redistribuidor.
- El paquete Core ML requiere macOS 15 o posterior; versiones anteriores de macOS no funcionaran con ese subdirectorio.
- Las etiquetas `think` no aparecen en la model card ni son aplicables: no es un modelo de razonamiento.
- Repositorio con 89 descargas y 0 likes: escasa validacion comunitaria; conviene verificar `SHA256SUMS` y reproducir el WER antes de confiar en produccion.

## Enlaces
- Hugging Face: https://huggingface.co/volantis-labs/parakeet
- Modelo base NVIDIA parakeet-tdt-0.6b-v3 (referenciado en la model card; sin URL directa en la informacion disponible)
- Empaquetado Metal por Moxie (sin URL en la informacion disponible)
- Pesos ternarios "Moondream, Parakeet Redux" (sin URL en la informacion disponible)
