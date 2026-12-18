# Younicorn/punctuation_fullstop_truecase_english-ONNX

## Resumen

`Younicorn/punctuation_fullstop_truecase_english-ONNX` es un repositorio de grafos ONNX derivados del modelo `1-800-BAD-CODE/punctuation_fullstop_truecase_english`, orientado a tareas de restauracion de puntuacion, capitalizacion (true-casing) y deteccion de limites de frase en texto en ingles. El autor original del modelo base es 1-800-BAD-CODE; Younicorn publica la conversion a ONNX con multiples precisiones (fp32, fp16, fp8, int16, q8 y mxfp4) en un unico repositorio.

El problema que resuelve es la normalizacion de transcripciones o texto sin puntuar (por ejemplo, salidas de ASR o texto plano) anadiendo puntos, comas, mayusculas y separadores de frase. Al estar exportado a ONNX Runtime, puede ejecutarse en Python, C++, C#, WebGPU y WASM, lo que lo hace util para despliegues en navegador y entornos sin PyTorch. El repositorio ocupa 0,9 GB e incluye pesos externos (`*.onnx_data`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo text2text-generation; grafo ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32, fp16, fp8 (E4M3, W8A8), int16 (A16W8), q8 (int8 dinamico), mxfp4 (4-bit floats, bloques de 32) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (con pesos externos `*.onnx_data`) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base `1-800-BAD-CODE/punctuation_fullstop_truecase_english` en la documentacion proporcionada. La model card del repositorio ONNX indica que se trata de una conversion del modelo base a grafos ONNX, con variantes por componente y precision (`onnx/{component}_{precision}.onnx`), y que el grafo float32 se publica como referencia a partir del cual se construyen las demas precisiones.

Las precisiones incluidas son: `fp32` (pesos y computo float32), `fp16` (float16), `fp8` (FP8 E4M3, W8A8), `int16` (activaciones int16, pesos int8), `q8` (int8 dinamico) y `mxfp4` (pesos MXFP4 en bloques de 32 con escala compartida, OCP Microscaling). Segun la model card, las variantes que perdian calidad o no aportaban ganancia fueron eliminadas. No se detallan datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF/DPO.

## Capacidades

- Restauracion de puntuacion en texto en ingles (puntos, comas y otros signos).
- True-casing: conversion de texto en mayusculas o minusculas a capitalizacion correcta.
- Deteccion de limites de frase (sentence-boundary-detection).
- Generacion de texto text2text (pipeline declarado: `text-generation` en los metadatos del repo; `text2text-generation` en la model card).
- Ejecucion en multiples entornos via ONNX Runtime: Python, C++, C#, WebGPU y WASM.
- Soporte de cuantizacion en 4 y 8 bits, fp8, int16 y mxfp4 para distintos backends (TensorRT, CUDA, NPU, CPU, WebNN, WASM).
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento.

## Casos de uso

- Post-procesado de transcripciones ASR: el modelo anade puntuacion y mayusculas a salidas de reconocimiento de voz en ingles antes de mostrarlas o almacenarlas, mejorando la legibilidad del texto plano.
- Normalizacion de texto para pipelines de NLP: insertar limites de frase y capitalizacion antes de tareas downstream como traduccion, resumen o analisis sintactico.
- Despliegue en navegador: gracias a las variantes ONNX y al soporte de WebGPU/WASM con onnxruntime-web 1.30 o superior, puede ejecutarse en cliente sin backend Python, por ejemplo en editores web o herramientas de accesibilidad.
- Procesado por lotes en CPU: la variante `q8` (53 MB, 218,2 textos/s en CPU segun la model card) permite puntuar grandes volumenes de texto en servidores sin GPU.
- Integracion en aplicaciones C++/C#: al distribuirse como grafos ONNX con pesos externos, se integra en aplicaciones de escritorio o servicios nativos mediante ONNX Runtime.
- Servicios de bajo consumo en NPU/WebNN: la variante `int16` esta orientada a NPU, CPU, WebNN y WASM, adecuada para entornos edge.
- Limpieza de datos para entrenamiento: normalizar corpus en ingles sin puntuar antes de usarlos en entrenamiento o indexacion.

## Benchmarks y rendimiento

La model card proporciona metricas de calidad (punct_f1 en fleurs-en, %) y de velocidad/memoria medidas en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Calidad (punct_f1, %) | Velocidad | Memoria |
|---|---|---|---|---|
| fp32 | 210 MB | 80,34 | 2625,2 textos/s (GPU) | 433 MB |
| fp16 | 105 MB | 80,16 | 3195,8 textos/s (GPU) | 323 MB |
| fp8 | 53 MB | 80,53 | 3045,2 textos/s | 266 MB |
| int16 | 152 MB | 80,43 | no disponible | no disponible |
| q8 | 53 MB | 80,09 | 218,2 textos/s (CPU) | 106 MB |
| mxfp4 | 77 MB | 81,41 | no disponible | no disponible |

Notas de la model card: la velocidad y memoria de `fp8` corresponden a su ganancia sobre `fp16` en TensorRT aplicada a la fila `fp16`; la calidad de `mxfp4` se midio decodificando los mismos pesos a float16 porque ONNX Runtime 1.29 no dispone de kernel para computar 4-bit floats en la maquina de prueba. No se publican benchmarks comparativos con otros modelos.

## Requisitos de hardware

- VRAM estimada: no se indica VRAM; la model card reporta memoria de proceso en carga ligera: 433 MB (fp32), 323 MB (fp16), 266 MB (fp8), 106 MB (q8). Un lote mayor o el pool de memoria por defecto de ONNX Runtime incrementa el consumo.
- GPU recomendadas: la medicion se realizo en una NVIDIA RTX 4070 Ti (12 GB); `fp8` requiere TensorRT o CUDA; `mxfp4` esta pensado para GPU que computen FP4.
- Cabe en GPU de consumo: si, el modelo es pequeno (210 MB en fp32) y las variantes cuantizadas son aun menores.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), onnxruntime-web con WebGPU o WASM (version 1.30 o superior para WebGPU), TensorRT, CUDA, NPU, WebNN.
- Latencia y throughput: 2625,2 textos/s (fp32, GPU), 3195,8 textos/s (fp16, GPU), 3045,2 textos/s (fp8), 218,2 textos/s (q8, CPU). No se reportan latencias individuales.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. El modelo base `1-800-BAD-CODE/punctuation_fullstop_truecase_english` es la referencia directa, pero no se incluyen sus especificaciones ni metricas en la documentacion disponible.

## Limitaciones y advertencias

- Solo soporta ingles (`en`); no se declaran otros idiomas.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni comportamiento fuera de dominio.
- La calidad se evalua con punct_f1 en fleurs-en; no hay metricas de otras tareas ni de robustez.
- La variante `mxfp4` no tiene velocidad ni memoria medidas en las condiciones de prueba; su uso en produccion depende de disponer de kernels FP4.
- Para WebGPU es necesario onnxruntime-web 1.30 o superior; la importacion `onnxruntime-web` estandar usa un proveedor WebGPU antiguo en el que algunos grafos `fp16` dan salidas incorrectas.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base.
- La memoria reportada corresponde a carga ligera; lotes grandes o el pool por defecto de ONNX Runtime consumen mas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/punctuation_fullstop_truecase_english-ONNX
- Modelo base: https://huggingface.co/1-800-BAD-CODE/punctuation_fullstop_truecase_english
