# Younicorn/whisper-medium-ONNX

## Resumen

`Younicorn/whisper-medium-ONNX` es un repositorio de conversiones a ONNX del modelo de reconocimiento automático de voz `openai/whisper-medium` (769 millones de parámetros, arquitectura encoder-decoder transformer). Lo publica el usuario Younicorn y reúne en un único repositorio varias precisiones cuantizadas (fp16, int16, q4f16 y q4) con sus grafos y pesos externos (`*.onnx_data`), listas para cargarse desde cualquier runtime de ONNX Runtime: Python, C++, C#, transformers.js o el navegador vía WebGPU/WASM.

El problema que resuelve es el despliegue de Whisper medium en entornos donde no se dispone de PyTorch o donde el modelo original (unos 1,5 GB en fp16) resulta demasiado pesado: la variante `q4f16` ocupa 516 MB y rinde a 14,6 veces tiempo real en una RTX 4070 Ti, con un WER de 5,71 % en fleurs-en, mientras que `q4` baja a 613 MB y funciona íntegramente en CPU.

Su relevancia reciente radica en que el autor ha medido y publicado fidelidad (similitud coseno frente al grafo float32), WER, velocidad y memoria por precisión, y ha retirado las variantes que no aportaban calidad o rendimiento, lo que facilita la elección de precisión en producción. Además soporta más de 90 idiomas heredados de Whisper medium y se publica bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper medium) convertido a ONNX |
| Parametros totales | 769 M (heredados de openai/whisper-medium) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 segundos por segmento (caracteristica estandar de Whisper) |
| Tipos de cuantizacion | fp16, int16 (A16W8: activaciones int16, pesos int8), q4f16 (pesos 4 bits, computo float16), q4 (pesos 4 bits, computo float32) |
| Idiomas soportados | Más de 90 (en, zh, de, es, ru, ko, fr, ja, pt, tr, pl, ca, nl, ar, sv, it, id, hi, fi, vi, he, uk, el, ms, cs, ro, da, hu, ta, no, th, ur, hr, bg, lt, la, mi, ml, cy, sk, te, fa, lv, bn, sr, az, sl, kn, et, mk, br, eu, is, hy, ne, mn, bs, kk, sq, sw, gl, mr, pa, si, km, sn, yo, so, af, oc, ka, be, tg, sd, gu, am, yi, lo, uz, fo, ht, ps, tk, nn, mt, sa, lb, my, bo, tl, mg, as, tt, haw, ln, ha, ba, jw, su) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

Tabla de precisiones publicada por el autor (medida en una RTX 4070 Ti de 12 GB e Intel i7-8700K con ONNX Runtime 1.29):

| Precisión | Tamaño | Ejecuta en | Calidad (WER) | Fidelidad a fp32 | Velocidad | Memoria |
|---|---|---|---|---|---|---|
| `fp16` | 1.529 MB | GPU, CPU, WebGPU, WASM | fleurs-en 7,36 % · fleurs-fr 6,42 % · long-fr 10,26 % | 1,000 | 13,2× tiempo real (GPU) | 2.811 MB |
| `int16` | 1.199 MB | NPU, CPU, WebNN, WASM | no medida | 0,999 | no medida | no medida |
| `q4f16` | 516 MB | GPU, CPU, WebGPU, WASM | fleurs-en 5,71 % · fleurs-fr 6,34 % · long-fr 10,12 % | 0,993 | 14,6× tiempo real (GPU) | 1.795 MB |
| `q4` | 613 MB | CPU, WASM | fleurs-en 6,28 % · fleurs-fr 6,91 % · long-fr 7,57 % | 0,930 | 1,8× tiempo real | 2.037 MB |

## Arquitectura y entrenamiento

El modelo base `openai/whisper-medium` es un transformer encoder-decoder de 769 millones de parámetros entrenado por OpenAI sobre aproximadamente 680.000 horas de audio etiquetado, con una ventana de entrada de 30 segundos y tokenización multilingüe BPE. Este repositorio no reentrena el modelo: publica su exportación a formato ONNX con distintas precisiones, generadas a partir de un grafo float32 de referencia (que el autor no publica).

