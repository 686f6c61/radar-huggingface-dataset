# YamiSukkehirho/voxlock-distill

## Resumen

VoxLock-distill es una familia de variantes destiladas y cuantizadas de VoxLock, un modelo de aislamiento de voz objetivo (target-speaker extraction, TSE) orientado a llamadas telefónicas. El modelo original lo desarrolla arbazsiddiqui, y esta colección de variantes la publica YamiSukkehirho bajo licencia Apache 2.0. El objetivo es llevar el aislamiento de voz a CPUs Android de gama baja, reduciendo el coste computacional entre 4 y 20 veces respecto al VoxLock original en formato int8.

El modelo resuelve un problema concreto: aislar la voz del interlocutor principal en una grabación o flujo de audio donde hay ruido de fondo y otras voces. La arquitectura es una TSE-BSRNN (red recurrente con separación de bloques) más estrecha y superficial que el modelo profesor, destilada sobre llamadas de LibriSpeech y auriculares de AMI. Se distribuye en formato ONNX/ORT con múltiples niveles de cuantización y dos configuraciones de hop (128 y 256 muestras).

La relevancia actual está en el despliegue en dispositivo: los ficheros más pequeños ocupan apenas 3-8 MB para el bloque de chunk más unos 7-9 MB para el enrolamiento, con factores de tiempo real (RTF) que llegan a 0.012-0.05 en un solo hilo de Apple M4 Pro. Esto permite ejecutar aislamiento de voz en tiempo real en móviles sin GPU ni servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TSE-BSRNN (target-speaker extraction, block-based recurrent neural network), destilada |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa audio por chunks; ventana de chunk de 20, 40 u 80 ms) |
| Tipos de cuantizacion | int8, q8_mask, q8_mlp (MLP en int8), fp16 (enrolamiento) |
| Idiomas soportados | no disponible (el modelo opera sobre audio, no texto; evaluado con Parakeet TDT 0.6B v2 sobre Krisp) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX, ORT (onnxruntime optimizado para ARM), checkpoint torch (config.yaml + avg_model.pt) |

## Arquitectura y entrenamiento

El modelo es una red TSE-BSRNN: una arquitectura recurrente por bloques que recibe el audio de mezcla y un enrolamiento de la voz objetivo, y produce la señal aislada del hablante objetivo. Las variantes destiladas reducen el ancho (width) y el número de bloques respecto al profesor de 128×6, con configuraciones que van desde 64×4 hasta 24×2. Los modelos con HOP=256 usan tramas de 16 ms en lugar de 8 ms, lo que reduce a la mitad el trabajo por segundo de audio y baja la latencia algorítmica de 24 a 16 ms.

El entrenamiento se basa en destilación desde VoxLock sobre llamadas de LibriSpeech (CC-BY-4.0) y auriculares de AMI (CC-BY-4.0). El benchmark Krisp se usó únicamente para evaluación, no para entrenamiento. Los modelos con HOP=256 requieren el parche `code/voxlock_core_hop256.patch` para leer el HOP desde la carpeta del modelo, cargar ficheros `.ort` y fp16 de enrolamiento, y corregir la cobertura del último frame en `flush()`. Los modelos con hop 128 cargan en el paquete `voxlock` estándar y en sherpa-onnx.

## Capacidades

- Aislamiento de voz objetivo: extrae la voz del hablante enrolado a partir de una muestra de referencia.
- Procesamiento de audio a audio en tiempo real por chunks de 20, 40 u 80 ms.
- Enrolamiento de hablante mediante fichero fp16 separado (`enroll_fp16.onnx`).
- Ejecución en CPU sin GPU mediante onnxruntime nativo, con grafo preoptimizado para ARM.
- Múltiples perfiles de cuantización para equilibrar tamaño, velocidad y calidad (int8, q8_mask, q8_mlp).
- Dos modos de hop (128 y 256) para ajustar latencia y coste computacional.
- Compatibilidad con sherpa-onnx para los modelos de hop 128.
- Capacidades multilingües: no disponible (opera sobre señal de audio, no sobre texto).

## Casos de uso

