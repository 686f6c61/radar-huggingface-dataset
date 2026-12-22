# NewComer00/PinyinASR-quant

## Resumen

PinyinASR-quant es un conjunto de variantes cuantizadas en formato ONNX del modelo PinyinASR v1.0.0, un sistema de reconocimiento automático de voz (ASR) de estilo SingingHuBERT con cabecera CTC orientado a la transcripción de pinyin chino sin tonos, tanto en habla como en canto. Lo publica el usuario NewComer00 en Hugging Face a partir del proyecto upstream Xiantaidu/PinyinASR, y su rasgo diferencial es que los modelos se ejecutan íntegramente en local con ONNX Runtime o ONNX Runtime Web (WASM), sin necesidad de backend.

El modelo recibe audio PCM mono a 16 kHz y devuelve logits sobre un vocabulario de 409 tokens (blank, unk y 407 sílabas de pinyin sin tono), con una resolución de 20 ms por frame gracias a un CNN de 7 capas con stride de 320 muestras. La variante recomendada, `model_int8_dq.onnx`, ocupa 97,94 MB (un 48,4 % menos que el FP16 original de 189,76 MB) y mantiene métricas idénticas de PER/SER en los conjuntos etiquetados evaluados. Es relevante para desarrolladores que necesitan ASR de pinyin ligero, desplegable en navegador o en dispositivos con recursos limitados, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HuBERT de estilo SingingHuBERT con cabecera CTC; CNN de 7 capas (stride 320 muestras a 16 kHz, 20 ms por frame) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada variable `float32[1, N]` a 16 kHz) |
| Tipos de cuantizacion | INT8 per-output-channel (MatMul y Conv con DequantizeLinear); 4-bit weight-only asimétrico (`MatMulNBits`, block_size 16 y 32) en variantes experimentales; FP16 original como referencia |
| Idiomas soportados | chino (zh), salida en pinyin sin tonos |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 17, `ai.onnx`; las variantes 4-bit usan además `com.microsoft::MatMulNBits`) |

## Arquitectura y entrenamiento

Se trata de un modelo de reconocimiento de voz con arquitectura HuBERT (referencia arXiv:1512.01882 en las etiquetas) y cabecera CTC, descrito en la model card como de estilo SingingHuBERT, pensado para reconocimiento de pinyin chino sin tonos en voz hablada y cantada. La entrada es `input_values` de tipo `float32[1, N]` con audio PCM mono a 16 kHz más una `attention_mask` `int64[1, N]` de unos; la salida son `logits` `float32[1, T, 409]` con `blank_id = 0` y 407 sílabas de pinyin sin tono. La resolución temporal es de 20 ms por frame, determinada por un CNN de 7 capas con stride de 320 muestras.

El proceso de cuantización parte del grafo FP16 upstream, que se promueve a FP32 (362 MB) manteniendo tokens idénticos en los clips de validación. La variante INT8 cuantiza por canal de salida los 74 pesos MatMul (`q = round(W / s)`, `s = max|W_col|/127`, `DequantizeLinear(axis=1)`) y los 8 pesos Conv (`DequantizeLinear(axis=0)`), dejando `feature_projection` y `lm_head` en FP32. Las variantes 4-bit aplican `MatMulNBits` asimétrico con block_size 16 o 32, mantienen las cabeceras en FP32 y cuantizan las Conv a INT8. No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Reconocimiento automático de voz en chino con salida en pinyin sin tonos (407 sílabas más blank y unk).
- Reconocimiento en canto (singing) además de habla, según la model card.
- Ejecución local con ONNX Runtime y ONNX Runtime Web (WASM), sin backend.
- Inferencia con entrada de longitud variable a 16 kHz mono.
- Cuantización INT8 casi sin pérdida y variantes 4-bit experimentales para entornos con restricciones de tamaño.
- Mapa opcional sílaba→fonema (`pinyin_to_phone.txt`) para postprocesado.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio más allá del ASR.

## Casos de uso

- Transcripción de pinyin en aplicaciones web: el modelo puede cargarse con ONNX Runtime Web (WASM) y ejecutarse en el navegador del usuario, sin enviar audio a un servidor, gracias a los 97,94 MB de la variante INT8.
- Reconocimiento de voz en dispositivos con recursos limitados: la variante INT8 reduce el tamaño un 48,4 % respecto al FP16 y aproximadamente a la mitad el RSS en ORT-Web, lo que facilita su despliegue en móviles o sistemas embebidos.
- Transcripción de canto para karaoke o aplicaciones musicales: el modelo está entrenado para canto además de habla, con un PER de 13,71 % en el conjunto de canto local evaluado.
- Generación de subtítulos o alineación de letras en pinyin: la resolución de 20 ms por frame permite alinear la salida con la línea temporal del audio.
- Sistemas de entrada por voz basados en pinyin: al emitir sílabas de pinyin sin tono, puede alimentar un motor de conversión pinyin→hanzi en pipelines de dictado.
- Evaluación y prototipado de ASR en entornos sin GPU: al ser modelos ONNX de menos de 100 MB, permiten experimentar con reconocimiento de pinyin en CPU o en navegador con una huella mínima.
- Procesado por lotes de audio en servidores ligeros: la variante INT8 mantiene métricas idénticas al FP16 en los conjuntos etiquetados (PER 6,88 % en THCHS-30 limpio), por lo que es adecuada para producción donde el tamaño y la carga importan.

