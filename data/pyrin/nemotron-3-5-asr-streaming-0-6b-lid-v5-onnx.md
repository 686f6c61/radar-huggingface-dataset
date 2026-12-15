# PyRin/nemotron-3.5-asr-streaming-0.6b-lid-v5-onnx

## Resumen

Nemotron LID v5.0 (ONNX) es la exportacion autonoma a formato ONNX (FP32, opset 18) del modelo de identificacion de idioma hablado Nemotron LID v5.0, desarrollado por PyRin sobre la base del encoder de NVIDIA `nvidia/nemotron-3.5-asr-streaming-0.6b`. Su proposito es clasificar el idioma hablado en audio de entrada entre 100 idiomas, en modo offline o en streaming incremental con pasos de 200 ms, y ejecutarse sobre ONNX Runtime en multiples proveedores (CPU, CUDA, TensorRT, ROCm, DirectML, OpenVINO, CoreML, QNN, VitisAI).

El modelo se compone de dos grafos ONNX: un encoder causal FastConformer de 16 capas (1.632,9 MB, sin lookahead) con soporte de cache KV de 56 frames y caches Conv2d/Conv1d, y una cabeza clasificadora de atencion temporal dinamica de hasta 64 frames (15,0 MB) que emite probabilidades calibradas por temperatura para 100 clases y caracteristicas pooled para un modulo Rejector consciente de musica de fondo. La relevancia actual radica en que permite identificacion de idioma en tiempo real embebida, sin dependencia de PyTorch, con paridad numerica verificada frente al checkpoint original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder FastConformer causal de 16 capas (taps en capas 8/12/16, sin lookahead) + cabeza de atencion temporal dinamica de 64 frames |
| Parametros totales | No disponible explicitamente; el nombre del modelo indica 0.6B y el repo pesa 1,6 GB en FP32 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventanas de audio de 1 s offline; streaming incremental con cache KV de 56 frames y pasos de 200 ms; cabeza dinamica T = 1..64 frames (clamp para T > 64) |
| Tipos de cuantizacion | FP32 (exportacion ONNX opset 18); no se documentan otras precisiones en esta variante |
| Idiomas soportados | 100 idiomas hablados (multilingue) |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | ONNX (`encoder.onnx`, `head.onnx`) + `aux.safetensors` (0,15 MB) + `config.json` |

## Arquitectura y entrenamiento

La arquitectura es un encoder FastConformer causal de 16 capas con taps intermedios en las capas 8, 12 y 16, sin lookahead, disenado para operar en streaming con cache KV de 56 frames y caches de convolucion Conv2d/Conv1d. La cabeza clasificadora aplica atencion temporal dinamica sobre hasta 64 frames, admite longitudes T = 1..64 con un clamp sin ramas para T > 64, y produce dos salidas: probabilidades `probs [B, 100]` calibradas por temperatura y caracteristicas `pooled [B, 6144]` calculadas como media y desviacion tipica no ponderadas de los 13 frames finales (1,0 s), destinadas al Rejector consciente de musica de fondo.

Los datasets citados en la model card son `google/fleurs`, `TalTechNLP/voxlingua107_wds` y `edinburghcstr/edacc`. No se documentan en la informacion disponible el numero de tokens o horas de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO. La exportacion ONNX mantiene paridad numerica con el checkpoint PyTorch: para `head.onnx` en longitudes T = 1, 12, 13, 25, 50, 64 y 70, la diferencia maxima absoluta es <= 8,20e-08 en `probs` y <= 5,96e-08 en `pooled`; en `detect()` end-to-end (modos `adaptive`, `cached`, `strict`) la diferencia es <= 6,92e-07 (<= 1,42e-06 en clips cortos).

## Capacidades

- Identificacion de idioma hablado entre 100 idiomas con salida de etiqueta y confianza.
- Clasificacion offline sobre ventanas de 1 s y streaming incremental con pasos de 200 ms.
- Modos de deteccion `adaptive`, `cached` y `strict` en el motor `audio-stream-lid`.
- Modulo Rejector consciente de musica de fondo (BGM) mediante caracteristicas pooled de 13 frames.
- Sesgo de despliegue opcional (`language_bias`) para pares de idiomas casi identicos (por ejemplo, id/jw o hi/ur).
- Ejecucion sobre ONNX Runtime con multiples proveedores: CPU, CUDA, TensorRT, ROCm, MIGraphX, DirectML, OpenVINO/Intel NPU, CoreML, QNN y VitisAI.
- No es un modelo generativo: no realiza transcripcion, traduccion ni generacion de texto; su tarea es clasificacion de audio (`audio-classification`).

## Casos de uso

