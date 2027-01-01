# Younicorn/opus-mt-ru-en-ONNX

## Resumen

`opus-mt-ru-en-ONNX` es un paquete de grafos ONNX derivados del modelo de traduccion automatica neuronal `Helsinki-NLP/opus-mt-ru-en`, publicado por el usuario Younicorn. Su proposito es facilitar el despliegue de la traduccion ruso-ingles en entornos muy diversos —Python, C++, C#, navegador (WebGPU y WASM) o NPUs— proporcionando en un unico repositorio todas las precisiones cuantizadas del modelo original, sin necesidad de convertir pesos.

La arquitectura subyacente es Marian NMT, un transformer encoder-decoder entrenado para traduccion, con un unico par de idiomas (ruso a ingles). El repositorio empaqueta variantes que van desde `fp16` hasta `mxfp4`, pasando por `int8`, `q8` y una cuantizacion propia llamada `yd-q4sf16`, con tamanos que oscilan entre los 114 MB y los 218 MB por programa cargado.

Su relevancia actual radica en que cubre el hueco de despliegue edge y web de un modelo de traduccion consolidado: permite ejecutar traduccion ru-en en un navegador moderno (con onnxruntime-web 1.30 o posterior) o en hardware sin GPU dedicada, manteniendo una fidelidad alta respecto al grafo float32 de referencia. Es un proyecto pequeño (30 descargas, 0 likes) orientado a integradores tecnicos mas que a investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian NMT) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (W8A8), int16 (A16W8), int8 (W8A8), q8 (int8 dinamico), yd-q4sf16 (Youni Dynamic, ~4,5 bits), mxfp4 |
| Idiomas soportados | ruso (ru), ingles (en) |
| Licencia | apache-2.0-and-cc-by-4.0 (heredada del modelo base) |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo base `Helsinki-NLP/opus-mt-ru-en` forma parte de la coleccion OPUS-MT de la Universidad de Helsinki, basada en la arquitectura Marian NMT: un transformer seq2seq con encoder y decoder separados, entrenado para traduccion directa de ruso a ingles. El repositorio de Younicorn no reentrena el modelo ni modifica la arquitectura; genera grafos ONNX de cada componente y los cuantiza a distintas precisiones.

No se dispone de informacion sobre dataset de entrenamiento, numero de tokens, composicion del corpus ni uso de tecnicas de alineamiento (RLHF, DPO). Las variantes cuantizadas emplean esquemas estandar: `fp8` en formato E4M3 con activaciones W8A8, `int8` con activaciones y pesos de 8 bits, `int16` con activaciones de 16 bits y pesos de 8 bits, `q8` con cuantizacion dinamica int8, y `mxfp4` en bloques de 32 con una escala compartida (OCP Microscaling). La precision `yd-q4sf16`, de Youni Dynamic, promedia 4,5 bits con computo en float16. Las variantes que perdieron calidad o no aportaron ventaja fueron descartadas por el autor.

## Capacidades

- Traduccion automatica de ruso a ingles, en modo texto.
- Ejecucion multiplataforma via ONNX Runtime: Python, C++, C#, transformers.js y navegador (WebGPU con onnxruntime-web 1.30 o posterior; WASM).
- Seleccion granular de precision segun el hardware objetivo (CPU, GPU NVIDIA, NPU, WebNN, TensorRT).
- Soporte de aceleracion en TensorRT para `fp8`, `int8` y `mxfp4`.
- No se documentan capacidades de tool calling, agentes, modo razonamiento ni vision.
- Capacidades multilingues limitadas a un unico par de idiomas.

## Casos de uso

- Traduccion en el navegador: con WebGPU mediante onnxruntime-web 1.30 o posterior, el modelo traduce texto ru-en localmente en el cliente, evitando enviar datos a un servicio externo.
- Aplicacion de escritorio en C++ o C#: integracion directa del grafo ONNX en una app nativa para traducir contenido ruso sin dependencias Python.
- Servicio de traduccion de bajo coste en CPU: la variante `q8` (12,4 runs/s y 360 MB de memoria en i7-8700K) permite servir traduccion ru-en en una maquina sin GPU.
- Procesamiento por lotes en GPU de consumo: con `fp16` en una RTX 4070 Ti se alcanzan 39,0 runs/s, suficiente para traducir articulos, correos o tickets en pipelines internos.
- Traduccion edge en NPU: la variante `int16` esta pensada para NPUs y WebNN, adecuada en dispositivos con aceleracion de bajo consumo.
- Traduccion offline en dispositivos con poca memoria: `yd-q4sf16` (177 MB, fidelidad 0,953) o `mxfp4` (154 MB) permiten empaquetar el modelo en apps moviles o de escritorio con presupuesto de RAM reducido.
- Componente de un pipeline de datos multilingues: usando el grafo como paso de normalizacion a ingles en un flujo de analisis NLP sobre corpus rusos.

## Benchmarks y rendimiento

