# ramy4r/moonshine-tiny-weight-surgery-onnx

## Resumen

Moonshine Tiny Weight-Space Surgery (ONNX) es una variante optimizada del modelo de reconocimiento automático del habla Moonshine Tiny, publicada por el usuario ramy4r y distribuida en formato ONNX Runtime. El modelo toma como base `UsefulSensors/moonshine-tiny` y la conversión oficial `onnx-community/moonshine-tiny-ONNX`, y aplica una serie de ediciones directas sobre los pesos y los grafos ONNX (sin reentrenamiento) para resolver un problema concreto: la cuantización INT8 uniforme del encoder original colapsa la precisión (21,5 %–100 % WER) por culpa de valores atípicos en el bloque convolucional de audio.

La propuesta es relevante para despliegues en el borde (edge AI): reorganiza la cuantización para mantener las convoluciones en FP32 y cuantizar solo las matrices del transformer, simplifica los grafos de prefill y de decodificación paso a paso, integra un `lm_head` INT8 sin sobrecarga, elimina 5.053 tokens no latinos muertos y poda 12 salidas KV redundantes. Según el autor, esto logra un factor de tiempo real de hasta 56,1× en una CPU de portátil de 15 W con el 50 % de la CPU limitada, con un WER de 0,73 %–1,29 % en sus clips de prueba.