Las precisiones publicadas son `fp16` (pesos y cómputo float16), `int16` (activaciones int16 y pesos int8, A16W8), `q4f16` (pesos 4 bits con cómputo float16) y `q4` (pesos 4 bits con cómputo float32). El autor indica que las variantes que perdían calidad o no ganaban nada fueron eliminadas. Los grafos usan pesos externos en ficheros `*.onnx_data` y se cargan directamente con cualquier programa de ONNX Runtime, incluyendo onnxruntime-web 1.30 o posterior para WebGPU y WASM.

## Capacidades

- Reconocimiento automático de voz (ASR) multilingüe en más de 90 idiomas, incluyendo español, catalán, euskera y gallego.
- Transcripción de audio de larga duración mediante segmentación (el autor reporta WER de 10,26 % en long-fr con fp16 y 7,57 % con q4).
- Ejecución en múltiples backends: CUDA (GPU), CPU, WebGPU (navegador), WASM y, para `int16`, NPU y WebNN.
- Integración en el ecosistema ONNX Runtime: Python, C++, C#, transformers.js y onnxruntime-web.
- Funcionamiento en GPU de consumo gracias a la variante `q4f16` de 516 MB.
- Funcionamiento íntegramente en CPU con la variante `q4` (1,8× tiempo real).
- No se menciona soporte de tool calling, agentes, visión, modo de razonamiento ni otras capacidades distintas de ASR.

## Casos de uso

- Transcripción offline en aplicaciones de escritorio: empaquetar `q4f16` (516 MB) con ONNX Runtime en una app de escritorio permite transcribir reuniones o notas de voz sin depender de la nube ni de PyTorch.
- Transcripción en el navegador con WebGPU: cargar `fp16` o `q4f16` con `onnxruntime-web/webgpu` (1.30+) permite ofrecer dictado o subtitulado en cliente sin enviar audio a un servidor.
- Servidor de subtitulado en tiempo real: con 14,6× tiempo real en GPU, `q4f16` o `fp16` pueden procesar varios flujos de audio simultáneamente por GPU, útil para plataformas de contenido o videoconferencia.
- Transcripción de archivos masivos en CPU: la variante `q4` corre a 1,8× tiempo real en CPU, adecuada para pipelines batch como archivado de podcasts o digitalización de entrevistas sin GPU.
- Despliegue en dispositivos embebidos o NPU: la variante `int16` (A16W8) está orientada a NPU, CPU, WebNN y WASM, lo que facilita su uso en hardware con aceleradores de baja potencia.
- Aplicaciones de accesibilidad: subtítulos en directo para personas con discapacidad auditiva, ejecutables tanto en móvil/navegador (WASM/WebGPU) como en equipo de escritorio.
- Investigación sobre cuantización en ASR: dispersión de distintos niveles de precisión (fp16, int16, q4f16, q4) con métricas de fidelidad y WER permite estudiar el compromiso entre tamaño, memoria y calidad en Whisper medium.

## Benchmarks y rendimiento

Datos de calidad y fidelidad publicados por el autor (WER, menor es mejor; fidelidad es la similitud coseno frente a la salida float32):

| Precisión | fleurs-en WER | fleurs-fr WER | long-fr WER | Fidelidad | Velocidad | Memoria |
|---|---|---|---|---|---|---|
| fp16 | 7,36 % | 6,42 % | 10,26 % | 1,000 | 13,2× RT (GPU) | 2.811 MB |
| int16 | no medida | no medida | no medida | 0,999 | no medida | no medida |
| q4f16 | 5,71 % | 6,34 % | 10,12 % | 0,993 | 14,6× RT (GPU) | 1.795 MB |
| q4 | 6,28 % | 6,91 % | 7,57 % | 0,930 | 1,8× RT (CPU) | 2.037 MB |

No se han publicado resultados de benchmarks en la informacion disponible (no se reportan MMLU, HumanEval ni GSM8K, por tratarse de un modelo de ASR).