- Aislamiento de voz en llamadas móviles: el modelo se integra en la app Android y procesa el audio del interlocutor en tiempo real con RTF inferior a 0.1 en un solo hilo, eliminando ruido de fondo y voces de terceros antes de la transcripción o la grabación.
- Transcripción previa a ASR en dispositivos de gama baja: usando `x11-fd48x3-h256` o `x17-fd32x2-h256` se reduce el coste y se mejora la tasa de error de palabra del sistema de reconocimiento posterior, con ficheros de chunk de 4-6 MB.
- Reuniones y videoconferencias: el enrolamiento por muestra de voz permite aislar al ponente principal en grabaciones de auriculares (dominio AMI) y reducir la fuga de voz de fondo.
- Preprocesado en pipelines de subtitulado: el modelo actúa como etapa previa a un transcriptor, reduciendo palabras transcritas de hablantes no objetivo (fuga de fondo de 0.98-2.21 palabras/min en las variantes x7).
- Aislamiento en dispositivos embebidos y wearables: las variantes `x21-fd24x2-h256` ocupan 3.3-4.4 MB de chunk y alcanzan RTF de 0.012-0.029, viables en CPUs de muy baja potencia.
- Evaluación y ajuste de modelos TSE: el checkpoint torch en formato wesep permite reentrenar o afinar las variantes sobre datos propios.
- Llamadas largas con múltiples frases de enrolamiento: la variante `x7-longcall-fd64x4-h256` reduce las frases del interlocutor descartadas en flujos largos y baja la fuga de fondo un tercio respecto a x7.

## Benchmarks y rendimiento

Resultados sobre el Krisp Voice Isolation Benchmark (265 grabaciones, transcripción con Parakeet TDT 0.6B v2, puntuación propia del benchmark). "vs int8" es la diferencia de WER pareada frente a VoxLock int8 con intervalo bootstrap del 95% agrupado por interlocutor. RTF medido en Apple M4 Pro, un hilo, onnxruntime nativo 1.31.1.

