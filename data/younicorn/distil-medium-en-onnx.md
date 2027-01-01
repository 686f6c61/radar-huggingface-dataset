# Younicorn/distil-medium.en-ONNX

## Resumen

`Younicorn/distil-medium.en-ONNX` es una exportacion a ONNX del modelo de reconocimiento automatico del habla (ASR) `distil-whisper/distil-medium.en`, publicada por el usuario Younicorn. El repositorio reune en un unico paquete los grafos ONNX destilados de Whisper medium.en en tres precisiones (`fp16`, `q8` y `q4f16`), con los pesos externos en ficheros `*.onnx_data` adjuntos, de modo que cualquier programa capaz de ejecutar ONNX Runtime (Python, C++, C#, transformers.js) puede cargarlos directamente.

El modelo base es una version destilada de Whisper medium.en orientada exclusivamente al ingles, con arquitectura encoder-decoder transformer y parametros de atencion estandar de Whisper. La propuesta de este repositorio no es mejorar la precision del modelo original, sino ofrecer variantes cuantizadas listas para desplegar en CPU, GPU y navegador (WebGPU/WASM), eliminando las variantes que degradaban la calidad o no aportaban ventaja.

La relevancia practica es la reduccion de huella: `q4f16` ocupa 490 MB y alcanza 73,9 veces tiempo real en una RTX 4070 Ti, mientras que `q8` ocupa 590 MB y funciona en CPU y WASM a 3,0 veces tiempo real. El repositorio tiene 77 descargas y 0 likes en el momento de la consulta, y se publico en diciembre de 2026. La licencia es MIT, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper destilado, distil-medium.en) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de Whisper; no se indica el valor en la model card) |
| Tipos de cuantizacion | fp16, q8 (int8 dinamico), q4f16 (pesos de 4 bits con computo fp16) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | ONNX (`onnx/{componente}_{precision}.onnx` + `*.onnx_data`) |

Otras especificaciones del repositorio:

| Parametro | Valor |
|---|---|
| Tamano del repositorio | 2,8 GB |
| Tamano por variante cargada | fp16: 1.168 MB; q8: 590 MB; q4f16: 490 MB |
| Libreria | onnx (ONNX Runtime) |
| Pipeline | automatic-speech-recognition |
| Modelo base | distil-whisper/distil-medium.en |
| Compatibilidad WebGPU | onnxruntime-web 1.30 o superior |

## Arquitectura y entrenamiento

La model card no documenta el proceso de entrenamiento del modelo base. El repositorio es una conversion de formato: parte de los grafos float32 de `distil-whisper/distil-medium.en` como referencia y genera a partir de ellos las variantes `fp16`, `q8` y `q4f16`, descartando las que perdian calidad o no aportaban mejora. La arquitectura subyacente es la de Whisper (encoder-decoder transformer con atencion completa), en su variante destilada medium.en, especializada en transcripcion de audio en ingles.

Las precisiones publicadas se definen asi: `fp16` usa pesos y computo en float16; `q8` aplica cuantizacion dinamica int8 sobre pesos y activaciones; `q4f16` emplea pesos de 4 bits con computo en float16. La fidelidad respecto al grafo float32 se mide como similitud coseno de las salidas sobre entradas reales: 1,000 para `fp16`, 0,997 para `q4f16` y 0,981 para `q8`.

## Capacidades

- Transcripcion de audio en ingles (automatic-speech-recognition), con salida de texto.
- Ejecucion en CPU, GPU NVIDIA (CUDA), WebGPU y WASM mediante ONNX Runtime.
- Uso en navegador con `onnxruntime-web` 1.30 o superior; la ruta WebGPU requiere importar `onnxruntime-web/webgpu` y crear la sesion con `executionProviders: ["webgpu"]`.
- Integracion en programas Python, C++ y C# a traves de las APIs de ONNX Runtime.
- Tres niveles de compromiso entre tamano, memoria, velocidad y calidad seleccionables por precision.
- No se documentan en la informacion disponible capacidades de traduccion, tool calling, agentes, vision ni audio multilingue.

## Casos de uso

