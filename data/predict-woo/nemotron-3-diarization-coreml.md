# predict-woo/Nemotron-3-Diarization-CoreML

## Resumen

Nemotron-3-Diarization-CoreML es una conversión a CoreML del modelo nvidia/Nemotron-3-Diarization, un sistema de diarización de hablantes en streaming (identificación de quién habla en cada momento) capaz de distinguir hasta 8 hablantes simultáneos. Lo publica el usuario predict-woo y está pensado específicamente para macOS sobre Apple Silicon, aprovechando el Apple Neural Engine para ejecutar la inferencia de forma local y con muy baja latencia.

La aportación principal no es un modelo nuevo, sino un empaquetado optimizado: el bundle por defecto corre íntegramente en el Neural Engine en fp16 a 42,4 veces el tiempo real sobre un M2 Pro, unas 7 veces más rápido que la implementación original en PyTorch, manteniendo una tasa de error de diarización (DER) prácticamente idéntica (8,27 % frente a 8,23 %). Incluye también variantes fp32 para GPU que replican paso a paso la salida del modelo original.

Es relevante para desarrolladores que necesiten transcripción con atribución de hablante en local sobre hardware Apple, sin depender de servicios en la nube: reuniones, entrevistas, atención al cliente o cualquier flujo de audio en tiempo real donde la privacidad y la latencia importan. El modelo base está descrito en el paper arXiv:2611.12246 de NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Streaming Sortformer (encoder con atención sobre caché de hablante, FIFO y chunk con look-ahead) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Ventana de streaming de hasta 541 frames de 80 ms (configuración Low latency de 1,04 s) |
| Tipos de cuantizacion | fp16 (Neural Engine), fp32 (GPU) |
| Idiomas soportados | no disponible (la diarización es independiente del idioma) |
| Licencia | OpenMDW License Agreement 1.1 (runtime y código de conversión Apache-2.0) |
| Formato de pesos | CoreML (.mlpackage / .mlmodelc), constantes .f32 para front-end log-mel |

## Arquitectura y entrenamiento

El modelo subyacente es un sistema de diarización en streaming basado en la familia Sortformer de NVIDIA, que procesa audio en bloques y mantiene un estado de caché de hablante para asignar etiquetas de hablante de forma incremental. Cada paso de streaming codifica la concatenación de [caché de hablante, FIFO, chunk + look-ahead] y actualiza la caché a partir de sus propias salidas, lo que permite una operación continua con latencia acotada. La salida son logits de hablante cada 10 ms para hasta 8 hablantes.

Esta publicación concreta es una conversión: los pesos son los de nvidia/Nemotron-3-Diarization, convertidos a CoreML con tres encoders (uno fp16 para Neural Engine y dos fp32 para GPU, uno de ellos compacto). El front-end log-mel, el esquema de chunks y la caché de hablante viven en el runtime Swift del repositorio de GitHub. No se detallan en la información disponible los datos de entrenamiento (número de tokens, composición del dataset) ni si hubo RLHF/DPO; esa información correspondería al modelo original de NVIDIA.

## Capacidades

- Diarización de hablantes en streaming para hasta 8 hablantes, con etiquetas cada 10 ms.
- Detección de actividad de voz (pipeline voice-activity-detection) integrada en el flujo de diarización.
- Procesamiento en tiempo real de audio de micrófono o de ficheros WAV, con salida opcional en formato RTTM.
- Ejecución local en Apple Neural Engine (fp16) o GPU (fp32) sobre macOS en Apple Silicon.
- API Swift (`StreamingDiarizer`) con `push` por bloques de 16 kHz mono Float32 de cualquier tamaño y `finish` para el cierre.
- No cubre generación de texto, razonamiento, código, matemáticas, visión ni tool calling: es un modelo puramente de audio.

## Casos de uso

- Transcripción de reuniones con atribución de hablante: el modelo procesa el audio en streaming y asigna cada turno a un hablante, lo que permite generar actas con "quién dijo qué" en local sobre un Mac.
- Subtitulado en directo de entrevistas o podcasts: la ventana de baja latencia (1,04 s) y la velocidad de 42× tiempo real permiten etiquetar hablantes mientras se graba.
- Atención al cliente con separación agente/cliente: útil para analítica de llamadas y control de calidad, ejecutando todo en el dispositivo sin enviar audio a la nube.
- Investigación cualitativa: diarización de entrevistas grabadas para segmentar y analizar intervenciones por participante con salida RTTM compatible con herramientas de anotación.
- Aplicaciones de accesibilidad: identificación visual en tiempo real de quién habla en una conversación, con la vista de línea temporal por hablante que incluye el runtime.
- Prototipado y demos en macOS: integración como paquete Swift en apps nativas para validar flujos de diarización antes de escalar a infraestructura con GPU.
- Análisis forense o de compliance de grabaciones: procesamiento offline de ficheros WAV con la variante GPU fp32, que reproduce exactamente la salida del modelo original.

