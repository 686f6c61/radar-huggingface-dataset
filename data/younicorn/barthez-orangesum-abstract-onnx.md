# Younicorn/barthez-orangesum-abstract-ONNX

## Resumen

`barthez-orangesum-abstract-ONNX` es un repositorio de grafos ONNX cuantizados del modelo `moussaKam/barthez-orangesum-abstract`, un modelo BARTinel (arquitectura mBART/BART) especializado en resumen abstractivo de textos en frances. Lo publica el usuario Younicorn y su proposito es ofrecer todas las precisiones de cuantizacion en un unico repositorio (`onnx/{component}_{precision}.onnx` con pesos externos `*.onnx_data`), de forma que cualquier runtime de ONNX Runtime (Python, C++, C#, transformers.js) pueda cargarlas directamente.

El modelo resuelve la tarea de resumir documentos en frances, y su relevancia radica en que agrupa variantes de 16, 8 y 8,4 bits (con y sin salida float16) pensadas para ejecucion tanto en GPU como en CPU, WebGPU y WASM. El repo ocupa 5,7 GB y tiene 112 descargas y 0 likes. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BART/mBART (transformer encoder-decoder, text2text-generation) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, yd-q8mf16 (8,4 bits, Youni Dynamic, computo float16), int16 (A16W8), int8 (W8A8 estatico), q8 (int8 dinamico) |
| Idiomas soportados | Frances (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (grafos con pesos externos en `*.onnx_data`) |

Tamano de cada variante segun la model card: fp16 433 MB, yd-q8mf16 261 MB, int16 699 MB, int8 699 MB, q8 218 MB.

## Arquitectura y entrenamiento

El modelo es la conversion a ONNX del original `moussaKam/barthez-orangesum-abstract`, un modelo de la familia BART/mBART especializado en generacion de resumen abstractivo en frances. La ficha del repositorio no describe los datos de entrenamiento, el numero de tokens ni si hubo RLHF o DPO; esa informacion corresponde al modelo base y no esta en la informacion disponible.

La innovacion tecnica de este repositorio es la cuantizacion en multiples precisiones con evaluacion de fidelidad: la card reporta la similitud coseno de la salida frente al grafo float32 (referencia no publicada), con 1,000 para `int16` y 0,986 para `int8`. Ademas propone una precision propia, `yd-q8mf16` (Youni Dynamic, 8,4 bits de media con computo float16). Las variantes que perdian calidad o no aportaban se eliminaron del repositorio.

## Capacidades

- Generacion de texto y resumen abstractivo en frances (pipeline `summarization`).
- Traduccion/parafraseo implicitos derivados de la arquitectura mBART (no documentado en la card).
- Ejecucion en GPU, CPU, NPU, WebGPU y WASM segun la precision.
- Soporte de `onnxruntime-web` (WebGPU y WASM) desde la version 1.30.
- No se documentan soporte de tool calling, modo thinking, vision ni audio.

## Casos de uso

- Resumen de articulos de prensa en frances: el modelo condensa noticias en resumen abstractivo; su tamano (218 MB en `q8`) permite despliegue en servidor modesto.
- Resumen de documentacion legal o administrativa en frances, ejecutandolo en CPU con la variante `q8` (248 MB de memoria de proceso medida).
- Resumen en navegador sin backend: con `onnxruntime-web` 1.30 y la variante `yd-q8mf16` (261 MB), se puede resumir texto en el cliente via WebGPU.
- Generacion de resumenes en pipelines de extraccion de datos desde la linea de comandos con ONNX Runtime en C++ o C#.
- Ejecucion en dispositivos sin GPU mediante la variante `q8` o `int8` sobre CPU (medidas en la card: 10,1 runs/s en CPU para `int8`).
- Integracion en aplicaciones edge con presupuesto de memoria muy bajo: `q8` con 248 MB de pico de proceso.
- Generacion de resumenes batch en GPU con `fp16` (38,2 runs/s en RTX 4070 Ti) o `yd-q8mf16` (35,5 runs/s), priorizando throughput moderado frente a memoria.

## Benchmarks y rendimiento

| Precision | Tamano | Plataforma | Calidad medida | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 433 MB | GPU, CPU, WebGPU, WASM | rougeL 22,83 % (orangesum) | 38,2 runs/s (GPU) | 783 MB |
| yd-q8mf16 | 261 MB | GPU, CPU, WebGPU, WASM | rougeL 23,06 % (orangesum) | 35,5 runs/s (GPU) | 703 MB |
| int16 | 699 MB | NPU, CPU, WebNN, WASM | fidelidad 1,000 frente a float32 | no disponible | no disponible |
| int8 | 699 MB | NPU, TensorRT, CPU, WebNN, WASM | fidelidad 0,986 frente a float32 | 10,1 runs/s (CPU) | 745 MB |
| q8 | 218 MB | CPU, WASM | rougeL 24,59 % (orangesum) | 21,3 runs/s (CPU) | 248 MB |

Medido por el autor en una NVIDIA RTX 4070 Ti (12 GB) e Intel i7-8700K con ONNX Runtime 1.29. La unidad "run" es una llamada a cada componente sobre entradas registradas. Los datos corresponden al dataset y tarea de referencia del modelo base.

## Requisitos de hardware

- VRAM/pico de memoria: 783 MB (`fp16`, GPU), 703 MB (`yd-q8mf16`, GPU), 745 MB (`int8`), 248 MB (`q8`). No hay dato separado de para `int16`.
- GPU compatible con ejecucion en CUDA (medicion del autor en RTX 4070 Ti 12 GB). Cualquier GPU con CUDA y 1 GB de VRAM libre deberia ejecutar las variantes GPU en el supuesto del autor.
- CPU: Intel i7-8700K medido; `int8` rinde 10,1 runs/s y `q8` 21,3 runs/s.
- Navegador: requiere `onnxruntime-web` 1.30 o superior para WebGPU; WASM disponible en cualquier version pero con rendimiento inferior.
- Despliegue: ONNX Runtime en Python, C++, C#, WebNN (browser) y TensorRT per precision. No se documenta vLLM ni llama.cpp (no aplica a modelos ONNX).
- Latencia: no se proporciona latencia en milisegundos; solo throughput en runs/s bajo entradas registradas.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| barthez-orangesum-abstract-ONNX | BART/mBART ONNX cuantizado | no disponible | ROUGE-L 22,83-24,59 % en orangesum | Apache 2.0 | Hugging Face, ONNX Runtime |
| moussaKam/barthez-orangesum-abstract (base) | BART/mBART PyTorch | no disponible | no disponible | Apache 2.0 | Hugging Face |
| mBart-large-cnn (transformers) | mBART | 1.024 tokens | no disponible | MIT (según versión) | Hugging Face |
| CamemBERT / BARThez (resumen) | BART frances | no disponible | no disponible | MIT/Apache | Hugging Face |

La comparativa con modelos similares es parcial: no se dispone de resultados publicados de estos alternativos en la informacion suministrada, por lo que solo se comparan por categoria y disponibilidad.

## Limitaciones y advertencias

- Solo frances: la model card declara idioma `fr`; no se garantiza calidad en castellano ni otros idiomas.
- Riesgo de alucinacion: los modelos generativos de resumen abstractivo pueden introducir contenido no presente en la fuente; la card no documenta mitigaciones.
- Que la variante `q8` tenga un ROUGE-L mayor (24,59 %) que `fp16` (22,83 %) en una medicion no implica que `q8` sea sistematicamente superior; puede deberse al ruido del dataset y debe validarse en produccion.
- Los grafos float32 de referencia no se publican, lo que dificulta la reproduccion y auditoria de la precision.
- La cardinalidad del modelo es pequena (112 descargas, 0 likes); no hay evidencia de uso comunitario ni mantenimiento continuo.
- No se declaran terminos de licencia mas alla de Apache 2.0.
- Restriccion de runtime: en navegador, WebGPU requiere versiones de `onnxruntime-web` concretas; las versiones antiguas pueden dar salidas incorrectas.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/barthez-orangesum-abstract-ONNX
- Modelo base: https://huggingface.co/moussaKam/barthez-orangesum-abstract
- ONNX Runtime: https://onnxruntime.ai/ (referencia de la card a onnxruntime-web 1.30)
- No se han encontrado papers, blogs ni demos en la informacion proporcionada.