## Requisitos de hardware

- VRAM estimada por tamaño de peso: `q4f16` ~516 MB de pesos y 1.795 MB de proceso; `fp16` ~1.529 MB de pesos y 2.811 MB de proceso; `q4` ~613 MB de pesos y 2.037 MB de proceso; `int16` ~1.199 MB de pesos.
- GPU recomendadas: cualquiera con soporte CUDA o WebGPU puede ejecutar `q4f16` y `fp16`; la medición se hizo en una NVIDIA RTX 4070 Ti (12 GB). Una GPU de consumo con 4 GB o más de VRAM debería acomodar `q4f16`; con 2-3 GB `q4` en CPU es la alternativa.
- Cabe en GPU de consumo: sí, `q4f16` (cartografía ~1,8 GB de memoria de proceso) cabe en GPUs como RTX 3050, RTX 4060, RTX 4070 o superiores; `fp16` requiere ~2,8 GB de memoria de proceso.
- CPU: `q4` funciona en CPU con 1,8× tiempo real (medido en i7-8700K), y `int16` está orientado a CPU, NPU, WebNN y WASM.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), transformers.js, onnxruntime-web (WebGPU 1.30+ o WASM), WebNN/NPU para `int16`. No se mencionan otros runtimes como vLLM o llama.cpp, que no son aplicables a Whisper.
- Latencia y throughput: 13,2× tiempo real (fp16) y 14,6× tiempo real (q4f16) en RTX 4070 Ti; 1,8× tiempo real (q4) en i7-8700K.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto de audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Younicorn/whisper-medium-ONNX | Whisper medium en ONNX | 769 M | 30 s por segmento | >90 | Apache 2.0 | HF, ONNX Runtime |
| openai/whisper-medium | Whisper medium (PyTorch) | 769 M | 30 s por segmento | >90 | Apache 2.0 | HF |
| openai/whisper-large-v3 | Whisper large v3 | ~1.550 M | 30 s por segmento | >90 | MIT/Apache 2.0 (según publicación) | HF |
| openai/whisper-small | Whisper small | 244 M | 30 s por segmento | >90 | Apache 2.0 | HF |

Nota: los datos de la comparativa se basan en conocimiento general de las publicaciones de Whisper; salvo la primera fila, el resto no se aporta en la información recibida.

## Limitaciones y advertencias

- Riesgo de alucinación en ASR: Whisper puede inventar texto en segmentos con silencio, ruido de fondo o audio de baja calidad, especialmente en idiomas menos representados.
- Los WER publicados solo se han medido en inglés y francés (fleurs-en, fleurs-fr y long-fr); no hay métricas específicas de español ni del resto de idiomas.
- La variante `q4` reduce la fidelidad a 0,930 frente a float32, lo que implica una degradación apreciable en casos sensibles.
- El grafo float32 de referencia no se publica, por lo que no se puede reproducir la fidelidad frente a él en local.
- Con el import `onnxruntime-web` antiguo, algunos grafos `fp16` dan salidas incorrectas; hay que usar `onnxruntime-web/webgpu` 1.30 o posterior para WebGPU con `fp16`.
- La cuantización `int16` no tiene métricas de calidad, velocidad ni memoria publicadas.
- Los datos de velocidad y memoria dependen de la carga y del pool de memoria por defecto de ONNX Runtime; una batch mayor o el pool por defecto consume más.
- Licencia Apache 2.0: uso comercial permitido siempre que se mantenga la atribución; derivada de openai/whisper-medium.
- El repositorio pesa 14,3 GB (incluye todas las precisiones y pesos externos), lo que puede ser prohibitivo en descargas sin filtrar mediante patrones.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/whisper-medium-ONNX
- Modelo base: https://huggingface.co/openai/whisper-medium
- Repositorio ONNX Runtime: https://github.com/microsoft/onnxruntime
- onnxruntime-web (WebGPU): https://github.com/microsoft/onnxruntime/tree/main/js/web
- Transformers.js: https://github.com/huggingface/transformers.js
