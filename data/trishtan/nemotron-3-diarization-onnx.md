# trishtan/nemotron-3-diarization-onnx

## Resumen

Nemotron 3 Diarization es un modelo de diarización de hablantes desarrollado por NVIDIA, distribuido originalmente como checkpoint `.nemo` y convertido aquí a ONNX por el usuario trishtan en una conversión no oficial. El modelo resuelve el problema de "quién habla y cuándo": asigna actividad a nivel de trama para hasta 8 hablantes, incluyendo solapamientos de voz. Se basa en una arquitectura Sortformer en modo streaming, con un front-end de características log-mel, un codificador Fast-Conformer y un codificador Transformer que alimentan cabezas sigmoideas por hablante.

La relevancia de esta conversión concreta es práctica: permite ejecutar inferencia con ONNX Runtime y numpy exclusivamente, sin PyTorch ni NeMo, en Windows, Linux o macOS, tanto en GPU como en CPU. El autor reporta que el error de diarización es idéntico al de NeMo en las 21 grabaciones de prueba. El repositorio ocupa 0,4 GB y el grafo ONNX pesa 382 MiB en FP32.

El contexto de esta ficha corresponde a la conversión ONNX, no al modelo original de NVIDIA. La información disponible sobre arquitectura interna, datos de entrenamiento y benchmarks procede únicamente de la model card de la conversión y es limitada; los datos no presentes se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sortformer en streaming (front-end log-mel + Fast-Conformer + Transformer + cabezas sigmoideas por hablante) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa en chunks de 340 tramas de 80 ms con estado FIFO y caché de hablantes) |
| Tipos de cuantizacion | FP32 (grafo ONNX); otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible (modelo de audio, independiente del idioma en teoría, sin datos declarados) |
| Licencia | OpenMDW 1.1 (openmdw-1.1) |
| Formato de pesos | ONNX (opset 17, ejes temporales dinámicos); checkpoint original `.nemo` |

## Arquitectura y entrenamiento

El modelo es un Sortformer en modo streaming. Cada paso de inferencia recibe la caché de hablantes, las embeddings del FIFO y las características log-mel del nuevo chunk, y ejecuta el pre-codificador convolucional sobre el chunk, el codificador Fast-Conformer sobre la secuencia empaquetada `[cache | FIFO | chunk]`, un codificador Transformer y las cabezas sigmoideas de hablante. El estado entra y sale explícitamente del grafo; nada se almacena internamente, lo que permite exportar un único paso de streaming a ONNX.

El front-end replica `FilterbankFeatures` de NeMo en modo evaluación: preénfasis 0,97, STFT centrada de 512 puntos con ventana Hann de 400 muestras y salto de 160, espectro de potencia, 128 bandas mel slaney, log(x + 2^-24), sin normalización ni dither. El chunking usa bloques de 340 tramas de 80 ms, con actualización de FIFO y compresión de la caché de hablantes por orden de llegada. La conversión se generó con NVIDIA NeMo desde el checkpoint `.nemo` original y el script de exportación reproduce un archivo byte-idéntico (sha256 `b87e1ee5...`). No se dispone de información sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO en la información proporcionada.

## Capacidades

- Diarización de hablantes a nivel de trama para hasta 8 hablantes simultáneos.
- Detección de habla solapada (overlapping speech) entre hablantes.
- Procesamiento en streaming por chunks, con estado persistente entre chunks para mantener identidades de hablante en grabaciones largas.
- Ordenación de canales de hablante por orden de primera aparición (el canal 0 es el primero en hablar).
- Salida de probabilidades por trama y hablante (una trama = 80 ms), con canales no usados cerca de 0.
- Inferencia con ONNX Runtime y numpy, sin PyTorch ni NeMo, en GPU o CPU.
- No incluye tool calling, function calling, agentes, visión, audio generativo ni modo thinking; es un modelo puramente de diarización.

## Casos de uso

