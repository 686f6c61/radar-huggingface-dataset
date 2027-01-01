# Younicorn/whisper-large-v3-ONNX

## Resumen
whisper-large-v3-ONNX es una conversión a formato ONNX del modelo de reconocimiento automático de voz openai/whisper-large-v3, publicada por el usuario Younicorn. El repositorio reúne en un único lugar los grafos ONNX de todos los componentes del modelo en cuatro precisiones distintas (fp16, q8f16, q4f16 y q4), junto con sus pesos externos en ficheros `*.onnx_data`, de modo que cualquier programa que use ONNX Runtime (Python, C++, C#, transformers.js) pueda cargarlos directamente.

El modelo base Whisper large-v3 es un transformer encoder-decoder de aproximadamente 1.550 millones de parámetros entrenado por OpenAI para transcripción y traducción de audio multilingüe. Esta versión cuantizada reduce el tamaño de los pesos hasta 979 MB en q4f16, lo que permite ejecutar transcripción de voz en GPU de consumo, CPU e incluso navegador mediante WebGPU o WASM.

Su relevancia actual radica en que facilita el despliegue de Whisper large-v3 fuera de los entornos habituales de PyTorch: aplicaciones web en el navegador, servicios en C#/C++ o dispositivos con recursos limitados, manteniendo una fidelidad muy alta respecto al grafo float32 de referencia (similitud coseno entre 0,966 y 0,999 según la precisión).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3) |
| Parametros totales | Aproximadamente 1.550 millones (modelo base whisper-large-v3) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 segundos por segmento (Whisper) |
| Tipos de cuantizacion | fp16, q8f16 (8 bits, computo float16), q4f16 (4 bits, computo float16), q4 (4 bits, computo float32) |
| Idiomas soportados | 99 idiomas listados en la model card (en, zh, de, es, ru, ko, fr, ja, pt, tr, pl, ca, nl, ar, sv, it, id, hi, fi, vi, he, uk, el, ms, cs, ro, da, hu, ta, no, th, ur, hr, bg, lt, la, mi, ml, cy, sk, te, fa, lv, bn, sr, az, sl, kn, et, mk, br, eu, is, hy, ne, mn, bs, kk, sq, sw, gl, mr, pa, si, km, sn, yo, so, af, oc, ka, be, tg, sd, gu, am, yi, lo, uz, fo, ht, ps, tk, nn, mt, sa, lb, my, bo, tl, mg, as, tt, haw, ln, ha, ba, jw, su) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento
La arquitectura corresponde a Whisper large-v3 de OpenAI: un transformer encoder-decoder con atención estándar, diseñado para recibir espectrogramas log-Mel de audio de 30 segundos y generar tokens de texto. El modelo soporta transcripción en el idioma de entrada y traducción al inglés, e incluye tokens especiales para control de idioma y tareas.

Esta publicación no aporta detalles propios sobre el entrenamiento: no se indica el número de tokens, la composición del dataset ni si hubo fases de RLHF o DPO. La única información técnica propia del repositorio es el proceso de conversión a ONNX y cuantización, junto con las mediciones de fidelidad y velocidad realizadas sobre una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29.

## Capacidades
- Transcripción automática de voz (ASR) en 99 idiomas.
- Traducción de audio a inglés (capacidad heredada de Whisper large-v3).
- Reconocimiento de voz de larga duración mediante segmentación en ventanas de 30 segundos.
- Ejecución en GPU con CUDA, en CPU, y en navegador mediante WebGPU o WASM con onnxruntime-web 1.30 o posterior.
- Integración directa con ONNX Runtime desde Python, C++, C# y transformers.js.
- Cuantización seleccionable por precisión, permitiendo equilibrar tamaño, velocidad y calidad según el entorno.
- No dispone de tool calling, modo de razonamiento ni capacidades de visión o audio generativo: es un modelo exclusivamente de reconocimiento de voz.

## Casos de uso
- Transcripción de reuniones en el navegador: usando la variante q4f16 (979 MB) con onnxruntime-web 1.30 y WebGPU, una aplicación web puede transcribir audio sin enviar datos a un servidor, con una velocidad de 12,4x tiempo real en GPU.
- Servicio de subtitulado en backend C# o C++: los grafos ONNX se cargan directamente en aplicaciones nativas sin dependencia de PyTorch, con la variante q8f16 (1.713 MB) que mantiene fidelidad 0,999 y WER de 4,90 % en fleurs-en.
- Transcripción en CPU sin GPU: la variante q4 (1.085 MB) está pensada para CPU y WASM, ejecutándose a velocidad 1,0x tiempo real con WER de 4,88 % en fleurs-en.
- Procesamiento de audio de larga duración: la medición "long-fr" (WER de 8,15 % en fp16 y 8,50 % en q4f16) demuestra el uso en grabaciones extensas segmentadas en bloques de 30 segundos.
- Aplicaciones de accesibilidad offline: la variante q4 en WASM permite transcripción local en dispositivos sin GPU ni conexión a internet.
- Pipelines multilingües de atención al cliente: con soporte para 99 idiomas y detección automática de idioma de Whisper, se puede transcribir audio en varios idiomas desde un mismo despliegue ONNX.
- Integración en entornos embebidos o edge: el tamaño reducido de q4f16 (979 MB) y la memoria de proceso de 2.909 MB en carga ligera permiten desplegar en equipos con 4 GB de RAM dedicada a la aplicación.

## Benchmarks y rendimiento
Datos propios del repositorio (medidos en una NVIDIA RTX 4070 Ti de 12 GB y un Intel i7-8700K con ONNX Runtime 1.29):

| Precision | Tamano | Calidad (WER) | Fidelidad vs float32 | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 3.089 MB | fleurs-en 6,72 %; fleurs-fr 3,52 %; long-fr 8,15 % | 0,999 | 11,5x tiempo real (GPU) | 5.275 MB |
| q8f16 | 1.713 MB | fleurs-en 4,90 %; fleurs-fr 3,90 %; long-fr 8,28 % | 0,999 | 12,9x tiempo real (GPU) | 3.791 MB |
| q4f16 | 979 MB | fleurs-en 5,18 %; fleurs-fr 4,02 %; long-fr 8,50 % | 0,994 | 12,4x tiempo real (GPU) | 2.909 MB |
| q4 | 1.085 MB | fleurs-en 4,88 %; fleurs-fr 4,17 %; long-fr 7,62 % | 0,966 | 1,0x tiempo real | 3.221 MB |

La fidelidad es la similitud coseno de las salidas frente al grafo float32 sobre entradas reales (1 = idénticas). La velocidad y la memoria de q4 solo se midieron en CPU. En el repositorio no se publican resultados de benchmarks comparativos con otros modelos (MMLU, HumanEval u otros no aplican al ser un modelo ASR), únicamente las métricas WER anteriores.

## Requisitos de hardware
- VRAM / memoria de proceso en carga ligera: 5.275 MB para fp16, 3.791 MB para q8f16, 2.909 MB para q4f16 y 3.221 MB para q4 (esta última medida en CPU). La model card advierte que lotes más grandes o el pool de memoria por defecto de ONNX Runtime consumen más.
- GPU recomendadas: la referencia de medición es una NVIDIA RTX 4070 Ti de 12 GB con CUDA. Cualquier GPU con soporte de CUDA y al menos 6 GB de VRAM puede ejecutar las variantes con cómputo float16.
- Ejecución en GPU de consumo: sí; la RTX 4070 Ti (12 GB) ejecuta las cuatro variantes; q4f16 (979 MB de pesos) es la más adecuada para GPU con 4-6 GB de VRAM.
- Navegador: WebGPU requiere onnxruntime-web 1.30 o posterior y `executionProviders: ["webgpu"]`; WASM funciona desde ambas importaciones de onnxruntime-web.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), transformers.js, onnxruntime-web (WebGPU/WASM). No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: 11,5x tiempo real (fp16), 12,9x (q8f16) y 12,4x (q4f16) en GPU; 1,0x tiempo real en CPU para q4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana de audio | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-large-v3-ONNX (este) | ~1.550 M | 30 s por segmento | ONNX (fp16, q8, q4) | Apache 2.0 | Hugging Face, 97 descargas |
| openai/whisper-large-v3 (base) | ~1.550 M | 30 s por segmento | PyTorch / safetensors | Apache 2.0 | Hugging Face (modelo original) |

