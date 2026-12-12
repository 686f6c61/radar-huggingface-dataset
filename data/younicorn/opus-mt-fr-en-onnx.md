# Younicorn/opus-mt-fr-en-ONNX

## Resumen

`Younicorn/opus-mt-fr-en-ONNX` es una redistribución en formato ONNX del modelo de traducción automática `Helsinki-NLP/opus-mt-fr-en`, desarrollado originalmente por el grupo Language Technology de la Universidad de Helsinki dentro del proyecto OPUS. El autor de esta conversión es el usuario Younicorn, que publica en un único repositorio los grafos ONNX del modelo en múltiples precisiones (fp16, fp8, int16, int8, mxfp4, q8, q8f16 y una cuantización propia denominada yd-q4sf16).

El modelo original es un transformer encoder-decoder de la familia Marian NMT, especializado en traducción francés-inglés. Esta versión ONNX no modifica la arquitectura ni los pesos de forma sustancial: su valor está en ofrecer artefactos listos para ejecutarse con ONNX Runtime en Python, C++, C#, WebGPU o transformadores.js, con pesos externos (`*.onnx_data`) y métricas de fidelidad y velocidad medidas sobre una RTX 4070 Ti.

Es relevante para desarrolladores que necesitan desplegar traducción FR-EN en entornos heterogéneos (CPU, NPU, GPU, navegador) sin depender de PyTorch, y que quieren elegir la precisión según el compromiso entre VRAM, latencia y calidad. El repositorio ocupa 2,7 GB y la licencia es apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian NMT) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3 W8A8), int16 (A16W8), int8 (W8A8 estatico), mxfp4 (bloques de 32), q8 (int8 dinamico), q8f16 (pesos 8 bits, computo fp16), yd-q4sf16 (4,5 bits de media, computo fp16) |
| Idiomas soportados | frances e ingles (par de traduccion FR-EN) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo base `Helsinki-NLP/opus-mt-fr-en` es un transformer encoder-decoder de tipo Marian, la arquitectura de traduccion neuronal desarrollada por Microsoft Research y adoptada por el proyecto OPUS para sus modelos de traduccion. Esta version no reentrena ni ajusta el modelo: se limita a exportar los grafos a ONNX y a generar variantes cuantizadas. No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del corpus ni si hubo tecnicas de alineacion como RLHF o DPO.

La innovacion tecnica de esta publicacion es la ingenieria de cuantizacion: se ofrecen ocho precisiones distintas con metricas de fidelidad respecto al grafo float32 de referencia (similitud coseno de las salidas), medidas sobre una RTX 4070 Ti con ONNX Runtime 1.29. Destaca la variante `yd-q4sf16` (Youni Dynamic), una cuantizacion propia de 4,5 bits de media con computo en float16 que mantiene un chrF de 59,69 en wmt-fr-en, y la `q8` dinamica en CPU con chrF 60,39. Las variantes que perdian calidad fueron descartadas y no se publican; los grafos float32 de referencia tampoco se distribuyen.

## Capacidades

- Traduccion automatica frances-ingles en ambos sentidos del par (el modelo esta entrenado para FR→EN; el nombre indica la direccion principal).
- Generacion de texto condicionada a la secuencia de entrada, propia de un modelo seq2seq de traduccion.
- Ejecucion en multiples backends mediante ONNX Runtime: Python, C++, C#, WebGPU y transformadores.js.
- Despliegue en CPU, GPU, NPU y TensorRT segun la precision elegida.
- No dispone de tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene modo thinking, vision ni audio.
- Capacidades multilingues limitadas al par FR-EN.

## Casos de uso

- Traduccion de documentacion tecnica FR-EN en pipelines de CI: el grafo `q8` en CPU permite traducir lotes de cadenas sin GPU, con chrF 60,39 y 248 MB de peso, integrable en un paso de build.
- Traduccion en el navegador con transformadores.js: la variante `q8f16` (410 MB, WebGPU/wasm) o `yd-q4sf16` (264 MB) permiten traduccion local en cliente sin enviar texto a un servidor.
- Servicio de traduccion de baja latencia en GPU: `fp16` alcanza 44,0 items/s con 1.096 MB de VRAM en una RTX 4070 Ti, adecuado para APIs de traduccion en tiempo real.
- Traduccion por lotes en servidores sin GPU: `q8` o `int8` en CPU cubren volumenes moderados con calidad cercana a float32 (fidelidad 0,974 en int8).
- Despliegue en dispositivos con NPU: `int16` (fidelidad 1,000) e `int8` estan pensados para aceleradores NPU, util en portatiles y edge.
- Traduccion de correos y mensajes de soporte FR-EN en aplicaciones de escritorio: el tamano reducido de `yd-q4sf16` (264 MB) y `q8` (248 MB) permite empaquetar el modelo dentro de la aplicacion.
- Prototipado rapido de sistemas de traduccion en C# o C++: los grafos ONNX se cargan directamente con ONNX Runtime sin dependencias de Python ni PyTorch.