## Benchmarks y rendimiento

Datos publicados en la model card (M2 Pro con batería, modo Low latency de 1,04 s, 563,5 s de audio):

| Bundle | Ejecución | Velocidad (vs tiempo real) | Aceleración vs original | Memoria | Precisión |
|---|---|---|---|---|---|
| Nemotron3Diarization | Neural Engine, fp16 | 42,4× | 7,0× | 0,6 GB | DER 8,27 % (original 8,23 %) |
| Nemotron3Diarization-gpu | GPU, fp32 | 24,9× | 4,1× | 2,4 GB | idéntica al original |
| Nemotron3Diarization-gpu-compact | GPU, fp32 | 19,2× | 3,2× | 0,8 GB | idéntica al original |

Sobre 8 reuniones sintéticas (2–8 hablantes) con turnos de referencia, el DER del build Neural Engine es 8,27 % frente a 8,23 % del original. En 20 grabaciones, el 99,8 % de los frames de 10 ms coinciden con la salida del original. La primera ejecución compila el modelo para el Neural Engine (~75 s); las posteriores arrancan en ~0,5 s.

## Requisitos de hardware

- Hardware objetivo: Mac con Apple Silicon (M1, M2, M3, M4 y posteriores); las cifras publicadas son sobre M2 Pro.
- Memoria: 0,6 GB para el bundle Neural Engine fp16; 2,4 GB para GPU fp32; 0,8 GB para GPU fp32 compacto.
- No requiere GPU dedicada ni CUDA; no está pensado para Linux ni Windows.
- Despliegue mediante el runtime Swift del repositorio (paquete Swift Package) y binario `nemotron-diarize` con modos `live` y de fichero.
- Latencia de streaming de 1,04 s en modo Low latency; throughput de 42,4× tiempo real en Neural Engine.
- No se documentan opciones de despliegue con vLLM, llama.cpp, Ollama o TGI (no aplican a este formato CoreML).

## Comparativa con modelos similares

| Modelo | Tipo | Hablantes | Contexto / ventana | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-3-Diarization-CoreML | Streaming Sortformer, CoreML | Hasta 8 | 1,04 s (Low latency), hasta 541 frames de 80 ms | OpenMDW 1.1 | Hugging Face + GitHub |
| nvidia/Nemotron-3-Diarization | Streaming Sortformer, PyTorch | Hasta 8 | Configuración Low latency del model card | OpenMDW 1.1 | Hugging Face |
| Alternativas de diarización (pyannote, NeMo) | no disponible en la información proporcionada | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otras familias de diarización en la información proporcionada.

## Limitaciones y advertencias

- Solo macOS sobre Apple Silicon: no hay soporte para Linux, Windows, CUDA ni GPUs de otros fabricantes.
- Máximo de 8 hablantes; en escenarios con más participantes la asignación puede degradarse.
- El DER de 8,27 % se midió sobre 8 reuniones sintéticas; el rendimiento en audio real con ruido, solapamientos o acentos puede diferir.
- El build fp16 no es bit a bit idéntico al original: la caché de hablante puede retener frames distintos aunque igualmente válidos (99,8 % de coincidencia por frame).
- La primera ejecución compila el modelo para el Neural Engine (~75 s); conviene precalentar (`warmUp`) en producción.
- Licencia OpenMDW 1.1 para los pesos: revisar sus términos antes de uso comercial; el runtime y el código de conversión son Apache-2.0.
- No se documentan sesgos específicos ni evaluación multilingüe; la diarización no depende del idioma pero tampoco se han publicado métricas por idioma.
- El modelo no genera transcripción: solo etiqueta hablantes y actividad de voz, por lo que requiere un ASR separado para texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/predict-woo/Nemotron-3-Diarization-CoreML
- Modelo base: https://huggingface.co/nvidia/Nemotron-3-Diarization
- Repositorio del runtime y conversión: https://github.com/predict-woo/nemotron-diarization-coreml
- Paper: https://arxiv.org/abs/2611.12246
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
