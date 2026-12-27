# Younicorn/opus-mt-ko-en-ONNX

## Resumen

`Younicorn/opus-mt-ko-en-ONNX` es la version en formato ONNX del modelo de traduccion automatica `Helsinki-NLP/opus-mt-ko-en`, que traduce de coreano a ingles. El autor, Younicorn, ha exportado los grafos del modelo base a ONNX en varias precisiones (fp16, fp8, int16, int8, q8, yd-q4sf16 y mxfp4), de modo que cualquier programa de ONNX Runtime puede cargarlos directamente en Python, C++, C#, transformers.js, WebGPU o WASM.

El modelo conserva la arquitectura Marian (transformer encoder-decoder entrenado sobre corpus OPUS) del modelo original, con un unico par de idiomas y una licencia Apache 2.0 compatible con uso comercial. La aportacion practica de este repositorio es la disponibilidad de variantes cuantizadas con fidelidad medida frente al grafo float32 y consumos de memoria que van desde 113 MB hasta 472 MB por programa cargado.

El repositorio, de 2,5 GB, agrupa todas las precisiones en un solo sitio, con pesos externos (`*.onnx_data`) junto a cada grafo, lo que permite seleccionar la variante adecuada segun el hardware objetivo (GPU, CPU, NPU, TensorRT o navegador) sin depender de un framework de inferencia de alto nivel.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3 W8A8), int16 (A16W8), int8 estatico (W8A8), q8 dinamico, yd-q4sf16 (4,5 bits de media, computo fp16), mxfp4 (4-bit floats en bloques de 32) |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder-decoder de la familia Marian, la misma arquitectura de `Helsinki-NLP/opus-mt-ko-en`, disenada para traduccion neuronal. El repositorio no amplia ni reentrena el modelo base: se limita a exportar sus grafos a ONNX y cuantizarlos a distintas precisiones. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del corpus ni la existencia de fases de RLHF o DPO.

La innovacion tecnica del repositorio es la propia matriz de cuantizacion, con fidelidad verificada frente al grafo float32 mediante similitud coseno sobre entradas reales: fp16 (1,000), int16 (1,000), fp8 (0,997), q8 (0,996), int8 (0,993), yd-q4sf16 (0,992) y mxfp4 (0,976). El formato yd-q4sf16 (Youni Dynamic) usa 4,5 bits de media con computo float16. Cada grafo puede cargarse en ONNX Runtime con backends CUDA, TensorRT, CPU o WebGPU/WASM; para mxfp4 se aclara que la calidad se midio decodificando los pesos a float16 porque ONNX Runtime 1.29 no tiene kernel de computo FP4 en la maquina de pruebas.

## Capacidades

- Traduccion de texto de coreano a ingles con el pipeline `translation`.
- Ejecucion en multiples precisiones, desde fp16 de alta fidelidad hasta formatos de 4 bits para memoria restringida.
- Inferencia en GPU (CUDA, TensorRT), CPU, NPU, WebNN, WebGPU y WASM.
- Integracion directa mediante ONNX Runtime en Python, C++, C# y transformers.js.
- Ejecucion en navegador con `onnxruntime-web` 1.30 o superior (en WebGPU) para los grafos fp16.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision ni audio.

## Casos de uso

- Traduccion de contenidos en servidor: con el grafo fp16 (223 MB) se obtiene una fidelidad de 1,000 frente a float32 y 41,6 ejecuciones por segundo en una RTX 4070 Ti, adecuado para traducir articulos o subtitulos de coreano a ingles en un servicio HTTP.
- Traduccion en el navegador: los grafos fp16 y q8 pueden cargarse con `onnxruntime-web/webgpu` (1.30+) o WASM para traducir texto de forma local sin enviar datos a un servidor.
- Procesamiento por lotes en CPU: la variante int8 con 471 MB y 20,0 ejecuciones por segundo en un Intel i7-8700K permite procesar grandes volumenes en entornos sin GPU.
- Despliegue en dispositivos de borde o NPU: las variantes int16 e int8 estan orientadas a NPU, CPU y WebNN, utiles para aplicaciones moviles o embebidas con memoria limitada.
- Pipeline de traduccion de moderacion o soporte: el modelo traduce mensajes de usuarios surcoreanos a ingles para clasificacion posterior con otros modelos o modelos de moderacion.
- Integracion en aplicaciones .NET o C++: gracias al formato ONNX y los pesos externos, puede incrustarse en aplicaciones de escritorio y servicios nativos con ONNX Runtime.
- Prototipado de investigacion sobre cuantizacion: las metricas de fidelidad y memoria publicadas permiten comparar precisiones reales frente a float32 sin recompilar el modelo.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad y velocidad medidas en una NVIDIA RTX 4070 Ti (12 GB) con CUDA y en un Intel i7-8700K con ONNX Runtime 1.29. La fidelidad es la similitud coseno de las salidas frente al grafo float32 sobre entradas reales; el tamano es lo que carga un programa (decoder fusionado o su par separado, no ambos).