| Variante (carpeta) | width×blocks | hop | fichero chunk | MB (chunk + enroll) | WER % | vs int8 | fuga/min | RTF 20 ms | 40 ms | 80 ms | speed-up 20 ms |
|---|---|---|---|---|---|---|---|---|---|---|---|
| VoxLock publicado, `chunk_int8.onnx` (base) | 128×6 | 128 | — | 56.6 + 21.0 | 5.10 | — | 0.18 | 0.521 | 0.372 | 0.296 | ×1.0 |
| `teacher-q8` | 128×6 | 128 | `chunk_q8_mask.ort` | 24.3 + 10.9 | 5.08 | −0.02 [−0.21; +0.24] | 0.15 | 0.398 | 0.317 | 0.269 | ×1.3 |
| `teacher-q8` | 128×6 | 128 | `chunk_q8_mlp.ort` | 45.3 + 10.9 | 5.12 | +0.02 [−0.19; +0.27] | 0.16 | 0.435 | 0.278 | 0.201 | ×1.2 |
| `x5-fd64x4-h128` | 64×4 | 128 | `chunk_q8_mask.ort` | 7.6 + 8.7 | 5.33 | +0.23 [−0.28; +0.85] | 1.99 | 0.109 | 0.085 | 0.072 | ×4.8 |
| `x5-fd64x4-h128` | 64×4 | 128 | `chunk_q8_mlp.ort` | 11.0 + 8.7 | 5.12 | +0.01 [−0.41; +0.62] | 1.39 | 0.127 | 0.083 | 0.063 | ×4.1 |
| `x5-fd64x4-h128` | 64×4 | 128 | `chunk_int8.ort` | 15.8 + 8.7 | 5.12 | +0.01 [−0.35; +0.47] | 1.23 | 0.141 | 0.100 | 0.079 | ×3.7 |
| `x7-fd64x4-h256` | 64×4 | 256 | `chunk_int8.ort` | 15.8 + 8.7 | 5.14 | +0.03 [−0.35; +0.57] | 1.44 | 0.089 | 0.073 | 0.050 | ×5.9 |
| `x7-fd64x4-h256` | 64×4 | 256 | `chunk_q8_mask.ort` | 7.6 + 8.7 | 5.24 | +0.14 [−0.27; +0.68] | 1.83 | 0.071 | 0.056 | 0.043 | ×7.3 |
| `x7-fd64x4-h256` | 64×4 | 256 | `chunk_q8_mlp.ort` | 11.0 + 8.7 | 5.37 | +0.26 [−0.24; +0.94] | 2.21 | 0.070 | 0.065 | 0.044 | ×7.4 |
| `x7-longcall-fd64x4-h256` | 64×4 | 256 | `chunk_int8.ort` | 15.8 + 8.7 | 4.94 | −0.17 [−0.51; +0.23] | 0.98 | = x7 | = x7 | = x7 | ×5.9 |
| `x7-longcall-fd64x4-h256` | 64×4 | 256 | `chunk_q8_mlp.ort` | 11.0 + 8.7 | 5.03 | −0.08 [−0.37; +0.34] | 0.98 | = x7 | = x7 | = x7 | ×7.4 |
| `x11-fd48x3-h256` | 48×3 | 256 | `chunk_q8_mlp.ort` | 6.7 + 8.2 | 6.48 | +1.37 [+0.41; +2.59] | 6.85 | 0.048 | 0.037 | 0.034 | ×10.9 |
| `x11-fd48x3-h256` | 48×3 | 256 | `chunk_q8_mask.ort` | 5.3 + 8.2 | 6.75 | +1.64 [+0.58; +2.93] | 8.11 | 0.048 | 0.035 | 0.025 | ×10.9 |
| `x11-fd48x3-h256` | 48×3 | 256 | `chunk_int8.ort` | 9.9 + 8.2 | 7.01 | +1.91 [+0.84; +3.21] | 9.16 | 0.050 | 0.041 | 0.028 | ×10.4 |
| `x10-fd32x3-h128` | 32×3 | 128 | `chunk_int8.ort` | 5.9 + 7.7 | 12.13 | +7.02 [+4.47; +9.62] | 27.69 | 0.054 | 0.037 | 0.027 | ×9.6 |
| `x10-fd32x3-h128` | 32×3 | 128 | `chunk_q8_mlp.ort` | 4.5 + 7.7 | 12.54 | +7.44 [+4.91; +10.29] | 29.57 | 0.054 | 0.036 | 0.026 | ×9.6 |
| `x10-fd32x3-h128` | 32×3 | 128 | `chunk_q8_mask.ort` | 3.9 + 7.7 | 12.42 | +7.32 [+4.88; +10.05] | 28.95 | 0.051 | 0.036 | 0.027 | ×10.2 |
| `x17-fd32x2-h256` | 32×2 | 256 | `chunk_q8_mlp.ort` | 4.2 + 7.7 | 8.95 | +3.84 [+1.64; +6.54] | 15.07 | 0.031 | 0.022 | 0.015 | ×16.8 |
| `x17-fd32x2-h256` | 32×2 | 256 | `chunk_int8.ort` | 5.8 + 7.7 | 9.27 | +4.16 [+1.92; +6.58] | 16.36 | 0.030 | 0.023 | 0.015 | ×17.4 |
| `x17-fd32x2-h256` | 32×2 | 256 | `chunk_q8_mask.ort` | 3.8 + 7.7 | 9.80 | +4.70 [+2.25; +7.62] | 18.29 | 0.031 | 0.021 | 0.015 | ×16.8 |
| `x21-fd24x2-h256` | 24×2 | 256 | `chunk_int8.ort` | 4.4 + 7.4 | 14.38 | +9.27 [+6.15; +12.43] | 35.99 | 0.025 | 0.019 | 0.012 | ×20.8 |
| `x21-fd24x2-h256` | 24×2 | 256 | `chunk_q8_mlp.ort` | 3.5 + 7.4 | 14.56 | +9.46 [+6.47; +12.68] | 36.74 | 0.029 | 0.020 | 0.013 | ×18.0 |
| `x21-fd24x2-h256` | 24×2 | 256 | `chunk_q8_mask.ort` | 3.3 + 7.4 | 14.28 | +9.18 [+6.30; +12.31] | 35.99 | 0.029 | 0.019 | 0.012 | ×18.0 |

Recomendación del autor: empezar por `x7-longcall-fd64x4-h256`, que mantiene el grafo y la velocidad de x7 con WER 4.94 % frente a 5.14 % de x7 y un tercio menos de fuga de fondo, y descarta muchas menos frases del interlocutor en flujos largos con muestras de voz de varias frases. El x7 simple (`x7-fd64x4-h256`) ofrece el WER de VoxLock (5.14 % frente a 5.10 %, diferencia pareada +0.03, intervalo −0.35 a +0.57) a unas 6-7 veces la velocidad.