- Transcripción de reuniones con atribución de hablante: el modelo genera probabilidades por trama que, tras un post-proceso simple (umbral 0,5, filtro de mediana de 5 tramas, descarte de turnos bajo 0,25 s y fusión de huecos bajo 0,3 s), producen turnos de habla utilizables para etiquetar transcripciones de ASR.
- Análisis de llamadas de atención al cliente: permite separar agente y cliente en grabaciones mono, incluso con solapamientos, para métricas de tiempo de habla y detección de interrupciones.
- Investigación cualitativa y análisis de entrevistas: diarización de grabaciones largas manteniendo identidades consistentes gracias a la caché de hablantes por orden de llegada.
- Despliegue en entornos sin PyTorch: integración en servicios Python con ONNX Runtime (CPU o CUDA) en Windows, Linux o macOS, útil en infraestructuras donde NeMo no es viable.
- Procesamiento por lotes en CPU: al requerir solo ONNX Runtime y numpy, puede ejecutarse en servidores sin GPU para volúmenes moderados de audio.
- Pre-proceso para pipelines de subtitulado: la salida por tramas de 80 ms se alinea fácilmente con segmentos de subtítulos para indicar quién habla en cada momento.
- Detección de actividad de voz (VAD) multihablante: el pipeline declarado es `voice-activity-detection`, por lo que puede usarse para segmentar habla frente a silencio con granularidad de hablante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card reporta únicamente una validación de equivalencia: el error de diarización es idéntico al de NeMo en las 21 grabaciones de prueba, con el mismo post-proceso descrito. No se aportan cifras de DER, latencia ni throughput.

## Requisitos de hardware

- VRAM estimada: el grafo ONNX pesa 382 MiB en FP32; la VRAM real depende del tamaño de la caché de hablantes, el FIFO y la longitud del chunk (340 tramas de 80 ms), no disponible con precisión.
- GPU recomendadas: no disponibles en la información; el autor menciona `onnxruntime-gpu` con `CUDAExecutionProvider` y `use_tf32: 0`, sin especificar modelos de GPU.
- Compatibilidad con GPU de consumo: no confirmada explícitamente, pero el tamaño del grafo (382 MiB) sugiere que cabe en GPUs de consumo con memoria suficiente; no hay datos de pruebas.
- Despliegue: ONNX Runtime (CPU o GPU) con numpy y soundfile; también existe el checkpoint original `.nemo` para NeMo. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Hablantes | Streaming | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| trishtan/nemotron-3-diarization-onnx | Sortformer (ONNX) | hasta 8 | sí | ONNX | OpenMDW 1.1 | Hugging Face |
| nvidia/Nemotron-3-Diarization | Sortformer (NeMo) | hasta 8 | sí | `.nemo` | OpenMDW 1.1 | Hugging Face |
| Otras alternativas de diarización | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación documentada es con el modelo original de NVIDIA, del que esta conversión es funcionalmente equivalente en error de diarización según el autor. No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Conversión no oficial: NVIDIA no realizó ni respalda esta conversión; para datos de entrenamiento, uso previsto, sesgos y evaluación oficial debe consultarse la model card original.
- Máximo de 8 hablantes; los canales no usados quedan cerca de 0, pero no se documenta el comportamiento con más hablantes.
- Requiere audio mono a 16 kHz; es necesario remuestrear y hacer downmix previamente.
- La salida son probabilidades por trama; la obtención de turnos requiere post-proceso (umbral, filtro de mediana, descarte y fusión de huecos) que no está incluido en el grafo ONNX.
- No se dispone de información sobre sesgos, riesgo de alucinación (no aplica en el sentido generativo, pero sí posibles errores de atribución), limitaciones de idioma ni evaluación fuera de las 21 grabaciones de prueba.
- Licencia OpenMDW 1.1: deben revisarse los términos para uso comercial; la model card remite al archivo `LICENSE` y a las notas de atribución en `NOTICE`.
- El rendimiento en producción (latencia, throughput, estabilidad con audio ruidoso) no está documentado.

## Enlaces

- Conversión ONNX: https://huggingface.co/trishtan/nemotron-3-diarization-onnx
- Modelo original de NVIDIA: https://huggingface.co/nvidia/Nemotron-3-Diarization
- Paper referenciado (arxiv:2611.12246): https://arxiv.org/abs/2611.12246
- Paper referenciado (arxiv:2507.18446): https://arxiv.org/abs/2507.18446
