# Younicorn/opus-mt-tc-big-fr-en-ONNX

## Resumen

`Younicorn/opus-mt-tc-big-fr-en-ONNX` es un repositorio que redistribuye el modelo de traduccion automatica `Helsinki-NLP/opus-mt-tc-big-fr-en` (desarrollado por el grupo Language Technology de la Universidad de Helsinki, dentro del proyecto OPUS-MT) convertido a grafos ONNX en multiples precisiones numericas. El modelo original es un transformer encoder-decoder de arquitectura Marian, entrenado para traduccion frances-ingles, y esta version lo empaqueta en un unico repositorio con variantes que van desde `fp16` hasta `yd-q4sf16` (4,5 bits de media), pensadas para ejecutarse en CPU, GPU, NPU, WebGPU y WASM mediante ONNX Runtime.

Su relevancia practica radica en la portabilidad: al ofrecer todas las precisiones en un mismo repo con pesos externos (`*.onnx_data`), cualquier programa ONNX Runtime (Python, C++, C#, transformers.js) puede cargar los grafos directamente sin depender de PyTorch. El autor publica mediciones de calidad (CHRF en WMT fr-en) y velocidad en una RTX 4070 Ti de 12 GB y un Intel i7-8700K, lo que permite elegir la precision segun el compromiso entre tamano, latencia y fidelidad respecto al grafo float32 de referencia.

El repo ocupa 7,1 GB en total y tiene un uso muy bajo (29 descargas, 0 likes) en el momento de la consulta. La licencia es CC-BY-4.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder para traduccion) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3 W8A8), int16 (A16W8), int8 (W8A8 estatico), mxfp4 (bloques de 32), q8 (int8 dinamico), yd-q4sf16 (4,5 bits de media, computo fp16) |
| Idiomas soportados | frances e ingles (tarea fr-en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo base es `Helsinki-NLP/opus-mt-tc-big-fr-en`, un transformer encoder-decoder de la familia Marian entrenado por la Universidad de Helsinki en el marco del proyecto OPUS-MT. La variante `tc-big` corresponde a un modelo de mayor capacidad dentro de esa familia. No se dispone en la informacion proporcionada de datos sobre numero de tokens de entrenamiento, composicion del dataset ni si se aplico RLHF o DPO.

La contribucion de este repositorio no es el entrenamiento sino la conversion y cuantizacion: cada componente del modelo se exporta a ONNX en siete precisiones distintas, con pesos externos adyacentes. El autor indica que las variantes que perdian calidad o no aportaban nada fueron eliminadas, y que los grafos float32 de referencia no se publican. Las precisiones cubren tanto despliegue en GPU (fp16, fp8, yd-q4sf16) como en CPU, NPU, WebGPU y WASM (int16, int8, q8, mxfp4).

## Capacidades

- Traduccion automatica frances-ingles (tarea unica del modelo base).
- Ejecucion en ONNX Runtime desde Python, C++, C#, transformers.js, WebGPU y WASM.
- Despliegue en GPU con CUDA o TensorRT, en CPU y en NPU.
- Seleccion de precision segun el compromiso calidad/tamano/velocidad: desde `fp16` (683 MB, CHRF 62,65 en wmt-fr-en) hasta `yd-q4sf16` (268 MB, CHRF 61,80).
- No dispone de tool calling, modo de razonamiento, vision, audio ni capacidades de agente: es un modelo de traduccion puro.

## Casos de uso

- Traduccion de documentacion tecnica en pipelines offline: con `q8` (343 MB, 14,2 runs/s en CPU) o `yd-q4sf16` (268 MB, 35,7 runs/s en GPU) se puede integrar la traduccion fr-en en un proceso batch sin GPU dedicada, manteniendo un CHRF de 61,80-62,61 frente a 62,65 del fp16.
- Traduccion en el navegador con WebGPU o WASM: las variantes `fp16`, `int16`, `int8` y `q8` estan marcadas como ejecutables en WebGPU/WASM, lo que permite traducir texto en cliente sin enviar datos a un servidor.
- Servicio de traduccion de baja latencia en GPU: `fp16` alcanza 38,8 runs/s en una RTX 4070 Ti con 935 MB de memoria de proceso, adecuado para atender peticiones concurrentes de traduccion fr-en.
- Despliegue en dispositivos edge con NPU: las variantes `int16` e `int8` estan orientadas a NPU y WebNN, utiles en entornos con aceleradores de bajo consumo.
- Traduccion integrada en aplicaciones de escritorio en C++ o C#: al ser grafos ONNX con pesos externos, se cargan directamente desde el runtime sin dependencia de PyTorch, lo que simplifica el empaquetado de aplicaciones nativas.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye metricas de fidelidad (cosine similarity respecto a float32) y CHRF por precision, lo que sirve como caso de estudio para decidir cuantizaciones en otros modelos Marian.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (medidos en una NVIDIA RTX 4070 Ti de 12 GB y un Intel i7-8700K con ONNX Runtime 1.29):

| Precision | Tamano | Ejecuta en | Calidad | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 683 MB | GPU, CPU, WebGPU, WASM | translation wmt-fr-en: chrf 62,65 | 38,8 runs/s (GPU) | 935 MB |
| fp8 | 554 MB | TensorRT, CUDA | fidelity to float32: 0,997 | no disponible | no disponible |
| int16 | 1.041 MB | NPU, CPU, WebNN, WASM | fidelity to float32: 1,000 | no disponible | no disponible |
| int8 | 1.041 MB | NPU, TensorRT, CPU, WebNN, WASM | fidelity to float32: 0,966 | 10,1 runs/s | 1.121 MB |
| mxfp4 | 345 MB | TensorRT, CPU | translation wmt-fr-en: chrf 62,49 | no disponible | no disponible |
| q8 | 343 MB | CPU, WASM | translation wmt-fr-en: chrf 62,61 | 14,2 runs/s | 361 MB |
| yd-q4sf16 | 268 MB | GPU, CPU, WASM | translation wmt-fr-en: chrf 61,80 | 35,7 runs/s (GPU) | 725 MB |

Notas del autor: la fidelidad es la similitud coseno de las salidas frente al grafo float32 sobre entradas reales (1 = identico); la memoria es la del proceso en carga ligera; el tamano es lo que carga un programa (decoder fusionado o su par dividido, no ambos); una ejecucion ("run") es una llamada de todos los componentes sobre entradas grabadas.

## Requisitos de hardware

- VRAM estimada: entre 268 MB (`yd-q4sf16`) y 683 MB (`fp16`) de pesos; memoria de proceso medida de 361 MB (`q8`) a 1.121 MB (`int8`) y 935 MB (`fp16`).
- GPU recomendadas: el autor midio en una RTX 4070 Ti de 12 GB; por tamano, cualquier GPU consumer con 2 GB o mas puede cargar las variantes mas pequenas, y `fp16` cabe holgadamente en GPUs de 4 GB en adelante.
- Cabe en GPU consumer: si, todas las precisiones caben en GPUs consumer; `fp16` y `yd-q4sf16` son las mas rapidas en GPU (38,8 y 35,7 runs/s respectivamente).
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), TensorRT y CUDA para las variantes GPU, WebGPU/WASM/WebNN para navegador y NPU.
- Latencia y throughput: 38,8 runs/s en GPU con `fp16`; 35,7 runs/s en GPU con `yd-q4sf16`; 14,2 runs/s en CPU con `q8`; 10,1 runs/s con `int8`. No se especifica la plataforma exacta de cada medicion de CPU mas alla del i7-8700K.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Calidad fr-en | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Younicorn/opus-mt-tc-big-fr-en-ONNX | Marian (ONNX, 7 precisiones) | no disponible | no disponible | CHRF 61,80-62,65 segun precision | CC-BY-4.0 | Hugging Face, ONNX Runtime |
| Helsinki-NLP/opus-mt-tc-big-fr-en | Marian (PyTorch) | no disponible | no disponible | no disponible en la informacion | CC-BY-4.0 | Hugging Face |
| Helsinki-NLP/opus-mt-fr-en | Marian (PyTorch) | no disponible | no disponible | no disponible en la informacion | CC-BY-4.0 | Hugging Face |

