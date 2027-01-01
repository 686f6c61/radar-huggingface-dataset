# Younicorn/nemotron-3.5-asr-streaming-0.6b-ONNX

## Resumen

`Younicorn/nemotron-3.5-asr-streaming-0.6b-ONNX` es una conversion a ONNX del modelo de reconocimiento automatico del habla `nvidia/nemotron-3.5-asr-streaming-0.6b`, publicado por el usuario Younicorn. Incluye en un unico repositorio varias precisiones de los grafos ONNX (fp16, q8f16, int16 y una cuantizacion dinamica propia de 4,5 bits llamada yd-q4sf16), junto con sus pesos externos en ficheros `*.onnx_data`. El modelo base es un FastConformer con decoder RNNT disenado para ASR en streaming con mecanismo cache-aware, con 0,6 mil millones de parametros y soporte para 35 idiomas.

La relevancia de esta publicacion radica en que permite ejecutar un modelo ASR multilingue de ultima generacion en entornos donde el stack de NVIDIA no esta disponible: ONNX Runtime en Python, C++, C# o `transformers.js`, incluyendo navegador mediante WebGPU y WASM. El repositorio ocupa 5,4 GB en total, pero cada programa carga solo una precision (entre 508 MB y 1.277 MB), lo que facilita el despliegue en portatiles, dispositivos con NPU o aplicaciones web.

Las mediciones publicadas por el autor muestran que la cuantizacion introduce perdidas minimas: con `q8f16` el WER en fleurs-en es de 12,48 % frente al 12,57 % de `fp16`, con una fidelidad coseno de 1,000 respecto al grafo float32 de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer con decoder RNNT (cache-aware ASR en streaming) |
| Parametros totales | 0,6 mil millones (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, q8f16 (8 bits pesos, computo fp16), int16 (A16W8), yd-q4sf16 (Youni Dynamic, 4,5 bits de media) |
| Idiomas soportados | 35: en, es, de, fr, it, ar, ja, ko, pt, ru, hi, zh, vi, he, nl, cs, da, pl, no, sv, th, tr, bg, el, et, fi, hr, hu, lt, lv, ro, sk, uk, mt, sl |
| Licencia | other (base-model-licence del modelo de NVIDIA) |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo base es un FastConformer con decoder de tipo RNNT (Recurrent Neural Network Transducer), orientado a reconocimiento del habla en streaming. La arquitectura incorpora un mecanismo cache-aware que permite procesar audio de forma incremental manteniendo estado entre fragmentos, lo que lo hace adecuado para transcripcion en tiempo real. El autor de la conversion publica los grafos ONNX por componentes (`onnx/{component}_{precision}.onnx`), de modo que un programa puede cargar el encoder, el predictor y el decoder de forma independiente o combinada.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original. La model card de la conversion tampoco detalla innovaciones adicionales mas alla de la propia arquitectura FastConformer/RNNT y el soporte de cache para streaming.

## Capacidades

- Reconocimiento automatico del habla multilingue en 35 idiomas, incluidos espanol, ingles, aleman, frances, arabe, chino, japones, coreano, hindi y la mayoria de lenguas europeas.
- Transcripcion en streaming con estado cacheado entre fragmentos de audio, apta para audio de larga duracion.
- Ejecucion multiplataforma via ONNX Runtime: Python, C++, C#, WebGPU y WASM en navegador.
- Varias precisiones seleccionables segun el hardware: fp16 y q8f16 para GPU/CPU; int16 para NPU, CPU y WebNN; yd-q4sf16 para entornos con poca memoria.
- Compatibilidad con `onnxruntime-web` 1.30 o superior para WebGPU (las capas de 8 bits no cargan con el proveedor WebGPU antiguo).
- No es un modelo de generacion de texto ni de razonamiento: su tarea es exclusivamente ASR.

## Casos de uso

- Transcripcion en tiempo real en aplicaciones de voz: el modelo procesa audio incremental gracias al diseno cache-aware, lo que permite subtitulado o dictado con latencia baja en CPU o GPU.
- Transcripcion en navegador: mediante `onnxruntime-web` con WebGPU o WASM se puede ofrecer ASR local sin enviar audio a un servidor, util para aplicaciones de privacidad.
- Atencion al cliente con grabaciones multilingues: con 35 idiomas cubiertos y ficheros de 508-1.277 MB, se puede desplegar un servicio de transcripcion por idioma en contenedores ligeros.
- Procesado por lotes en servidores sin GPU NVIDIA: el formato ONNX permite ejecutar en CPU con `q8f16` (772 MB) o `int16` (890 MB) usando ONNX Runtime.
- Integracion en dispositivos con NPU: la variante `int16` (A16W8) esta pensada para NPUs, WebNN y WASM, lo que facilita el despliegue en portatiles modernos y edge devices.
- Generacion de subtitulos en videos largos: el modo streaming con cache evita recargar el estado completo del encoder en cada fragmento, reduciendo el coste de audio de larga duracion.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye metricas de WER y fidelidad por precision, lo que permite al desarrollador elegir el compromiso tamano/calidad adecuado para su entorno.

## Benchmarks y rendimiento

El autor publica mediciones de WER y fidelidad respecto al grafo float32, obtenidas en una NVIDIA RTX 4070 Ti (12 GB) con un Intel i7-8700K y ONNX Runtime 1.29.

| Precision | Tamano | Calidad (WER) | Fidelidad | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 1.277 MB | fleurs-en 12,57 %; fleurs-fr 8,34 %; long-fr 13,09 % | 1,000 | 16,6 runs/s (GPU) | 1.577 MB |
| q8f16 | 772 MB | fleurs-en 12,48 %; fleurs-fr 8,46 %; long-fr 13,24 % | 1,000 | 15,3 runs/s (GPU) | 1.093 MB |
| int16 | 890 MB | fleurs-en 12,66 %; fleurs-fr 8,46 %; long-fr 13,25 % | 0,999 | no disponible | no disponible |
| yd-q4sf16 | 508 MB | no disponible | 0,958 | 16,8 runs/s (GPU) | 851 MB |

Notas: un "run" es una llamada de todos los componentes sobre entradas grabadas. La variante `yd-q4sf16` no incluye el componente `joint`; el autor recomienda usar el `joint` de `fp16`. No se han publicado resultados de benchmarks adicionales (como MMLU o HumanEval, no aplicables a un modelo ASR) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: entre 851 MB y 1.577 MB en funcion de la precision (`yd-q4sf16` 851 MB, `q8f16` 1.093 MB, `fp16` 1.577 MB en carga ligera). Un batch mayor o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- GPU recomendadas: los datos publicados corresponden a una RTX 4070 Ti (12 GB). Cualquier GPU con soporte CUDA y al menos 2 GB de VRAM libre deberia poder ejecutar las variantes fp16 y q8f16.
- Cabe en GPU de consumo: si, incluidas GPUs integradas y portatiles con 2-4 GB de VRAM en las precisiones q8f16 y yd-q4sf16.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), `onnxruntime-web` 1.30+ con WebGPU o WASM, WebNN y NPU para `int16`.
- Latencia y throughput: 16,6 runs/s con fp16, 15,3 runs/s con q8f16 y 16,8 runs/s con yd-q4sf16 en RTX 4070 Ti; los datos de `int16` no fueron medidos por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nemotron-3.5-asr-streaming-0.6b-ONNX | 0,6B | 35 | ONNX | base-model-licence | Hugging Face, ONNX Runtime |
| nvidia/nemotron-3.5-asr-streaming-0.6b | 0,6B | 35 | PyTorch/NeMo | base-model-licence | Hugging Face |
| Otros ASR de ~0,6B en ONNX | no disponible | no disponible | ONNX | no disponible | no disponible |