- Transcripcion por lotes en servidor con GPU: cargar `q4f16` en ONNX Runtime con CUDA permite procesar audio a 73,9 veces tiempo real en una RTX 4070 Ti, adecuado para volcar archivos de llamadas o reuniones en ingles a texto.
- Transcripcion en tiempo real en navegador: con WebGPU y `q4f16` (490 MB, 1.309 MB de memoria en carga ligera) se puede transcribir microfono o audio local sin enviar datos a un servidor, usando `onnxruntime-web/webgpu` 1.30 o superior.
- Despliegue en CPU sin GPU: `q8` (590 MB, 892 MB de memoria) corre en CPU y WASM a 3,0 veces tiempo real, util para servidores sin acelerador o entornos edge.
- Subtitulado de video en aplicaciones de escritorio: el grafo `fp16` (1.168 MB de tamano, 1.825 MB de memoria) ofrece la mayor fidelidad al float32 (1,000) y 70,8 veces tiempo real en GPU, para generar subtitulos en ingles con la maxima calidad del repositorio.
- Integracion en aplicaciones C# o C++ de escritorio: los grafos ONNX con pesos externos `*.onnx_data` se cargan sin dependencias de frameworks de Python, lo que simplifica distribuir transcripcion offline en herramientas nativas.
- Pipelines de transcripcion en el navegador via WASM: `q8` funciona tanto desde `onnxruntime-web` como desde `onnxruntime-web/webgpu`, sirviendo como respaldo cuando WebGPU no esta disponible.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (WER sobre fleurs-en; fidelidad = similitud coseno frente al grafo float32; medido en una NVIDIA RTX 4070 Ti de 12 GB y un Intel i7-8700K con ONNX Runtime 1.29):

| Precision | Tamano | Ejecuta en | WER fleurs-en (%) | Fidelidad | Velocidad | Memoria |
|---|---|---|---|---|---|---|
| fp16 | 1.168 MB | GPU, CPU, WebGPU, WASM | 8,00 | 1,000 | 70,8 x tiempo real (GPU) | 1.825 MB |
| q8 | 590 MB | CPU, WASM | 8,40 | 0,981 | 3,0 x tiempo real | 892 MB |
| q4f16 | 490 MB | GPU, CPU, WebGPU, WASM | 7,79 | 0,997 | 73,9 x tiempo real (GPU) | 1.309 MB |

Notas del autor: la memoria corresponde a la carga ligera del proceso (lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen mas); el tamano es lo que carga un programa (un decoder fusionado o su par separado, no ambos); las celdas vacias de velocidad o memoria no se midieron en las condiciones de esa precision. No hay comparativa con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el autor mide memoria de proceso en carga ligera de 1.309 MB (`q4f16`), 1.825 MB (`fp16`) y 892 MB (`q8`); no se publica VRAM dedicada exacta.
- GPU de referencia medida: NVIDIA RTX 4070 Ti (12 GB) con CUDA; `fp16` a 70,8 x tiempo real y `q4f16` a 73,9 x tiempo real.
- CPU de referencia medida: Intel i7-8700K; `q8` a 3,0 x tiempo real.
- Cabe en GPU consumer: si, con los grafos de 490-1.168 MB y ~1,3-1,8 GB de memoria de proceso; la model card no detalla otras GPU concretas.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), `onnxruntime-web` (WebGPU/WASM) 1.30 o superior; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: factor de tiempo real de 70,8-73,9 en GPU (RTX 4070 Ti) y 3,0 en CPU (i7-8700K) para `q8`; no se publican latencias absolutas.
- El repositorio completo ocupa 2,8 GB en disco por incluir todas las variantes (no se cargan todas a la vez).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (WER fleurs-en) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/distil-medium.en-ONNX (este) | no disponible | no disponible | fp16: 8,00; q8: 8,40; q4f16: 7,79 | MIT | ONNX, 77 descargas |
| distil-whisper/distil-medium.en | no disponible en la informacion | no disponible | no disponible en la informacion | MIT | Modelo base en Hugging Face |
| Otras variantes ONNX de distil-whisper | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card solo cita como referencia el modelo base `distil-whisper/distil-medium.en`; no se dispone de datos de benchmarks de terceros para una comparativa numerica mas amplia.

## Limitaciones y advertencias

- Solo ingles: el pipeline y el modelo base estan orientados a `en`; no se garantiza transcripcion de otros idiomas.
- La cuantizacion introduce degradacion: `q8` baja la fidelidad a 0,981 respecto al float32 y su WER sube a 8,40 % frente a 8,00 % en `fp16`.
- `q8` esta pensado para CPU y WASM; no se recomienda como ruta GPU segun la tabla del autor.
- WebGPU requiere `onnxruntime-web` 1.30 o superior y la importacion `onnxruntime-web/webgpu`; con la importacion antigua `onnxruntime-web` algunos grafos `fp16` dan salidas erroneas.
- Los grafos float32 de referencia no se publican, por lo que no se puede reproducir la comparacion de fidelidad sin el modelo original.
- El proceso puede consumir mas memoria con lotes grandes o con el pool de memoria por defecto de ONNX Runtime.
- Riesgo de alucinacion y sesgos: la model card no documenta evaluaciones de sesgo ni de alucinacion para este modelo; es una exportacion, no un modelo entrenado de nuevo.
- Licencia MIT heredada del modelo base: permite uso comercial, pero se recomienda revisar los terminos del modelo original y de Whisper.
- Repositorio con muy poca traccion (77 descargas, 0 likes): conviene validar las salidas en el dominio propio antes de produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/distil-medium.en-ONNX
- Modelo base: https://huggingface.co/distil-whisper/distil-medium.en
