# Younicorn/punct_cap_seg_47_language-ONNX

## Resumen

`Younicorn/punct_cap_seg_47_language-ONNX` es una exportación a ONNX Runtime del modelo `1-800-BAD-CODE/punct_cap_seg_47_language`, orientado a tres tareas conjuntas de token classification: restauración de puntuación, detección de límites de oración y truecasing (restitución de mayúsculas y minúsculas). El problema que resuelve es el de textos sin formato producidos por ASR, OCR o pipelines de transcripción, donde no hay puntuación ni capitalización y hace falta reconstruirla antes de alimentar un LLM, un índice de búsqueda o un sistema de traducción.

El repositorio empaqueta, en una sola colección, el grafo de referencia en float32 y seis precisiones adicionales (`fp16`, `int16`, `q8`, `yd-q4xf16`, `yd-q4sf16`, `mxfp4`), de modo que cualquier programa de ONNX Runtime (Python, C++, C#, `transformers.js`, WebGPU o WASM) puede cargarlas directamente. El autor publica métricas de fidelidad frente al grafo fp32 y de velocidad y memoria medidas sobre una RTX 4070 Ti y un Intel i7-8700K con ONNX Runtime 1.29.

La relevancia es de despliegue: la versión más ligera (`yd-q4sf16`) ocupa 37 MB y la `q8` 59 MB, lo que permite ejecutar el pipeline en CPU, navegador o dispositivos con NPU sin GPU dedicada. El modelo cubre 47 idiomas declarados en los tags, incluidos español, inglés, francés, alemán, chino, árabe o hindi.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (exportación ONNX de un modelo de token classification; arquitectura interna del modelo base no detallada en la model card) |
| Parametros totales | no disponible (77,3 M inferidos a partir del tamano del grafo fp32, 233 MB, con pesos en float32; dato no declarado por el autor) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32, fp16, int16 (A16W8), q8 (int8 dinamico), yd-q4xf16 (Youni Dynamic, 5,3 bits de media, computo fp16), yd-q4sf16 (Youni Dynamic, 4,5 bits de media, computo fp16), mxfp4 (floats de 4 bits en bloques de 32 con escala compartida, OCP Microscaling) |
| Idiomas soportados | 47: af, am, ar, bg, bn, de, el, en, es, et, fa, fi, fr, gu, hi, hr, hu, id, is, it, ja, kk, kn, ko, ky, lt, lv, mk, ml, mr, nl, or, pa, pl, ps, pt, ro, ru, rw, so, sr, sw, ta, te, tr, uk, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`); un fichero por componente y precision, ruta `onnx/{component}_{precision}.onnx` |

## Arquitectura y entrenamiento

La model card del repositorio ONNX no describe la arquitectura interna, el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO; esa información corresponde al modelo base `1-800-BAD-CODE/punct_cap_seg_47_language` y no está reproducida aquí. Lo que sí se documenta es que el modelo resuelve tres tareas de etiquetado de tokens (puntuación, segmentación de oraciones y truecasing) con `pipeline_tag: token-classification` y que se exporta como un decodificador fusionado o como un par de grafos separados (solo se carga uno de los dos en memoria).

La innovación técnica del repositorio está en la cuantización y el empaquetado: el autor define un esquema propio, Youni Dynamic, con dos variantes de 5,3 y 4,5 bits de media que mantienen el cómputo en float16, y elimina las variantes que perdían calidad o no aportaban ganancia. El grafo fp32 se publica como referencia para medir fidelidad por similitud coseno. La variante `mxfp4` usa el formato OCP Microscaling (bloques de 32 con una escala compartida) y está pensada para GPUs con cálculo FP4; en la máquina de pruebas ONNX Runtime 1.29 carecía de kernel para 4 bits, por lo que su calidad se midió decodificando los pesos a float16.

## Capacidades

- Restauración de puntuación: inserta comas, puntos, signos de interrogación y exclamación en texto plano sin formato.
- Detección de límites de oración: segmenta el texto en oraciones independientes, útil tras transcripción ASR u OCR.
- Truecasing: restituye mayúsculas iniciales, nombres propios y siglas.
- Ejecución en tres tareas conjuntas en un único pase de token classification.
- Soporte multilingüe declarado para 47 idiomas, con métricas publicadas para inglés y francés (`fleurs-en` y `fleurs-fr`).
- Ejecución multiplataforma vía ONNX Runtime: Python, C++, C#, `transformers.js`, WebGPU y WASM.
- No se documentan capacidades de generación libre, tool calling, agentes, razonamiento multi-paso, visión ni audio: el modelo es exclusivamente de etiquetado de tokens.

## Casos de uso

- Post-procesado de transcripciones ASR: insertar puntuación y mayúsculas en la salida de un sistema de reconocimiento de voz antes de mostrarla al usuario o indexarla, usando la precisión `q8` o `yd-q4sf16` en CPU.
- Preprocesado de texto OCR: reconstruir límites de oración y capitalización en documentos escaneados para mejorar la legibilidad y la división en cláusulas.
- Segmentación previa a traducción automática: partir texto sin puntuar en oraciones correctas antes de enviarlo a un traductor neuronal, lo que reduce errores de alineación.
- Indexación y búsqueda documental: trocear corpus grandes en oraciones con puntuación restaurada para motores de búsqueda léxica o sistemas RAG.
- Inferencia en navegador: integración mediante `transformers.js` con `onnxruntime-web` 1.30 o superior y el proveedor WebGPU para procesar texto en cliente sin enviar datos a un servidor.
- Despliegue en dispositivos con NPU: la variante `int16` (A16W8, 157 MB) está pensada para NPUs, CPU y WebNN, con lo que cubre escenarios de edge computing con memoria restringida.
- Normalización de datasets multilingües: limpiar y uniformar texto de 47 idiomas de forma automática antes de entrenar otros modelos.

## Benchmarks y rendimiento

Calidad medida como `punct_f1` en `fleurs-en` y `fleurs-fr`, y fidelidad como similitud coseno frente al grafo fp32. Velocidad y memoria medidas en una NVIDIA RTX 4070 Ti (12 GB) con CUDA y un Intel i7-8700K, con ONNX Runtime 1.29.

| Precision | Tamano | Ejecuta en | punctuacion fleurs-en (punct_f1) | punctuacion fleurs-fr (punct_f1) | Velocidad | Memoria |
|---|---|---|---|---|---|---|
| fp32 | 233 MB | GPU, CPU, WebGPU, WASM | 74,90 % | 75,30 % | 1995,6 textos/s (GPU) | 373 MB |
| fp16 | 117 MB | GPU, CPU, WebGPU, WASM | 74,90 % | 75,30 % | 2550,2 textos/s (GPU) | 325 MB |
| int16 | 157 MB | NPU, CPU, WebNN, WASM | 74,68 % | 75,35 % | no disponible | no disponible |
| q8 | 59 MB | CPU, WASM | 74,30 % | 74,95 % | 108,5 textos/s (CPU) | 77 MB |
| yd-q4xf16 | 43 MB | GPU, CPU, WebGPU, WASM | 75,33 % | 75,12 % | 2427,6 textos/s (GPU) | 247 MB |
| yd-q4sf16 | 37 MB | GPU, CPU, WebGPU, WASM | 74,84 % | 73,58 % | 2419,8 textos/s (GPU) | 241 MB |
| mxfp4 | 86 MB | TensorRT, CPU | 75,44 % | 75,48 % | no disponible | no disponible |

Observaciones relevantes de los datos publicados: `yd-q4xf16` y `yd-q4sf16` superan en velocidad al `fp32` (2427,6 y 2419,8 frente a 1995,6 textos/s) con una reducción aproximada de memoria de 373 MB a 241-247 MB. El salto de `fp16` sobre `fp32` es de 2550,2 frente a 1995,6 textos/s. La variante `q8` en CPU rinde 108,5 textos/s con 77 MB de memoria. No se publican resultados de MMLU, HumanEval ni GSM8K, que no aplican a esta tarea; no hay cifras de rendimiento para `int16` ni `mxfp4`.

## Requisitos de hardware

- VRAM: al ser un modelo pequeño, el grafo `fp32` (233 MB) cabe con holgura en cualquier GPU; la model card mide 373 MB de memoria de proceso en carga ligera con `fp32` y 241-247 MB con las variantes `yd-q4`.
- GPU de consumo: cabe en cualquier GPU consumer con más de 1 GB de VRAM (RTX 4070 Ti en las pruebas del autor). La variante `mxfp4` requiere GPUs con soporte de cálculo FP4, como TensorRT en hardware Blackwell o posterior.
- CPU: `q8` y `int16` están optimizadas para CPU; `q8` alcanza 108,5 textos/s en un i7-8700K con 77 MB de memoria de proceso. `mxfp4` también está etiquetada para CPU.
- NPU: `int16` declara soporte para NPU y WebNN.
- Navegador: WebGPU y WASM requieren `onnxruntime-web` 1.30 o superior; el import sin sufijo `onnxruntime-web/webgpu` no carga las capas de 8 bits (`yd-q4xf16`, `yd-q4sf16`) y algunas grafos `fp16` devuelven salidas incorrectas en el proveedor antiguo.
- Despliegue: ONNX Runtime en Python, C++, C# y `transformers.js`; el repositorio no declara integración directa con vLLM, llama.cpp, Ollama ni TGI, que son stacks orientados a modelos generativos y no a token classification.
- Latencia y throughput: 1995,6 textos/s (`fp32`), 2550,2 (`fp16`), 2427,6 (`yd-q4xf16`) y 2419,8 (`yd-q4sf16`) en GPU; 108,5 textos/s (`q8`) en CPU. El tamaño de lote y la longitud de secuencia de esas mediciones no se detallan.

## Comparativa con modelos similares

No se han publicado comparativas frente a modelos de la misma categoría en la información disponible. La model card únicamente compara entre las precisiones del propio repositorio (tabla anterior). Alternativas del mismo tipo, como modelos de restauración de puntuación para inglés basados en BERT o en modelos de 1-800-BAD-CODE en formato PyTorch, no figuran con datos en el material proporcionado, por lo que no se puede elaborar una tabla comparativa con cifras.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, riesgo de alucinación en tareas generativas ni límites de longitud de contexto; al ser un modelo de etiquetado de tokens, no genera texto libre, pero puede etiquetar de forma errónea en oraciones muy largas o en dominios no representados.
- Las métricas publicadas solo cubren inglés y francés en el subconjunto FLEURS; aunque el modelo declara 47 idiomas, no hay cifras de calidad por idioma.
- Las variantes `yd-q4sf16` y `q8` presentan pérdidas de calidad medibles frente a `fp32`: 73,58 % y 74,95 % en `fleurs-fr` y 74,84 % y 74,30 % en `fleurs-en`. Para tareas sensibles conviene usar `fp32`, `fp16` o `yd-q4xf16`.
- `int16` y `mxfp4` no tienen mediciones de velocidad ni memoria en sus condiciones propias; `mxfp4` se probó decodificado a float16 por falta de kernel FP4 en ONNX Runtime 1.29.
- En navegador, el proveedor WebGPU antiguo produce salidas incorrectas en algunos grafos `fp16` y no carga las capas de 8 bits; es obligatorio `onnxruntime-web` 1.30 o superior con el import `onnxruntime-web/webgpu`.
- Las cifras de memoria son de proceso en carga ligera y crecen con el tamaño de lote o con el pool de memoria por defecto de ONNX Runtime.
- Licencia Apache-2.0, heredada del modelo base; no se documentan restricciones adicionales de uso comercial, pero conviene verificar los términos del modelo base `1-800-BAD-CODE/punct_cap_seg_47_language` antes de producción.
- El modelo base no se describe en la model card: cualquier decisión sobre arquitectura, entrenamiento o sesgos requiere consultar su repositorio.

## Enlaces

- Repositorio ONNX: https://huggingface.co/Younicorn/punct_cap_seg_47_language-ONNX
- Modelo base: https://huggingface.co/1-800-BAD-CODE/punct_cap_seg_47_language
- No se han encontrado en la información disponible papers, blogs, repositorios adicionales ni demos.
