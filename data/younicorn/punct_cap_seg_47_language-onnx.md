# Younicorn/punct_cap_seg_47_language-ONNX

## Resumen

`Younicorn/punct_cap_seg_47_language-ONNX` es una distribucion en formato ONNX del modelo `1-800-BAD-CODE/punct_cap_seg_47_language`, orientado a tareas de restauracion de puntuacion, capitalizacion y segmentacion de texto (punct_cap_seg). El autor, Younicorn, no entrena un modelo nuevo: convierte los grafos del modelo base a ONNX y publica multiples precisiones en un unico repositorio, de modo que cualquier programa compatible con ONNX Runtime (Python, C++, C#, transformers.js) pueda cargarlos directamente.

El interes de esta publicacion esta en la matriz de precisiones: ofrece variantes `fp16`, `fp8`, `int16`, `mxfp4`, `q8`, `q8f16` y dos variantes propietarias de cuantizacion dinamica (`yd-q4sf16` y `yd-q4xf16`), con tamanos que van de 37 MB a 157 MB. Esto permite desplegar la misma tarea en GPU, CPU, NPU, WebGPU o wasm con un compromiso controlado entre calidad (medida como F1 de puntuacion sobre FLEURS en y fr) y consumo de VRAM.

La relevancia practica es la de un componente ligero de preprocesado o postprocesado para pipelines de ASR y NLP: restituir puntuacion y mayusculas a transcripciones sin puntuar, o segmentar texto en unidades. Con licencia Apache 2.0 y pesos de decenas de megabytes, es adecuado para entornos con recursos limitados o despliegue en el navegador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de puntuacion, capitalizacion y segmentacion; grafos ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3 W8A8), int16 (A16W8), mxfp4, q8 (int8 dinamico), q8f16, yd-q4sf16 (4,5 bits medios), yd-q4xf16 (5,3 bits medios) |
| Idiomas soportados | no disponible en la model card; los benchmarks reportados cubren en y fr |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`); un grafo por componente y precision en `onnx/{componente}_{precision}.onnx` |

## Arquitectura y entrenamiento

La model card de esta distribucion no describe la arquitectura interna del modelo base `1-800-BAD-CODE/punct_cap_seg_47_language`; solo indica que se publican grafos ONNX de ese modelo, organizados por componente y precision, con los pesos externos en ficheros `*.onnx_data` adyacentes. Los grafos float32 de referencia no se publican: las variantes incluidas se construyen a partir de ellos y las que perdian calidad fueron descartadas y no se listan.

No hay informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni uso de RLHF/DPO, porque esta ficha corresponde a una conversion y no al entrenamiento. La innovacion tecnica destacable es la ingenieria de despliegue: ocho precisiones medidas sobre una RTX 4070 Ti (12 GB) con ONNX Runtime 1.29 y CUDA, con metricas de calidad (F1 de puntuacion sobre FLEURS en y fr), velocidad (items/s) y VRAM, ademas de las variantes propietarias "Youni Dynamic" de cuantizacion mixta.

## Capacidades

- Restauracion de puntuacion: inserta signos de puntuacion en texto sin puntuar; reportado con F1 en torno al 74-75 % sobre FLEURS en y fr.
- Capitalizacion: restituye mayusculas (la tarea se denomina punct_cap_seg).
- Segmentacion: divide el texto en unidades o segmentos.
- Ejecucion multiplataforma via ONNX Runtime: Python, C++, C#, transformers.js, WebGPU, wasm y NPU segun la precision.
- Variantes optimizadas para hardware concreto: `fp8` para CUDA/TensorRT, `int16` para NPU, `q8` para CPU, `fp16` y `q8f16` para GPU/WebGPU.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision, audio ni modo de razonamiento.

## Casos de uso

- Postprocesado de transcripciones ASR: aplicar la variante `q8` (59 MB, CPU) sobre la salida de un motor de reconocimiento de voz para restituir puntuacion y mayusculas antes de mostrarla o almacenarla, sin necesidad de GPU.
- Segmentacion de texto para TTS: usar el modelo para dividir parrafos largos en unidades adecuadas antes de sintetizar voz, reduciendo cortes artificiales en la prosodia.
- Normalizacion de texto en pipelines de busqueda o indexacion: insertar puntuacion y mayusculas para mejorar la tokenizacion y la calidad de los embeddings posteriores.
- Despliegue en el navegador: cargar la variante `q8f16` o `yd-q4xf16` con transformers.js/WebGPU para puntuar texto en cliente sin enviar datos a un servidor, util en editores o correctores web.
- Inferencia en dispositivos de borde con NPU: usar `int16` (A16W8) en hardware con acelerador neuronal para tareas de preprocesado en tiempo real.
- Servicio de alto throughput en GPU: desplegar `yd-q4xf16` o `yd-q4sf16`, que alcanzan 2739,5 y 2711,8 items/s respectivamente con 299-305 MB de VRAM, para procesar lotes grandes de documentos.
- Integracion como componente en pipelines ONNX existentes: al ser grafos ONNX estandar, se pueden encadenar con otros modelos ONNX Runtime en la misma sesion.

## Benchmarks y rendimiento

Metrica de calidad: F1 de puntuacion sobre FLEURS en y fr (mayor es mejor). Velocidad y VRAM medidas en una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29 y CUDA; solo se reportan donde se midieron en las condiciones de esa precision.

| Precision | Tamano | Calidad (punct_f1 en / fr) | Velocidad (items/s) | VRAM |
|---|---|---|---|---|
| fp16 | 117 MB | 74,90 % / 75,30 % | 2592,1 | 417 MB |
| fp8 | 59 MB | 74,50 % / 75,26 % | no disponible | no disponible |
| int16 | 157 MB | 74,68 % / 75,35 % | no disponible | no disponible |
| mxfp4 | 86 MB | 75,44 % / 75,48 % | no disponible | no disponible |
| q8 | 59 MB | 74,30 % / 74,95 % | no disponible | no disponible |
| q8f16 | 93 MB | 74,77 % / 75,40 % | 2593,2 | 332 MB |
| yd-q4sf16 | 37 MB | 74,84 % / 73,58 % | 2711,8 | 299 MB |
| yd-q4xf16 | 43 MB | 75,33 % / 75,12 % | 2739,5 | 305 MB |

No se han publicado resultados de benchmarks de tareas generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 417 MB en `fp16`, 332 MB en `q8f16`, 305 MB en `yd-q4xf16` y 299 MB en `yd-q4sf16` (medidos en RTX 4070 Ti).
- Cabe holgadamente en cualquier GPU consumer: los consumos medidos estan por debajo de 0,5 GB, por lo que una RTX 3060, RTX 4060 o superior es mas que suficiente.
- CPU: la variante `q8` (59 MB) esta pensada para CPU; `yd-q4sf16` y `yd-q4xf16` tambien se ejecutan en CPU y wasm.
- NPU: variante `int16` (A16W8) dirigida a aceleradores neuronales.
- TensorRT: `fp8` y `mxfp4` requieren hardware FP8/FP4 y TensorRT.
- Despliegue: ONNX Runtime (Python, C++, C#, transformers.js), WebGPU y wasm.
- Throughput medido: entre 2592,1 y 2739,5 items/s en las variantes con dato disponible; la variante mas rapida es `yd-q4xf16`.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia directa, el propio modelo base `1-800-BAD-CODE/punct_cap_seg_47_language` (sin cuantizar, en su formato original) es la alternativa natural; esta distribucion anade el formato ONNX y las precisiones cuantizadas, pero la model card no ofrece una comparacion de rendimiento frente a el ni frente a otros modelos de puntuacion.

## Limitaciones y advertencias

- La model card no documenta sesgos, tasas de alucinacion ni limitaciones de contexto o idioma; los unicos idiomas evaluados son ingles y frances.
- La calidad se mide con F1 de puntuacion sobre FLEURS; no hay evaluacion de capitalizacion ni segmentacion en la informacion disponible.
- `yd-q4sf16` muestra una caida apreciable en frances (73,58 % frente a 75,48 % de `mxfp4`), por lo que conviene validar la precision elegida por idioma.
- Los grafos float32 de referencia no se publican, lo que limita la reproducibilidad de las conversiones.
- Algunas precisiones (`fp8`, `mxfp4`, `int16`) requieren hardware especifico (FP8/FP4, NPU) y no tienen velocidad ni VRAM medidas.
- Licencia Apache 2.0, que permite uso comercial; conviene verificar las condiciones del modelo base por si anade restricciones adicionales.
- Es una conversion de terceros: la responsabilidad sobre el comportamiento del modelo recae en el modelo base, no en el autor de los grafos ONNX.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/punct_cap_seg_47_language-ONNX
- Modelo base: https://huggingface.co/1-800-BAD-CODE/punct_cap_seg_47_language
