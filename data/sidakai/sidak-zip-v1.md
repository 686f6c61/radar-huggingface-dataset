# SidakAI/sidak-zip-v1

## Resumen

sidak-zip-v1 es un modelo de reconocimiento automático de voz (ASR) especializado en panyabí en escritura gurmuji, orientado a recitación de Gurbani (paath), kirtan y Nitnem. Lo publica el usuario SidakAI en Hugging Face como un ajuste fino (fine-tuning) del modelo base Zipformer v1 de Gurbani-AI-sevadaar, que emplea la arquitectura Zipformer de la librería k2/icefall con salida CTC.

El modelo reutiliza la misma arquitectura y el mismo tokenizador que su base, lo que lo convierte en un sustituto directo: incluye un paquete `speech-pack/` pensado para sustituir el pack de voz completo de la aplicación SikhiToTheMax sin cambiar nombres de fichero, recibiendo audio PCM a 16 kHz y devolviendo log-probabilidades CTC. El repositorio ocupa 0,5 GB y distribuye pesos en formato PyTorch (`model.pt`) y ONNX.

Es relevante ahora por su mejora en las métricas del propio autor sobre dos de los tres conjuntos de evaluación: reduce la tasa de error de palabras (WER) en recitación Sehaj paath del 10,6 % al 8,0 % y en kirtan del 19,2 % al 17,2 %, con un ligero empeoramiento en Nitnem (0,74 % a 0,87 %). La licencia Apache 2.0 y el despliegue ONNX facilitan su integración en aplicaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer con cabeza CTC (librería k2 / icefall) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (procesa la clip completa de una sola pasada; no streaming) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | panyabí (pa), en escritura gurmuji |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`model.pt`) y ONNX (paquete `speech-pack/`) |

## Arquitectura y entrenamiento

Zipformer es un codificador de tipo transformer con bloques de atención y convolución reorganizados por escalas (pirámide de resoluciones) y una cabeza de decodificación CTC. El modelo es un ajuste fino del checkpoint `Gurbani-AI-sevadaar/sttm-asr-zipformer-v1`, con la misma arquitectura y el mismo tokenizador que el modelo base. El autor no documenta el volumen de datos de entrenamiento del ajuste, la composición del dataset adicional, ni si se aplicaron técnicas de RLHF o DPO; en un ASR CTC estas técnicas no aplican en el flujo descrito.

El paquete `speech-pack/` ofrece un reemplazo directo del pack v1 de SikhiToTheMax Voice Autopilot: mantiene tres ficheros con los mismos nombres, recibe audio a 16 kHz y devuelve log-probabilidades CTC; el ONNX conserva el nombre de fichero de v1 de modo que solo cambia la URL de descarga. La integración se prueba con la variable de entorno `VF_SPEECH_MODEL=/path/to/speech-pack`. No se documenta el pack de streaming para equipos de gama baja, que no queda reemplazado.

## Capacidades

- Reconocimiento automático de voz en panyabí (escritura gurmuji) mediante decodificación CTC.
- Especialización en tres dominios concretos de audio religioso: Sehaj paath, kirtan y Nitnem.
- Decodificación greedy CTC sobre la clip completa a la vez; no soporta modo streaming.
- Entrada de audio a 16 kHz con salida de log-probabilidades CTC.
- Sustitución directa del pack v1 de SikhiToTheMax Voice Autopilot (mismos nombres de fichero).
- Distribución ONNX para inferencia fuera de PyTorch.

## Casos de uso

- Subtitulado en directo de recitación de paath: el modelo procesa la clip completa y genera la transcripción en gurmuji con un WER de 8,0 % en el conjunto de Sehaj paath, suficiente para seguir la lectura en una app.
- Transcripción de kirtan en aplicaciones devocionales: con un WER de 17,2 % en kirtan, permite mostrar letras aproximadas o segmentar canciones por versos, aunque requiere revisión humana.
- Integración en SikhiToTheMax Voice Autopilot: el paquete `speech-pack/` reemplaza el pack v1 cambiando solo la ruta de descarga y la variable `VF_SPEECH_MODEL`, sin tocar los nombres de fichero esperados por la aplicación.
- Archivo y búsqueda de grabaciones de Nitnem: el WER de 0,87 % en Nitnem permite indexar y buscar textos recitados en una biblioteca de audio con muy baja tasa de error.
- Herramienta de práctica para estudiantes de Gurbani: comparar la transcripción del modelo con el texto canónico para señalar palabras mal pronunciadas u omitidas.
- Transcripción batch de colecciones de audio en servidores CPU con ONNX Runtime: el formato ONNX permite ejecutar la inferencia sin GPU y sin la pila de PyTorch.
- Preetiquetado de datos para nuevos ajustes: generar transcripciones iniciales de audio grabado para su posterior corrección y reentrenamiento.

