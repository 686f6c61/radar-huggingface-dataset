# Serkan007/sensevoice-small-onnx-int8-qdq

## Resumen

SenseVoiceSmall INT8 QDQ es una versión cuantizada estáticamente en INT8 del modelo de reconocimiento automático del habla FunAudioLLM/SenseVoiceSmall, desarrollado originalmente por el equipo FunAudioLLM de Alibaba Group. Esta variante, publicada por el usuario Serkan007, aplica una cuantización explícita QDQ (QuantizeLinear/DequantizeLinear) conforme a la especificación de NVIDIA TensorRT, lo que permite compilar el grafo como un único motor INT8 con fusión de Tensor Cores en GPUs NVIDIA, manteniendo a la vez compatibilidad total con CPU mediante ONNX Runtime estándar.

El modelo resuelve el problema de las cuantizaciones INT8 dinámicas tradicionales, que emplean operadores `MatMulInteger` y provocan fragmentación de subgrafos y errores de memoria en compiladores de GPU. Al eliminar por completo esos operadores y preservar en coma flotante las capas sensibles (LayerNorm, Softmax, embeddings y cabeza CTC), consigue una reducción del 70% del tamaño (de 897,4 MB en FP32 a 269,1 MB en INT8 QDQ) con una fidelidad numérica casi sin pérdidas.

La arquitectura subyacente es un transformer CTC no autorregresivo con vocabulario SentencePiece de 25.055 tokens, orientado a ASR multilingüe en chino mandarín, inglés, cantonés, japonés y coreano, además de dialectos regionales chinos. Es relevante para despliegues de producción que necesitan ASR de baja latencia tanto en servidores con GPU como en CPUs x86/ARM sin reentrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer CTC no autorregresivo (SenseVoiceSmall), cuantizado INT8 QDQ estático |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada: features Fbank de T frames, salida CTC de ceil(T/6)+4 frames) |
| Tipos de cuantizacion | INT8 estático QDQ explícito con escalado per-channel; capas sensibles en FP32 |
| Idiomas soportados | zh, en, yue (cantonés), ja, ko, más dialectos regionales chinos (sichuanés, mandarín suroccidental) |
| Licencia | funasr-model-license (other) |
| Formato de pesos | ONNX (model.onnx, 269,1 MB) |

## Arquitectura y entrenamiento

El modelo base SenseVoiceSmall es un transformer CTC no autorregresivo que procesa características Kaldi de 80 dimensiones (log-mel Fbank, con la forma de onda escalada por 32768) y emite log-probabilidades CTC sobre un vocabulario SentencePiece de 25.055 tokens. La variante aquí descrita no reentrena el modelo: aplica cuantización estática INT8 con nodos QDQ explícitos sobre las proyecciones GEMM densas, dejando en coma flotante LayerNorm, Softmax, el embedding de entrada y la cabeza de clasificación CTC final para evitar deriva de cuantización.