## Benchmarks y rendimiento

Precisión en conjuntos etiquetados (PER = distancia de Levenshtein de sílabas de pinyin / sílabas de referencia; SER = fracción de enunciados con algún error):

| Modelo | Tamano | THCHS limpio PER | SER limpio | Exactos limpio | THCHS ruidoso 5 dB PER | SER ruidoso | Canto PER | SER canto |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| FP16 upstream (baseline) | 189,76 MB | 6,88 % | 83,3 % | 2/12 | 18,25 % | 100,0 % | 13,71 % | 100,0 % |
| `model_int8_dq.onnx` (recomendado) | 97,94 MB | 6,88 % | 83,3 % | 2/12 | 18,25 % | 100,0 % | 13,71 % | 100,0 % |
| `q4a_bs16.onnx` (experimental) | 76,75 MB | 7,25 % | 83,3 % | 2/12 | 22,63 % | 100,0 % | 15,32 % | 100,0 % |
| `q4a_bs32.onnx` (experimental) | 64,71 MB | 6,88 % | 83,3 % | 2/12 | 22,63 % | 100,0 % | 16,13 % | 100,0 % |

Consistencia en canto no etiquetado (MIR-1K-mini-4, frente a FP16):

| Modelo | Tamano | Delta-PER vs FP16 | Clips exactos | Concordancia argmax por frame | KL media |
|---|---:|---:|---:|---:|---:|
| FP16 upstream | 189,76 MB | 0,00 % | 4/4 | 100,000 % | 0,000000 |
| `model_int8_dq.onnx` | 97,94 MB | 0,00 % | 4/4 | 99,913 % | 0,000634 |
| `q4a_bs16.onnx` | 76,75 MB | 18,18 % | 1/4 | 99,001 % | 0,013032 |
| `q4a_bs32.onnx` | 64,71 MB | 21,21 % | 0/4 | 98,841 % | 0,018761 |

Los conjuntos evaluados son subconjuntos pequeños y fijos: THCHS-30 test-mini-12 (79,0 s, 276 sílabas de referencia), THCHS-30 noisy subset-6 (38,8 s, 137 sílabas), un par de canto chino local (58,8 s, 124 sílabas) y MIR-1K-mini-4 (22,8 s); en total 199,4 s evaluados por modelo. La sección de velocidad y memoria aparece truncada en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el tamaño del modelo (97,94 MB en INT8, 64,71 MB en la variante 4-bit más pequeña) permite inferencia en CPU sin GPU.
- GPU recomendadas: no disponible; al ser modelos ONNX de menos de 100 MB, no requieren GPU para funcionar.
- Cabe en GPU de consumo: sí, cualquier GPU de consumo actual puede alojarlo con holgura; también funciona en CPU y en navegador vía WASM.
- Opciones de despliegue: ONNX Runtime (CPU/GPU) y ONNX Runtime Web (WASM); las variantes 4-bit requieren soporte de `com.microsoft::MatMulNBits`.
- Latencia y throughput estimados: no disponible (la sección de velocidad y memoria de la model card está truncada en la información proporcionada; se indica que la variante INT8 tiene carga e inferencia más rápidas y aproximadamente la mitad de RSS en ORT-Web que el FP16).

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Rendimiento (THCHS limpio PER) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| FP16 upstream PinyinASR v1.0.0 | 189,76 MB | no disponible | 6,88 % | Apache 2.0 | No alojado en este repo |
| `model_int8_dq.onnx` (recomendado) | 97,94 MB | no disponible | 6,88 % | Apache 2.0 | Hugging Face |
| `q4a_bs16.onnx` (experimental) | 76,75 MB | no disponible | 7,25 % | Apache 2.0 | Hugging Face |
| `q4a_bs32.onnx` (experimental) | 64,71 MB | no disponible | 6,88 % | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos ASR comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta chino (zh) y produce pinyin sin tonos; no genera caracteres hanzi directamente.
- El SER es alto en los conjuntos evaluados (83,3 % en habla limpia, 100 % en ruido y canto), lo que indica que pocos enunciados salen sin ningún error de token, aunque el PER global sea moderado.
- Las variantes 4-bit experimentales muestran pérdida de precisión medible en habla ruidosa (PER 22,63 % frente a 18,25 %) y en canto (Delta-PER 18,18 % y 21,21 % frente a FP16), por lo que no se recomiendan para producción.
- Las variantes 4-bit requieren soporte del operador `com.microsoft::MatMulNBits`, lo que puede limitar su compatibilidad con algunos runtimes.
- Los benchmarks se basan en subconjuntos pequeños y fijos (199,4 s en total), por lo que la generalización a otros dominios no está garantizada.
- El modelo upstream no aloja el FP16 en este repositorio; la comparación con el baseline depende de los datos reportados.
- Riesgo de alucinación y sesgos: no se documentan en la información disponible.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de licencia.

## Enlaces

- Hugging Face: https://huggingface.co/NewComer00/PinyinASR-quant
- Repositorio upstream PinyinASR: https://github.com/Xiantaidu/PinyinASR
- Referencia arXiv (HuBERT): https://arxiv.org/abs/1512.01882
- Scripts de cuantización: `quantization/README.md` (en el repositorio del modelo)
- Harness de benchmarks: `benchmarks/README.md` (en el repositorio del modelo)
- Tablas de resultados: `benchmarks/results/benchmark_tables.md` (en el repositorio del modelo)