La unica alternativa directamente comparable en la informacion disponible es el modelo base de NVIDIA en formato NeMo. La ventaja de la version ONNX es la portabilidad a ONNX Runtime y navegador, con una perdida de WER inferior a 0,1 puntos en las variantes q8f16 e int16 frente a fp16.

## Limitaciones y advertencias

- La licencia es "other" y remite a la licencia del modelo base de NVIDIA; es necesario revisar las condiciones de uso comercial en el enlace de la licencia del modelo original antes de desplegarlo en produccion.
- La cuantizacion `yd-q4sf16` no incluye el componente `joint`; el autor indica explicitamente que debe tomarse el de `fp16`.
- En navegador, con `onnxruntime-web` anterior a 1.30 las capas de 8 bits no cargan y algunos grafos fp16 producen salidas incorrectas.
- La fidelidad de `yd-q4sf16` respecto a float32 es 0,958, inferior a las demas precisiones (0,999-1,000), con posible impacto en calidad de transcripcion.
- El consumo de memoria puede aumentar con batch mayor o con el pool de memoria por defecto de ONNX Runtime.
- No se dispone de informacion sobre sesgos por idioma, acentos o dominio, ni sobre riesgo de alucinacion en segmentos de silencio o ruido.
- El modelo base es solo ASR; no soporta tool calling, agentes ni generacion de texto general.
- Los grafos float32 de referencia no estan publicados, por lo que no es posible reproducir exactamente las mediciones de fidelidad del autor sin reconstruirlos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Younicorn/nemotron-3.5-asr-streaming-0.6b-ONNX
- Modelo base: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b
- Licencia del modelo base: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b
- ONNX Runtime: https://onnxruntime.ai/
- ONNX Runtime Web: https://onnxruntime.ai/docs/tutorials/web/