La calibración se realizó sobre 400 muestras de audio reales que cubren mandarín estándar, inglés, cantonés y dialectos regionales chinos (sichuanés, mandarín suroccidental). El grafo resultante contiene cero operadores `MatMulInteger`, lo que permite a TensorRT compilarlo como un único motor INT8 con Tensor Cores, y sigue siendo ejecutable con `CPUExecutionProvider` en CPUs x86 y ARM. Los detalles de entrenamiento original (número de tokens, composición del dataset, RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades

- Reconocimiento automático del habla (ASR) en chino mandarín, inglés, cantonés, japonés y coreano.
- Detección automática de idioma mediante el input `language` (valor 0 para auto).
- Soporte de dialectos regionales chinos (sichuanés, mandarín suroccidental) según el conjunto de calibración.
- Normalización de texto configurable mediante el input `textnorm` (15 = `woitn`, 14 = `withitn`).
- Salida CTC con log-probabilidades por frame, apta para decodificación posterior (greedy o con modelo de lenguaje externo).
- Inferencia acelerada en GPU NVIDIA vía TensorRT con INT8 y FP16 habilitados simultáneamente.
- Inferencia en CPU estándar mediante ONNX Runtime sin dependencias de GPU.
- No dispone de tool calling, capacidades de agente ni multimodalidad más allá del audio de entrada.

## Casos de uso

- Transcripción de reuniones y notas de voz en producción: el modelo procesa audio Fbank y devuelve log-probabilidades CTC con baja latencia, adecuado para pipelines de subtitulado o actas automáticas en entornos multilingües.
- Subtitulado en directo para plataformas de vídeo: su naturaleza CTC no autorregresiva permite decodificación rápida por frames, lo que reduce la latencia frente a modelos encoder-decoder.
- Atención al cliente por voz: integrado en un pipeline ASR + NLU, el modelo transcribe consultas en mandarín, inglés o cantonés con detección automática de idioma, útil en centros de contacto de la región asiática.
- Despliegue en edge y CPU: al ejecutarse con `CPUExecutionProvider` en x86 y ARM, es apto para dispositivos sin GPU, como cajas de transcripción local o servidores de bajo coste.
- Servidores con GPU NVIDIA: la compilación como motor TensorRT INT8 con Tensor Cores permite alto throughput en GPUs A100, H100 o L4 para transcripción por lotes.
- Investigación en ASR multilingüe: la salida de log-probabilidades por frame facilita experimentar con decodificadores externos, modelos de lenguaje y comparativas de cuantización.
- Moderación y análisis de contenido audio: transcripción masiva de archivos para indexación, búsqueda y clasificación posterior en sistemas de compliance.

## Benchmarks y rendimiento

Evaluación de fidelidad frente al baseline FP32 sobre 100 clips independientes:

| Idioma / dialecto | Muestras | Similitud coseno | MAE | Concordancia top-1 por frame | Coincidencia exacta de frase |
|---|---:|---:|---:|---:|---:|
| Mandarín (zh) | 50 | 0,99509 | 4,22315 | 92,87% | 84,00% |
| Inglés (en) | 35 | 0,99542 | 4,49477 | 91,58% | 40,00% |
| Cantonés (yue) | 10 | 0,99166 | 3,71396 | 93,27% | 50,00% |
| Dialectos regionales (Chuan/KeSpeech) | 5 | 0,99354 | 4,51690 | 91,68% | 60,00% |
| Total ponderado | 100 | 0,99479 | 4,28198 | 92,40% | 64,00% |

Comparativa de tamaño:

| Variante | Archivos | Tamaño | Hardware objetivo |
|---|---|---|---|
| Baseline FP32 | model.onnx + model.onnx_data | 897,4 MB | Referencia / GPU de alta VRAM |
| INT8 dinámico (legacy) | model_int8.onnx | 241,0 MB | Solo CPU x86 (incompatible con TensorRT) |
| Este INT8 QDQ | model.onnx | 269,1 MB (-70%) | GPU TensorRT y CPU universal |

No se han publicado resultados de benchmarks estándar (WER sobre LibriSpeech, AISHELL, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el modelo INT8 QDQ ocupa 269,1 MB en disco; en GPU la huella es mínima (por debajo de 1 GB), aunque TensorRT puede reservar memoria adicional para el motor compilado.
- GPU recomendadas: NVIDIA A100, H100, L4 o T4 para TensorRT INT8; cualquier GPU NVIDIA con soporte de Tensor Cores para aprovechar la fusión.
- GPU de consumo: cabe holgadamente en RTX 3060, RTX 4060, RTX 4090 y similares, dado el reducido tamaño del modelo.
- Despliegue: ONNX Runtime con `TensorrtExecutionProvider` (INT8 + FP16) o `CPUExecutionProvider`; también compatible con CUDAExecutionProvider.
- Latencia y throughput: no disponibles en la información proporcionada; la arquitectura CTC no autorregresiva favorece baja latencia frente a modelos encoder-decoder.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| SenseVoiceSmall INT8 QDQ (este) | no disponible | Fbank 80-dim, T frames | zh, en, yue, ja, ko | funasr-model-license | ONNX INT8 QDQ |
| SenseVoiceSmall FP32 (base) | no disponible | Fbank 80-dim, T frames | zh, en, yue, ja, ko | funasr-model-license | ONNX FP32 (897,4 MB) |
| Whisper small | ~244 M | audio 30 s | multilingüe amplio | MIT | safetensors, GGUF, ONNX |
| Whisper large-v3 | ~1,55 B | audio 30 s | multilingüe amplio | MIT | safetensors, GGUF, ONNX |

Los datos de rendimiento comparativo entre estos modelos no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- La licencia funasr-model-license impone condiciones específicas; es necesario revisar el enlace de licencia antes de un uso comercial.
- El modelo es una cuantización: la coincidencia exacta de frase es del 64% global y solo del 40% en inglés, con discrepancias mayoritariamente homófonas, lo que puede afectar a tareas que exijan transcripción literal exacta.
- Solo cubre cinco idiomas y dialectos chinos; no soporta otras lenguas.
- No dispone de tool calling, agentes ni razonamiento multi-paso; es exclusivamente ASR.
- Al ser un modelo CTC, la puntuación y el formato dependen del decodificador y de la normalización de texto seleccionada.
- Riesgo de alucinación inherente a los modelos ASR en audio con ruido, solapamiento de hablantes o dominio muy distinto al de calibración.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del artefacto.
- Es necesario preprocesar el audio a características Kaldi Fbank de 80 dimensiones con la escala indicada; no acepta forma de onda directamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Serkan007/sensevoice-small-onnx-int8-qdq
- Modelo base: https://huggingface.co/FunAudioLLM/SenseVoiceSmall
- Licencia FunASR: https://github.com/modelscope/FunASR/blob/main/MODEL_LICENSE
- Repositorio FunASR: https://github.com/modelscope/FunASR