## Benchmarks y rendimiento

Evaluación del autor con decodificación greedy CTC y la clip completa de una sola pasada (no streaming). WER en porcentaje, menor es mejor. El conjunto de evaluación es la partición `test` de `Gurbani-AI-sevadaar/gurbani-asr-v4-eval`.

| Prueba | v1 | sidak-zip-v1 |
|---|---|---|
| Sehaj paath (benchmark v1) | 10,6 % | 8,0 % |
| Kirtan (benchmark v1) | 19,2 % | 17,2 % |
| Nitnem (benchmark v1) | 0,74 % | 0,87 % |

## Requisitos de hardware

- VRAM estimada: no disponible (el autor no publica cifras de consumo de memoria; el repo completo ocupa 0,5 GB).
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible como dato confirmado; el tamaño del repositorio (0,5 GB) y la disponibilidad de ONNX apuntan a un modelo pequeño, pero el autor no lo confirma.
- Opciones de despliegue: inferencia en PyTorch con k2/icefall a partir de `model.pt`; inferencia con ONNX Runtime a partir del paquete `speech-pack/`; integración en la aplicación SikhiToTheMax mediante `VF_SPEECH_MODEL`.
- Latencia y throughput: no disponibles. El modelo decodifica la clip completa de una sola pasada, por lo que la latencia crece con la duración del audio; existe un pack de streaming para equipos lentos que esta versión no reemplaza.

## Comparativa con modelos similares

| Modelo | Relación | Idiomas | Licencia | WER (Sehaj paath / Kirtan / Nitnem) | Disponibilidad |
|---|---|---|---|---|---|
| Gurbani-AI-sevadaar/sttm-asr-zipformer-v1 | Modelo base | pa | Apache 2.0 | 10,6 % / 19,2 % / 0,74 % | Hugging Face |
| SidakAI/sidak-zip-v1 | Ajuste fino del anterior | pa | Apache 2.0 | 8,0 % / 17,2 % / 0,87 % | Hugging Face |
| Otros modelos de ASR en panyabí | No disponible en la información proporcionada | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos: el modelo está ajustado exclusivamente a audio religioso sikh (paath, kirtan, Nitnem); su rendimiento en panyabí conversacional o con acentos distintos no está documentado.
- Alucinación: como todo ASR CTC, puede generar transcripciones plausibles sobre audio ruidoso o fuera de dominio; el WER de 17,2 % en kirtan indica que en música con acompañamiento instrumental la salida requiere revisión.
- Limitaciones de contexto o idioma: no soporta streaming (decodifica la clip completa) y solo cubre el idioma panyabí en escritura gurmuji.
- Restricción de dominio: el empeoramiento en Nitnem (0,74 % a 0,87 %) muestra que el ajuste fino no mejora de forma uniforme todos los dominios del modelo base.
- Licencia: Apache 2.0, que permite uso comercial con atribución y aviso de licencia; el modelo base también es Apache 2.0.
- Producción: el autor no publica datos de memoria, latencia ni throughput, por lo que la planificación de capacidad debe medirse en el entorno real; el pack de streaming para equipos lentos no está reemplazado por esta versión.

## Enlaces

- Hugging Face: https://huggingface.co/SidakAI/sidak-zip-v1
- Modelo base: https://huggingface.co/Gurbani-AI-sevadaar/sttm-asr-zipformer-v1
- Conjunto de evaluación: https://huggingface.co/Gurbani-AI-sevadaar/gurbani-asr-v4-eval
- Zipformer v1 (referencia del autor): https://huggingface.co/Gurbani-AI-sevadaar/sttm-asr-zipformer-v1