## Benchmarks y rendimiento

Metricas publicadas por el autor, medidas sobre una RTX 4070 Ti (12 GB) con ONNX Runtime 1.29. La calidad se expresa como chrF en wmt-fr-en (mayor es mejor) o como fidelidad al float32 (similitud coseno, 1 = identico).

| Precision | Tamano | Calidad | Velocidad | VRAM |
|---|---|---|---|---|
| fp16 | 430 MB | chrF 60,30 | 44,0 items/s | 1.096 MB |
| fp8 | 163 MB | fidelidad 0,998 | no disponible | no disponible |
| int16 | 438 MB | fidelidad 1,000 | no disponible | no disponible |
| int8 | 437 MB | fidelidad 0,974 | no disponible | no disponible |
| mxfp4 | 297 MB | chrF 59,82 | no disponible | no disponible |
| q8 | 248 MB | chrF 60,39 | no disponible | no disponible |
| q8f16 | 410 MB | chrF 60,22 | 47,1 items/s | 894 MB |
| yd-q4sf16 | 264 MB | chrF 59,69 | 47,7 items/s | 864 MB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, al no ser un modelo de proposito general.

## Requisitos de hardware

- VRAM estimada: entre 864 MB (`yd-q4sf16`) y 1.096 MB (`fp16`) en GPU, segun las mediciones del autor en una RTX 4070 Ti.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para las variantes fp16 y q8f16; RTX 4070 Ti o superior para las cifras publicadas. Las variantes `fp8` y `mxfp4` requieren hardware FP8/FP4 (TensorRT, GPUs compatibles).
- Cabe en GPU de consumo: si, en cualquier GPU moderna con 2 GB o mas de VRAM; las variantes de 248-264 MB caben incluso en iGPU y en navegador con WebGPU.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, WebGPU), transformadores.js, TensorRT (para fp8, int8, mxfp4), ejecucion en NPU para int16 e int8, CPU para q8 e int8.
- Latencia y throughput: 44,0 items/s en fp16, 47,1 items/s en q8f16 y 47,7 items/s en yd-q4sf16, medidos en RTX 4070 Ti. No hay cifras publicadas para CPU, NPU, fp8, int16 ni mxfp4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad FR-EN | Licencia | Formatos |
|---|---|---|---|---|---|
| Younicorn/opus-mt-fr-en-ONNX | no disponible | no disponible | chrF 59,69-60,39 segun precision | apache-2.0 | ONNX (8 precisiones) |
| Helsinki-NLP/opus-mt-fr-en | no disponible | no disponible | referencia float32 | apache-2.0 | PyTorch (safetensors/bin) |
| Helsinki-NLP/opus-mt-en-fr | no disponible | no disponible | no disponible | apache-2.0 | PyTorch |
| Modelos NLLB de Meta | 600M-54B | hasta 512 tokens | superior en cobertura multilingue | CC-BY-NC (no comercial en varias variantes) | PyTorch, CTranslate2 |

La ventaja de esta publicacion frente al modelo base es la disponibilidad de artefactos ONNX cuantizados con metricas de fidelidad y velocidad declaradas; frente a NLLB, la licencia apache-2.0 permite uso comercial sin restricciones y el tamano es mucho menor, a costa de cubrir solo el par FR-EN.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en traduccion FR-EN; no es un modelo de proposito general ni sirve para otras tareas.
- No se han publicado datos sobre sesgos; al ser un modelo de traduccion entrenado con corpus OPUS, puede heredar sesgos de dominio y estilo de dichos corpus.
- Riesgo de alucinacion y de traducciones infieles en textos fuera de dominio, jerga o dominios especializados no representados en el entrenamiento.
- Longitud de contexto no documentada en la informacion disponible; textos largos pueden requerir segmentacion.
- La licencia apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre el modelo ni sobre las variantes cuantizadas.
- Las cifras de velocidad y VRAM solo estan medidas en una RTX 4070 Ti con ONNX Runtime 1.29; el rendimiento en otros hardware puede diferir.
- Las variantes `fp8` y `mxfp4` requieren hardware especifico (FP8/FP4) y no tienen metricas de velocidad publicadas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion comunitaria independiente de las metricas declaradas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/opus-mt-fr-en-ONNX
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-fr-en
- Proyecto OPUS (Universidad de Helsinki): https://opus.nlpl.eu/
- ONNX Runtime: https://onnxruntime.ai/
- Transformers.js: https://huggingface.co/docs/transformers.js
