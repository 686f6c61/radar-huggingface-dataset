# Younicorn/whisper-small-ONNX

## Resumen

Younicorn/whisper-small-ONNX es una colección de grafos ONNX cuantizados del modelo openai/whisper-small, un sistema de reconocimiento automático del habla (ASR) basado en la arquitectura encoder-decoder Transformer de OpenAI. El repositorio empaqueta en un único lugar varias precisiones numéricas (`fp16`, `q8f16` e `int16`) con pesos externos (`*.onnx_data`), de modo que cualquier programa compatible con ONNX Runtime (Python, C++, C#, transformers.js) puede cargarlos directamente, tanto en servidor como en navegador mediante WebGPU o WASM.

El interés práctico reside en la compresión: la variante `q8f16` ocupa 299 MB frente a los 485 MB de `fp16`, manteniendo una fidelidad prácticamente idéntica al grafo float32 de referencia (WER de 7,27 % en fleurs-en y 11,83 % en fleurs-fr, con detección de idioma del 100 % en fleurs-5). La variante `int16` (activaciones int16, pesos int8, esquema A16W8) está orientada a NPU, CPU y WebNN, con fidelidad coseno de 1,000 respecto a float32.

El modelo hereda la licencia Apache 2.0 y la cobertura multilingüe de whisper-small (más de 90 idiomas declarados en la model card), lo que lo hace apto para despliegues de transcripción en entornos con recursos limitados o en el navegador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper small de OpenAI) |
| Parametros totales | 244 M (correspondientes a openai/whisper-small; no se detalla en la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (Whisper small usa ventanas de audio de 30 s) |
| Tipos de cuantizacion | fp16 (float16 pesos y computo), q8f16 (pesos 8 bits, computo float16), int16 (activaciones int16, pesos int8, A16W8) |
| Idiomas soportados | Más de 90 idiomas listados en la model card (en, zh, de, es, ru, ko, fr, ja, pt, tr, pl, ca, nl, ar, sv, it, id, hi, fi, vi, he, uk, el, ms, cs, ro, da, hu, ta, no, th, ur, hr, bg, lt, la, mi, ml, cy, sk, te, fa, lv, bn, sr, az, sl, kn, et, mk, br, eu, is, hy, ne, mn, bs, kk, sq, sw, gl, mr, pa, si, km, sn, yo, so, af, oc, ka, be, tg, sd, gu, am, yi, lo, uz, fo, ht, ps, tk, nn, mt, sa, lb, my, bo, tl, mg, as, tt, haw, ln, ha, ba, jw, su) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`), organizados como `onnx/{component}_{precision}.onnx` |

## Arquitectura y entrenamiento

El modelo subyacente es openai/whisper-small, un transformer encoder-decoder entrenado por OpenAI para transcripción y traducción de voz. El encoder procesa espectrogramas Mel de audio de 30 segundos y el decoder genera tokens de texto de forma autorregresiva, con tokens especiales para detección de idioma y transcripción. Este repositorio no reentrena el modelo: publica conversiones a ONNX en distintas precisiones, con el grafo float32 como referencia (no publicado) a partir del cual se derivan `fp16`, `q8f16` e `int16`.

La model card indica que las variantes que perdían calidad o no aportaban ganancia fueron eliminadas. Las mediciones de fidelidad y calidad se realizaron con ONNX Runtime 1.29 sobre una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K. En navegador, WebGPU requiere onnxruntime-web 1.30 o superior para cargar correctamente las capas de 8 bits (`q8f16`) y evitar salidas incorrectas en algunos grafos `fp16`; WASM funciona desde cualquiera de las dos importaciones.

## Capacidades

- Reconocimiento automático del habla (ASR) multilingüe en más de 90 idiomas.
- Detección automática del idioma (100 % de acierto en fleurs-5 según la model card).
- Transcripción de audio corto (ventanas de 30 s) y de audio largo (evaluado con fleurs long-fr, WER 15,22 % en `q8f16`).
- Ejecución en múltiples backends: CUDA (GPU), CPU, WebGPU y WASM en navegador, y NPU/WebNN para la variante `int16`.
- Integración directa con ONNX Runtime en Python, C++, C# y transformers.js.
- No dispone de tool calling, modo de razonamiento ni capacidades de visión o generación de texto libre; es un modelo exclusivamente de voz a texto.

## Casos de uso

- Transcripción de reuniones y llamadas en servidor: el grafo `q8f16` (299 MB) permite desplegar ASR multilingüe en una GPU modesta con un consumo de memoria de proceso de 1.215 MB y un rendimiento de 19,6 veces tiempo real en RTX 4070 Ti, suficiente para procesar audio por lotes.
- Subtitulado en el navegador: la variante `q8f16` o `fp16` puede cargarse con onnxruntime-web (WebGPU o WASM) para transcribir audio del usuario sin enviar datos a un servidor, útil en aplicaciones de accesibilidad o edición de vídeo web.
- Asistentes de voz en dispositivos edge: la variante `int16` (A16W8) está pensada para NPU, CPU y WebNN, lo que facilita la inferencia local en equipos sin GPU dedicada.
- Análisis de grabaciones de atención al cliente: la detección de idioma integrada y la cobertura de más de 90 idiomas permiten enrutar y transcribir conversaciones multilingües sin un paso previo de clasificación.
- Pipelines de datos para entrenamiento de modelos de lenguaje: transcripción masiva de audio a texto con `q8f16` en GPU o `fp16` en CPU, aprovechando el formato ONNX para integrarse en servicios C++ o C# existentes.
- Aplicaciones de dictado en escritorio: con 299 MB de pesos y 1.215 MB de memoria de proceso en carga ligera, el modelo cabe en equipos de consumo y puede ejecutarse con ONNX Runtime en CPU o GPU integrada.

## Benchmarks y rendimiento

Datos publicados en la model card (medidos en RTX 4070 Ti 12 GB e Intel i7-8700K con ONNX Runtime 1.29):

| Precision | Tamano | Calidad | Velocidad | Memoria |
|---|---|---|---|---|
| `fp16` | 485 MB | Idioma fleurs-5: 100,00 % acierto; transcripcion fleurs-en: WER 7,27 %; fleurs-fr: WER 11,94 %; long-fr: WER 14,95 % | 18,5x tiempo real (GPU) | 1.591 MB |
| `q8f16` | 299 MB | Idioma fleurs-5: 100,00 % acierto; transcripcion fleurs-en: WER 7,27 %; fleurs-fr: WER 11,83 %; long-fr: WER 15,22 % | 19,6x tiempo real (GPU) | 1.215 MB |
| `int16` | 637 MB | Fidelidad a float32: 1,000 (similitud coseno) | no disponible | no disponible |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 1.215 MB de memoria de proceso con `q8f16` en carga ligera y 1.591 MB con `fp16` (mediciones de la model card; un batch mayor o el pool de memoria por defecto de ONNX Runtime incrementan el consumo).
- GPU recomendadas: RTX 4070 Ti (12 GB) es la GPU de referencia de las mediciones; cualquier GPU con soporte CUDA de ONNX Runtime puede ejecutar `fp16` y `q8f16`.
- Cabe en GPU de consumo: sí, con 1,2-1,6 GB de memoria de proceso entra en cualquier GPU de consumo moderna; la variante `int16` está orientada a NPU, CPU y WebNN.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), onnxruntime-web con WebGPU (1.30 o superior) o WASM, transformers.js; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: 18,5x tiempo real en GPU con `fp16` y 19,6x tiempo real en GPU con `q8f16`; no se publican cifras para CPU ni para `int16`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/whisper-small-ONNX (`q8f16`) | 244 M (whisper-small) | Ventana de audio de 30 s | WER 7,27 % fleurs-en; 11,83 % fleurs-fr; 19,6x tiempo real en GPU | Apache 2.0 | ONNX en Hugging Face |
| openai/whisper-small (original) | 244 M | Ventana de audio de 30 s | no disponible en esta ficha | Apache 2.0 | Pesos PyTorch en Hugging Face |
| whisper-small en otras conversiones ONNX | 244 M | Ventana de audio de 30 s | no disponible | Apache 2.0 (heredada) | Repositorios ONNX de terceros |

No se dispone de datos comparativos de benchmarks frente a otros modelos ASR (por ejemplo, variantes de Whisper medium/large o modelos de otras familias) en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la model card; hereda los del modelo base openai/whisper-small, no evaluados en este repositorio.
- Riesgo de alucinación: no se reporta en la model card; en ASR, los modelos Whisper pueden generar texto plausible en segmentos con silencio o ruido, por lo que conviene validar en producción.
- Limitaciones de contexto o idioma: la ventana de audio es de 30 s por segmento (característica de Whisper small); el rendimiento varía por idioma y no se publican WER por idioma salvo en, fr y fr largo.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y avisos correspondientes; no se indican restricciones adicionales.
- Caveats para producción: en navegador, WebGPU exige onnxruntime-web 1.30 o superior para cargar `q8f16` y evitar salidas erróneas en algunos grafos `fp16`; el grafo float32 de referencia no está publicado; las variantes con pérdida de calidad fueron eliminadas, por lo que no hay opciones intermedias; la memoria de proceso medida corresponde a carga ligera y crece con el batch o con el pool por defecto de ONNX Runtime.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/whisper-small-ONNX
- Modelo base: https://huggingface.co/openai/whisper-small
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