| Precision | Tamano | Ejecucion | Fidelidad | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 223 MB | GPU, CPU, WebGPU, WASM | 1,000 | 41,6 runs/s (GPU) | 1.245 MB |
| fp8 | 172 MB | TensorRT, CUDA | 0,997 | no disponible | no disponible |
| int16 | 472 MB | NPU, CPU, WebNN, WASM | 1,000 | no disponible | no disponible |
| int8 | 471 MB | NPU, TensorRT, CPU, WebNN, WASM | 0,993 | 20,0 runs/s (CPU) | 794 MB |
| q8 | 113 MB | CPU, WASM | 0,996 | 17,5 runs/s | 354 MB |
| yd-q4sf16 | 174 MB | GPU, CPU, WASM | 0,992 | 39,8 runs/s (GPU) | 1.109 MB |
| mxfp4 | 159 MB | TensorRT, CPU | 0,976 | no disponible | no disponible |

No se han publicado resultados de benchmarks de calidad de traduccion (BLEU, COMET, MMLU o similares) en la informacion disponible.

## Requisitos de hardware

- Inferencia en GPU: fp16 de 223 MB y pico de memoria de proceso de 1.245 MB; yd-q4sf16 de 174 MB y 1.109 MB de memoria, ambos probados en una NVIDIA RTX 4070 Ti (12 GB) con 41,6 y 39,8 ejecuciones por segundo respectivamente.
- Inferencia en CPU: q8 (113 MB, 354 MB de memoria, 17,5 runs/s) e int8 (471 MB, 794 MB de memoria, 20,0 runs/s) medidos en un Intel i7-8700K.
- Cabe en practicamente cualquier GPU consumer: las variantes de menor tamano (q8, mxfp4, fp8, yd-q4sf16) ocupan entre 113 MB y 174 MB de pesos.
- Aceleradores: fp8 requiere TensorRT o CUDA; int16 e int8 soportan NPU y WebNN; mxfp4 esta destinado a GPUs con computo FP4.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), `onnxruntime-web` 1.30+ para WebGPU y WASM en navegador, y backends CUDA, TensorRT y CPU.
- En WebGPU hay que importar `onnxruntime-web/webgpu` (1.30 o superior); con el import plano `onnxruntime-web`, algunos grafos fp16 producen salidas erroneas.
- Latencia y throughput: los datos publicados corresponden solo a fp16 (41,6 runs/s en GPU), yd-q4sf16 (39,8 runs/s en GPU), int8 (20,0 runs/s en CPU) y q8 (17,5 runs/s en CPU). No se indica latencia media ni percentiles.

## Comparativa con modelos similares

La informacion disponible no incluye comparaciones con otros modelos; se ofrecen los datos del propio modelo base y del repositorio exportado.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/opus-mt-ko-en-ONNX | no disponible | no disponible | no disponible (fidelidad cuantizacion: 0,976-1,000) | Apache 2.0 | ONNX, multiples precisiones |
| Helsinki-NLP/opus-mt-ko-en | no disponible | no disponible | no disponible | Apache 2.0 | PyTorch / transformers |
| Otros modelos ko-en | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo solo traduce coreano a ingles; no es multilingue ni bidireccional.
- No se publican longitudes de contexto, composicion del corpus ni evaluaciones de calidad de traduccion (BLEU/COMET), por lo que la calidad general del modelo no esta documentada en esta informacion.
- La cuantizacion mxfp4 baja la fidelidad a 0,976 y no tiene velocidad ni memoria medidas en la maquina de pruebas; su uso esta orientado a GPUs con computo FP4.
- Los grafos float32 de referencia no se publican, solo las cuantizaciones.
- Las metricas de memoria son tomas en carga ligera; un lote mayor o el pool de memoria por defecto de ONNX Runtime consumen mas.
- En WebGPU se debe usar `onnxruntime-web/webgpu` 1.30 o superior: con el import plano, algunos grafos fp16 dan salidas incorrectas.
- No hay resultados publicados sobre sesgos, alucinaciones o comportamiento con entradas largas. Al ser un modelo Marian de traduccion, no dispone de control de errores conversacional ni de tool calling.
- Licencia Apache 2.0: permite uso comercial con atribucion, segun los terminos del repositorio base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/opus-mt-ko-en-ONNX
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-ko-en