La comparativa se limita al modelo base y a la variante estandar de la familia OPUS-MT fr-en; no se dispone de datos de benchmarks de esos modelos en la informacion proporcionada para contrastar directamente con las cifras CHRF del repositorio ONNX.

## Limitaciones y advertencias

- Modelo de traduccion de un solo par de idiomas (frances-ingles); no admite otros idiomas ni tareas generativas.
- La longitud de contexto no esta documentada en la informacion disponible, lo que dificulta planificar entradas largas.
- Las variantes cuantizadas pierden calidad respecto a float32: `int8` tiene fidelidad 0,966 y `yd-q4sf16` baja a CHRF 61,80 frente a 62,65 de `fp16`.
- Los grafos float32 de referencia no se publican, por lo que no es posible reproducir la fidelidad declarada sin el modelo original en PyTorch.
- Uso comercial permitido bajo CC-BY-4.0, pero exige atribucion al modelo base `Helsinki-NLP/opus-mt-tc-big-fr-en`.
- El repositorio tiene un uso muy bajo (29 descargas, 0 likes) y fue creado y actualizado en diciembre de 2026; no hay evidencia de mantenimiento ni de validacion por terceros.
- Las mediciones de velocidad y memoria corresponden a un hardware concreto (RTX 4070 Ti, i7-8700K) y a ONNX Runtime 1.29; en otros entornos pueden variar.
- Riesgo de alucinacion en traduccion: como cualquier modelo neuronal de traduccion, puede producir omisiones o traducciones incorrectas en entradas fuera de dominio; no se han publicado evaluaciones de sesgo.

## Enlaces

- Repositorio ONNX: https://huggingface.co/Younicorn/opus-mt-tc-big-fr-en-ONNX
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-fr-en