No se dispone de información en la búsqueda sobre otros modelos ASR comparables en formato ONNX cuantizado; por tanto, la comparativa se limita al modelo original frente a su conversión. Las ventajas de esta versión son la portabilidad a ONNX Runtime, navegador y entornos nativos, y la reducción de tamaño hasta 979 MB en q4f16; la desventaja es que no publica los grafos float32 de referencia.

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan en la información disponible; hereda los sesgos del modelo base Whisper large-v3.
- Riesgo de alucinación: Whisper puede generar texto plausible en silencios o audio ruidoso; la model card no aborda este punto, pero es una limitación conocida del modelo base.
- Restricciones de idioma: la ventana de audio es de 30 segundos por segmento; los audios largos deben dividirse, lo que puede degradar la calidad en los cortes.
- Calidad por precisión: q4 reduce la fidelidad a 0,966 frente a float32; para aplicaciones críticas se recomienda q8f16 o fp16 (fidelidad 0,999).
- Restricciones de licencia: Apache 2.0, uso comercial permitido; cualquier redistribución debe mantener la licencia.
- Caveat de producción: los grafos float32 de referencia no se publican; la fidelidad se mide contra ellos pero no están disponibles para verificación independiente.
- En navegador, la importación antigua de `onnxruntime-web` no carga las capas de 8 bits (q8f16) y algunos grafos fp16 dan salidas incorrectas; es obligatorio onnxruntime-web 1.30 o posterior para WebGPU.
- Memoria: las mediciones son en carga ligera; un lote mayor o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.

## Enlaces
- Hugging Face: https://huggingface.co/Younicorn/whisper-large-v3-ONNX
- Modelo base: https://huggingface.co/openai/whisper-large-v3
- Repositorio del modelo: no disponible (no se enlaza)
- Paper de Whisper: no disponible en la información proporcionada
- Demo: no disponible