El autor proporciona medidas de fidelidad (similitud coseno respecto al grafo float32 en entradas reales) y velocidad en un equipo de referencia (NVIDIA RTX 4070 Ti 12 GB e Intel i7-8700K, ONNX Runtime 1.29). No se publican resultados en benchmarks estandar de traduccion (BLEU, sacreBLEU, MMLU, etc.).

| Precision | Tamano | Plataformas | Fidelidad (vs float32) | Velocidad | Memoria |
|---|---|---|---|---|---|
| `fp16` | 218 MB | GPU, CPU, WebGPU, WASM | 1.000 | 39,0 runs/s (GPU) | 1427 MB |
| `fp8` | 168 MB | TensorRT, CUDA | 0,993 | no disponible | no disponible |
| `int16` | 169 MB | NPU, CPU, WebNN, WASM | 1.000 | no disponible | no disponible |
| `int8` | 169 MB | NPU, TensorRT, CPU, WebNN, WASM | 0,984 | 44,6 runs/s (CPU) | 709 MB |
| `q8` | 114 MB | CPU, WASM | 0,996 | 12,4 runs/s | 360 MB |
| `yd-q4sf16` | 177 MB | GPU, CPU, WASM | 0,953 | 38,9 runs/s (GPU) | 1105 MB |
| `mxfp4` | 154 MB | TensorRT, CPU | 0,937 | no disponible | no disponible |

Notas del autor: "un run" es una llamada de cada componente sobre entradas grabadas; la memoria corresponde a carga ligera del proceso; `mxfp4` no pudo medirse en velocidad porque ONNX Runtime 1.29 no tiene kernel de FP4 en el equipo de prueba (la calidad se midio decodificando esos mismos pesos a float16).

## Requisitos de hardware

- VRAM/RAM estimada: entre 360 MB (`q8`, CPU) y 1427 MB en proceso (`fp16`, GPU) en carga ligera, segun la tabla del autor.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA; TensorRT obligatorio para `fp8` y `mxfp4`; el equipo de referencia fue una RTX 4070 Ti (12 GB).
- CPU: `int8` (44,6 runs/s), `q8` (12,4 runs/s) y `int16` funcionan sin GPU; en i7-8700K.
- Caben en GPU consumer: si, cualquier RTX con al menos 2 GB de memoria disponible.
- Navegador: WebGPU con onnxruntime-web 1.30 o posterior (la importacion plana `onnxruntime-web` usa un proveedor WebGPU antiguo que produce salidas erroneas con algunos grafos `fp16`); WASM funciona con ambas importaciones.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, WebNN, WebGPU, TensorRT), transformers.js, onnxruntime-web. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput aproximados: 39,0 runs/s (`fp16`, GPU), 38,9 runs/s (`yd-q4sf16`, GPU), 44,6 runs/s (`int8`, CPU), 12,4 runs/s (`q8`, CPU). La latencia por peticion no se publica.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Younicorn/opus-mt-ru-en-ONNX` | no disponible (derivado de Marian base) | no disponible | fidelidad frente a float32; sin BLEU publicado | apache-2.0-and-cc-by-4.0 | ONNX, varias precisiones |
| `Helsinki-NLP/opus-mt-ru-en` | no disponible | no disponible | no disponible en esta ficha | apache-2.0-and-cc-by-4.0 | pesos Hugging Face (formato original) |
| Otros modelos de traduccion ru-en (por ejemplo NLLB, M2M-100) | no disponible en esta ficha | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos publicados en la informacion proporcionada que permitan una comparativa numerica con modelos alternativos de traduccion ru-en.

## Limitaciones y advertencias

- Repositorio con escasa adopcion (30 descargas, 0 likes) y creado recientemente; no hay comunidad ni soporte documentado.
- Solo traduce ruso a ingles; no es multilingue ni bidireccional.
- El grafo float32 de referencia no esta publicado, solo las variantes cuantizadas; la maxima fidelidad disponible es 1.000 en `fp16` e `int16`, y cae a 0,937 en `mxfp4`.
- `mxfp4` no dispone de kernel en ONNX Runtime 1.29 en el equipo de prueba; su velocidad y memoria reales no estan verificadas.
- Los grafos `fp16` pueden dar salidas erroneas si se cargan con onnxruntime-web plano; es obligatorio importar `onnxruntime-web/webgpu` en version 1.30 o posterior.
- Licencia compuesta (Apache 2.0 y CC-BY 4.0); debe revisarse el cumplimiento de atribucion antes de uso comercial y derivado.
- No se documentan sesgos, riesgos de alucinacion ni evaluaciones cualitativas de la traduccion.
- No aplica cuantizacion `mxfp4` en hardware sin capacidad FP4; en CPU o GPUs no compatibles debe usarse otra precision.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Younicorn/opus-mt-ru-en-ONNX
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-ru-en
- Licencia enlazada por el autor: https://huggingface.co/Helsinki-NLP/opus-mt-ru-en