- Enrutamiento automatico de llamadas en centralitas: el modelo clasifica el idioma del hablante en ventanas de 1 s o en streaming de 200 ms para dirigir la llamada al agente o al modelo ASR adecuado, sin cargar un stack PyTorch.
- Deteccion de idioma previa a ASR en pipelines de transcripcion: selecciona el modelo de reconocimiento de voz correcto entre 100 idiomas antes de transcribir, reduciendo errores de decodificacion.
- Subtitulado y traduccion en directo: la salida incremental con eventos `end`/`language`/`reason` permite cambiar de idioma de traduccion sobre la marcha en retransmisiones multilingues.
- Analisis de contenido audiovisual: clasificacion de grandes volumenes de audio (podcasts, archivos de archivo) por idioma para indexacion y cumplimiento normativo, aprovechando la ejecucion en CPU via ONNX Runtime.
- Despliegue en dispositivos embebidos y NPU: el export ONNX con soporte de OpenVINO/Intel NPU, CoreML, QNN y VitisAI permite identificar idioma en local sin GPU dedicada.
- Filtrado de idioma en plataformas de atencion al cliente: combinado con `language_bias`, desambigua pares cercanos (id/jw, hi/ur) para aplicar politicas o asignar colas por idioma.
- Monitorizacion de calidad en tiempo real: el Rejector consciente de BGM evita falsos positivos cuando hay musica de fondo, util en entornos de call center o grabaciones con fondo musical.

## Benchmarks y rendimiento

Los benchmarks son identicos a los del checkpoint `PyRin/nemotron-3.5-asr-streaming-0.6b-lid-v5` segun la model card:

| Benchmark | Resultado |
|---|---|
| CV22 Pure Cross-Corpus Major-17 | 90,18% |
| FLEURS 82 idiomas no ingleses | 87,82% |
| Clean EdAcc 198 L2 English | 93,43% |

No se han publicado en la informacion disponible resultados adicionales (por ejemplo, MMLU, HumanEval o GSM8K), que no aplican a un modelo de clasificacion de audio.

## Requisitos de hardware

- VRAM estimada: el repo pesa 1,6 GB en FP32; en inferencia el encoder (1.632,9 MB) y la cabeza (15,0 MB) se cargan en memoria, por lo que se requiere aproximadamente 1,7 GB de RAM/VRAM en FP32, mas el overhead del runtime.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para FP32; el modelo esta pensado para ejecutarse tambien en CPU, por lo que no exige A100/H100.
- Cabe en GPU de consumo: si, en cualquier GPU consumer con >= 2 GB (por ejemplo, GTX 1650, RTX 3050, RTX 4090) o incluso en CPU.
- Opciones de despliegue: ONNX Runtime con proveedores CPU, CUDA, TensorRT, ROCm, MIGraphX, DirectML, OpenVINO/Intel NPU, CoreML, QNN, VitisAI; motor `audio-stream-lid` (Rust/Python) con `backend="ort"`.
- Latencia y throughput: no disponibles de forma explicita; el streaming procesa pasos de 200 ms con cache KV de 56 frames, lo que sugiere latencia por debajo de ese intervalo en hardware adecuado, pero no se publican cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron LID v5.0 ONNX (este) | ~0.6B (1,6 GB FP32) | 1 s offline; streaming 200 ms; cabeza T = 1..64 | CV22 90,18%; FLEURS 87,82%; EdAcc 93,43% | OpenMDW-1.1 | Hugging Face, ONNX Runtime |
| PyRin/nemotron-3.5-asr-streaming-0.6b-lid-v5 (PyTorch/Candle) | ~0.6B | Identico | Identico | OpenMDW-1.1 | Hugging Face |
| nvidia/nemotron-3.5-asr-streaming-0.6b (base) | ~0.6B | No disponible | No disponible | No disponible en la informacion | Hugging Face |

No se dispone en la informacion proporcionada de otros modelos comparables de identificacion de idioma hablado con datos verificables.

## Limitaciones y advertencias

- Es un modelo de clasificacion de audio, no generativo: no transcribe, traduce ni genera texto.
- Riesgo de confusion entre pares de idiomas casi identicos (por ejemplo, id/jw o hi/ur); la model card recomienda usar `language_bias` como prior de despliegue.
- La ventana offline es de 1 s y la cabeza admite hasta 64 frames con clamp para T > 64; clips muy cortos pueden reducir la fiabilidad (la paridad numerica empeora ligeramente en clips cortos: <= 1,42e-06).
- Presencia de musica de fondo: el modulo Rejector mitiga el problema, pero no se documentan tasas de error especificas en ese escenario.
- Solo se exporta en FP32; no se documentan variantes cuantizadas (INT8, FP16) en esta carpeta, lo que limita el ahorro de memoria en dispositivos muy restringidos.
- Licencia OpenMDW-1.1: deben revisarse las condiciones de uso comercial y las obligaciones de atribucion en `LICENSE` y `NOTICE` antes de desplegar en produccion.
- No se documentan sesgos especificos por idioma, acento o dominio en la informacion disponible.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en produccion.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/PyRin/nemotron-3.5-asr-streaming-0.6b-lid-v5-onnx
- Checkpoint PyTorch/Candle base: https://huggingface.co/PyRin/nemotron-3.5-asr-streaming-0.6b-lid-v5
- Modelo base NVIDIA: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b
- Motor Rust/Python `audio-stream-lid`: https://github.com/PyRin-c/audio-stream-lid
- Model card en japones: https://huggingface.co/PyRin/nemotron-3.5-asr-streaming-0.6b-lid-v5-onnx/blob/main/README.ja.md
- Licencia OpenMDW-1.1: https://huggingface.co/PyRin/nemotron-3.5-asr-streaming-0.6b-lid-v5-onnx/blob/main/LICENSE