El modelo está orientado exclusivamente al inglés (alfabeto latino), tiene licencia MIT y se distribuye como un repositorio de 0,1 GB con inferencia propia independiente (`inference.py`), ya que no es un modelo "drop-in" compatible con los grafos fusionados de Optimum o Transformers.js.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red tipo Moonshine Tiny (stem convolucional de audio + encoder/decoder transformer autorregresivo); grafos ONNX planos: encoder, prefill y paso de decodificación |
| Parámetros totales | No disponible (tamaño del repo: 0,1 GB; encoder INT8 selectivo de 13,00 MB; decoder prefill 27,74 MB; decoder step 26,73 MB) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | INT8 selectivo (convoluciones en FP32 + MatMul del transformer en QUInt8), `MatMulInteger` para `lm_head` |
| Idiomas soportados | Inglés (alfabeto latino únicamente) |
| Licencia | MIT |
| Formato de pesos | ONNX (`.onnx`) + `vocab_remap.npy` + `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Moonshine Tiny: un stem convolucional que procesa el audio y un encoder/decoder transformer encargado de la transcripción. Sobre esa base, esta versión no reentrena, sino que aplica cirugía de espacio de pesos y de grafos ONNX en cuatro pasos: (1) cuantización INT8 selectiva del encoder, dejando `conv1`/`conv2`/`conv3` en FP32 para evitar los picos atípicos de activación (20,53× en `conv2` y 29,43× en `conv3`) y cuantizando dinámicamente a QUInt8 las capas `MatMul` del transformer; (2) desenrollado del control dinámico `optimum::if` en dos grafos estáticos dedicados, `decoder_prefill_surgical.onnx` y `decoder_step_exact13.onnx`; (3) sustitución del cuello de botella por token `Transpose (9,4 MB) + DequantizeLinear (37,7 MB)` por un `MatMulInteger` pretraspuesto, junto con la eliminación de 5.053 tokens no latinos del `lm_head` (de 32.768 a 27.715 salidas, con remapeo mediante `vocab_remap.npy`); y (4) poda de 12 salidas `present.0..5.encoder.key/value` redundantes en el grafo de decodificación paso a paso (de 25 a 13 salidas), ya que las K/V de atención cruzada son constantes tras el prefill.

Los datos de entrenamiento originales (número de tokens, composición del dataset y uso de RLHF/DPO) no están disponibles en la información proporcionada. El autor documenta además varios enfoques descartados por degradar la precisión sin reentrenamiento: enrutamiento cortical `lm_head` por k-means esférico (WER 5,6 %–27,7 %), reescritura FP32 del `lm_head` con K_c = 64/64 (0,73 % → 4,38 % WER), poda de canales SwiGLU del FFN (WER 9,4 %–20,4 %) y decodificación lookahead con el mismo modelo (no reduce pasos y añade latencia).

## Capacidades

- Reconocimiento automático del habla (ASR) en inglés con salida de texto.
- Inferencia sobre CPU en ONNX Runtime (`CPUExecutionProvider`), diseñada para dispositivos de bajo consumo.
- Ejecución con grafos estáticos planos y control de paralelismo por hilos y procesos (workers/threads).
- Salida bit a bit idéntica a la variante quirúrgica de 25 salidas tras la poda a 13 salidas.
- Soporte únicamente de caracteres latinos: los 5.053 tokens no latinos se eliminan del `lm_head`.
- No se documentan capacidades de razonamiento, código, matemáticas, visión, audio bidireccional, tool calling, agentes ni modo de pensamiento.

## Casos de uso

- Transcripción en el borde en portátiles o dispositivos de 15 W: el modelo alcanza entre 48× y 56,1× tiempo real con dos procesos y un hilo por proceso en un Intel i5-8350U, lo que permite transcribir en tiempo real sin GPU.
- Subtitulado local de grabaciones en inglés: el pipeline `inference.py` acepta WAV mono a 16 kHz (convertible con ffmpeg) y devuelve texto y tiempos, adecuado para generar transcripciones de clips sin enviar audio a la nube.
- Aplicaciones de accesibilidad en tiempo real: dictado y transcripción de voz en equipos sin tarjeta gráfica, donde un modelo INT8 de 13 MB de encoder cabe fácilmente en memoria y responde con baja latencia.
- Procesado por lotes en servidores sin GPU: al ejecutarse en ONNX Runtime sobre CPU, se pueden lanzar múltiples workers para transcribir archivos cortos en paralelo.
- Integración en herramientas de desarrollo de escritorio: el runner independiente (`inference.py`, ~7 KB) y las dependencias mínimas (numpy, onnxruntime, scipy, tokenizers, huggingface_hub) facilitan empaquetarlo en aplicaciones locales multiplataforma.
- Prototipado e investigación en compresión de modelos: sirve como referencia reproducible de cirugía de pesos ONNX (cuantización selectiva, poda de tokens y de salidas) con métricas comparadas frente a la línea base.

## Benchmarks y rendimiento

Hardware: Intel Core i5-8350U (4C/8T, 15 W TDP), 15,8 GB de RAM, Windows. Runtime: ONNX Runtime 1.29.0 con `CPUExecutionProvider` y `ORT_ENABLE_ALL`. Audio: dos clips sintéticos limpios de TTS en inglés (`seen_104s`: 104,12 s, 233 palabras; `unseen_67s`: 67,00 s, 137 palabras).

| Variante | Hilos / límite | `seen_104s` tiempo | `seen_104s` velocidad | `seen_104s` WER | `unseen_67s` tiempo | `unseen_67s` velocidad | `unseen_67s` WER |
|---|---|---|---|---|---|---|---|
| Upstream HF `encoder_int8` + `merged_int8` | 4 hilos | 14,25 s | 7,3× RT | 21,46 % (roto) | — | — | — |
| Línea base híbrida (encoder FP32 + decoder INT8 fusionado) | 4 hilos | 6,55 s | 15,9× RT | 1,29 % | 3,83 s | 17,5× RT | 2,19 % |
| Quirúrgica (encoder INT8 selectivo + decoder plano, 25 salidas) | 4 hilos | 3,67 s | 28,4× RT | 1,29 % | 2,15 s | 31,1× RT | 0,73 % |
| Este repositorio (Exact-13, 2 núcleos, mediana de 3 ejecuciones) | 2×1 hilo (50 % CPU) | 2,170 s | 48,0× RT | 1,29 % | 1,195 s | 56,1× RT | 0,73 % |

No se han publicado resultados de benchmarks en conjuntos estándar como LibriSpeech, Common Voice o AMI.

## Requisitos de hardware

- VRAM: no aplica; el modelo está diseñado para ejecutarse en CPU con ONNX Runtime.
- Tamaño de artefactos: encoder selectivo de 13,00 MB, decoder prefill de 27,74 MB, decoder step de 26,73 MB, `vocab_remap.npy` de 0,11 MB, tokenizer de 3,76 MB; repositorio total de 0,1 GB.
- CPU de referencia del autor: Intel Core i5-8350U (4C/8T, 15 W), 15,8 GB de RAM, Windows; con 2 workers de 1 hilo (50 % de CPU) se obtiene 48,0×–56,1× tiempo real.
- GPU recomendadas: no disponibles; no se documenta ruta GPU.
- Despliegue: ONNX Runtime 1.29.0 con `CPUExecutionProvider`; no es compatible como modelo fusionado de Optimum o Transformers.js; requiere `inference.py` o adaptar el bucle de sesiones prefill/step. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia estimada (mediana de 3 ejecuciones en la CPU de referencia): 2,170 s para 104,12 s de audio y 1,195 s para 67,00 s de audio.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Moonshine Tiny cirugía de pesos ONNX) | No disponible (artefactos de 13,00 + 27,74 + 26,73 MB) | No disponible | 48,0×–56,1× RT en CPU de 15 W; WER 0,73 %–1,29 % en clips TTS propios | MIT | Hugging Face (repo de 0,1 GB) |
| `onnx-community/moonshine-tiny-ONNX` (upstream INT8) | No disponible | No disponible | 7,3× RT con 4 hilos; WER 21,46 % (colapso por cuantización) | MIT (según modelo base) | Hugging Face |
| `UsefulSensors/moonshine-tiny` (base) | No disponible | No disponible | No hay cifras en la información proporcionada | MIT (según model card) | Hugging Face |

## Limitaciones y advertencias

- Solo inglés y alfabeto latino: se eliminaron 5.053 tokens no latinos del `lm_head` (32.768 → 27.715), por lo que no puede emitir caracteres no latinos.
- Los resultados de WER y latencia se midieron en dos clips sintéticos limpios de TTS en inglés; no se han evaluado en corpus reales con ruido como LibriSpeech, Common Voice o AMI. Cabe esperar un WER mayor con acentos, reverberación o múltiples hablantes, similar al comportamiento de Moonshine Tiny base.
- No es un modelo reemplazable directamente en Optimum o Transformers.js: requiere los grafos planos y `vocab_remap.npy` con el bucle de sesiones de `inference.py`.
- La cuantización INT8 del encoder original del upstream produce un colapso grave de precisión (21,46 % WER); usar esa variante sin la cirugía descrita es un riesgo en producción.
- Riesgo de alucinación en ASR: no disponible como métrica específica; no se documentan sesgos conocidos del modelo base en la información proporcionada.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones y atribuciones de los modelos base (`UsefulSensors/moonshine-tiny` y `onnx-community/moonshine-tiny-ONNX`).
- Repositorio de autor individual con 0 descargas y 0 likes en el momento de la consulta; madurez y mantenimiento no verificables.

## Enlaces

- Hugging Face: https://huggingface.co/ramy4r/moonshine-tiny-weight-surgery-onnx
- Modelo base: https://huggingface.co/UsefulSensors/moonshine-tiny
- Conversión ONNX de referencia: https://huggingface.co/onnx-community/moonshine-tiny-ONNX
- Resultado de búsqueda web no relacionado con el modelo (estadísticas deportivas): https://www.pro-football-reference.com/players/R/RodgAa00.htm