## Requisitos de hardware

- Inferencia en CPU: el modelo está diseñado para ejecutarse en CPU sin GPU mediante onnxruntime nativo, con grafos ORT preoptimizados para ARM.
- VRAM: no aplica; no requiere GPU.
- RAM estimada: los ficheros de chunk ocupan entre 3.3 y 45.3 MB y el enrolamiento entre 7.4 y 21 MB, por lo que el modelo cabe holgadamente en cualquier dispositivo móvil.
- GPUs recomendadas: no aplica para el caso de uso previsto; el autor no publica requisitos de GPU.
- Cabe en GPU de consumo: sí, aunque el diseño apunta a CPU; no se detallan requisitos de VRAM para aceleración por GPU.
- Opciones de despliegue: onnxruntime nativo (formatos `.ort` y `.onnx`), paquete Python `voxlock` (con parche para hop 256), sherpa-onnx (solo modelos hop 128), y binario de referencia `android/voxbench.cpp`.
- Latencia y throughput: RTF de 0.012 a 0.141 según variante y tamaño de chunk, medido en Apple M4 Pro con un solo hilo; los modelos x21 alcanzan RTF 0.012 con chunks de 80 ms.
- Latencia algorítmica: 16 ms para modelos con HOP=256 y 24 ms para HOP=128.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | WER (Krisp) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| VoxLock (original, int8) | TSE-BSRNN 128×6 | no disponible | chunk 20-80 ms | 5.10 % | no disponible en la información | HF `arbazsiddiqui/voxlock` |
| VoxLock-distill `x7-longcall` | TSE-BSRNN destilado 64×4 | no disponible | chunk 20-80 ms | 4.94 % | Apache 2.0 | HF `YamiSukkehirho/voxlock-distill` |
| VoxLock-distill `x17-fd32x2` | TSE-BSRNN destilado 32×2 | no disponible | chunk 20-80 ms | 8.95-9.80 % | Apache 2.0 | HF `YamiSukkehirho/voxlock-distill` |
| VoxLock-distill `x21-fd24x2` | TSE-BSRNN destilado 24×2 | no disponible | chunk 20-80 ms | 14.28-14.56 % | Apache 2.0 | HF `YamiSukkehirho/voxlock-distill` |

No se dispone en la información proporcionada de otros modelos TSE comparables con datos de benchmark equivalentes.

## Limitaciones y advertencias

- El modelo está especializado en aislamiento de voz sobre llamadas y auriculares; su rendimiento fuera de esos dominios (música, ruido industrial, reverberación fuerte) no está documentado.
- La fuga de voz de fondo crece de forma marcada en las variantes más pequeñas: de 0.98-2.21 palabras/min en x7 a 35.99-36.74 en x21, lo que puede degradar transcripciones posteriores.
- El WER empeora significativamente en las variantes más agresivas: x10 sube a 12.13-12.54 %, x21 a 14.28-14.56 % frente al 5.10 % del profesor.
- Los modelos con HOP=256 requieren aplicar el parche `code/voxlock_core_hop256.patch`; sin él no cargan en el paquete `voxlock` estándar ni en sherpa-onnx.
- Los modelos con hop 128 son los únicos compatibles con sherpa-onnx; los de hop 256 quedan limitados al flujo con parche.
- La latencia algorítmica de 16 ms (HOP=256) o 24 ms (HOP=128) debe tenerse en cuenta en aplicaciones de conversación en tiempo real.
- El modelo no procesa texto ni mantiene contexto lingüístico; no es un LLM y no ofrece tool calling ni razonamiento multi-paso.
- Los idiomas soportados no están documentados; la evaluación se hizo con un transcriptor concreto (Parakeet TDT 0.6B v2) sobre el benchmark Krisp.
- El repositorio tiene 0 descargas y 2 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las licencias de los datos de entrenamiento (LibriSpeech y AMI son CC-BY-4.0) y del modelo base.
- No se publican datos de sesgo ni de comportamiento con acentos, edades o géneros distintos a los del conjunto de evaluación.

## Enlaces

- Hugging Face: https://huggingface.co/YamiSukkehirho/voxlock-distill
- Modelo base en Hugging Face: https://huggingface.co/arbazsiddiqui/voxlock
- Repositorio del modelo original: https://github.com/arbazsiddiqui/voxlock
