# Younicorn/PII-Tracer-ONNX

## Resumen

PII-Tracer-ONNX es la conversion a formato ONNX del modelo perplexity-ai/PII-Tracer, un modelo especializado en enmascaramiento de datos personales identificables (PII) desarrollado por Perplexity AI y redistribuido por el usuario Younicorn. El repositorio agrupa en un unico lugar multiples grafos ONNX del modelo base en distintas precisiones (fp16, int16, int8, q8, q8f16 y dos variantes de cuantizacion dinamica propietaria Youni Dynamic), de modo que cualquier programa compatible con ONNX Runtime (Python, C++, C#, transformers.js) puede cargarlos directamente sin necesidad de convertir los pesos.

La relevancia de esta publicacion radica en que ofrece versiones cuantizadas del modelo original con tamanos que van desde 489 MB hasta 1547 MB, permitiendo desplegar la tarea de deteccion y enmascaramiento de PII tanto en GPU de consumo como en CPU, WebGPU, WASM o NPU. El autor proporciona mediciones de fidelidad (similitud coseno frente al grafo float32 de referencia), velocidad y memoria sobre una NVIDIA RTX 4070 Ti de 12 GB y un Intel i7-8700K con ONNX Runtime 1.29.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base perplexity-ai/PII-Tracer; convertido a ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, int16 (A16W8), int8 (W8A8), q8 (int8 dinamico), q8f16, yd-q4mf16 (4.85 bits medios), yd-q4xf16 (5.3 bits medios) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

La model card de esta publicacion no describe la arquitectura del modelo base perplexity-ai/PII-Tracer ni sus datos de entrenamiento; unicamente indica que se trata de una conversion a grafos ONNX del modelo original, con pesos externos separados (`*.onnx_data`) y un diseno por componentes: el repositorio contiene grafos del tipo `onnx/{component}_{precision}.onnx`, incluyendo un decoder unificado y su par dividido. No se proporciona informacion sobre numero de tokens de entrenamiento, composicion del dataset, ni si hubo RLHF o DPO.

La innovacion tecnica destacable de esta publicacion es el conjunto de precisiones ofrecidas y su metodologia de evaluacion. Las variantes `yd-q4mf16` (4.85 bits de media) y `yd-q4xf16` (5.3 bits de media) emplean un esquema de cuantizacion dinamica propietario denominado Youni Dynamic con computo en float16. El autor elimina del repositorio las variantes que perdian calidad o no aportaban ganancia, y toma como referencia los grafos float32 (no publicados) frente a los que mide la fidelidad de cada variante mediante similitud coseno sobre entradas reales.

## Capacidades

- Enmascaramiento y deteccion de datos personales identificables (PII), segun la etiqueta `pii_masking` del repositorio.
- Ejecucion en multiples backends mediante ONNX Runtime: Python, C++, C#, transformers.js, WebGPU, WASM, WebNN, NPU, TensorRT y CUDA.
- Multiples precisiones con distintos compromisos de tamano, velocidad y fidelidad al modelo float32.
- No se documentan en la informacion disponible capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes ni multilingues.

## Casos de uso

- Enmascaramiento de PII en pipelines de datos: el modelo puede integrarse como paso previo al almacenamiento o al entrenamiento para sustituir o etiquetar datos personales en texto, usando la variante `fp16` en GPU cuando se prioriza fidelidad maxima (1.000 respecto a float32).
- Procesamiento en navegador con transformers.js: la variante `q8f16` (793 MB, 39.1 runs/s en GPU) o `yd-q4mf16` (489 MB) permite ejecutar el enmascaramiento en cliente via WebGPU o WASM sin enviar datos sensibles a un servidor.
- Despliegue en CPU sin GPU: las variantes `q8` (598 MB, 2.9 runs/s, 459 MB de memoria) e `int8` (1067 MB, 2.0 runs/s, 477 MB) estan pensadas para entornos CPU, WebNN y WASM, adecuadas para servidores sin acelerador.
- Inferencia en NPU o TensorRT: la variante `int8` (W8A8 estatico) esta orientada explicitamente a NPU y TensorRT, util en dispositivos edge con aceleradores dedicados.
- Cumplimiento normativo y auditoria de documentos: el modelo puede aplicarse a la revision de ficheros antes de su publicacion o comparticion para localizar y enmascarar identificadores personales, con la variante `q8f16` como equilibrio entre fidelidad (1.000) y velocidad (39.1 runs/s en GPU).
- Procesamiento por lotes en GPU de consumo: con `yd-q4xf16` (523 MB, fidelidad 0.955, 37.8 runs/s en una RTX 4070 Ti) se pueden procesar volumenes altos de documentos en hardware de gama media.

## Benchmarks y rendimiento

La model card proporciona mediciones de fidelidad, velocidad y memoria por precision sobre una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29. La fidelidad es la similitud coseno de las salidas frente al grafo float32 (1 = identico). No se publican benchmarks estandar (MMLU, HumanEval, GSM8K, etc.).

| Precision | Tamano | Ejecucion | Fidelidad | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 1547 MB | GPU, CPU, WebGPU, WASM | 1.000 | 43.3 runs/s (GPU) | 1523 MB |
| int16 | 1067 MB | NPU, CPU, WebNN, WASM | 1.000 | no disponible | no disponible |
| int8 | 1067 MB | NPU, TensorRT, CPU, WebNN, WASM | 0.924 | 2.0 runs/s | 477 MB |
| q8 | 598 MB | CPU, WASM | 0.944 | 2.9 runs/s | 459 MB |
| q8f16 | 793 MB | GPU, CPU, WASM | 1.000 | 39.1 runs/s (GPU) | 1069 MB |
| yd-q4mf16 | 489 MB | GPU, CPU, WASM | 0.913 | 38.4 runs/s (GPU) | 709 MB |
| yd-q4xf16 | 523 MB | GPU, CPU, WASM | 0.955 | 37.8 runs/s (GPU) | 745 MB |

Notas del autor: un "run" es una llamada de todos los componentes sobre entradas grabadas; la memoria medida es la del proceso en carga ligera; las celdas vacias no se midieron en las condiciones propias de esa precision.

## Requisitos de hardware

- VRAM estimada: entre aproximadamente 459 MB (`q8` en CPU) y 1523 MB (`fp16` en GPU), segun la precision y el backend; la memoria de proceso medida mas alta es 1523 MB para `fp16` y 1069 MB para `q8f16`.
- GPU recomendadas: el autor midio sobre una NVIDIA RTX 4070 Ti de 12 GB con CUDA; todas las variantes caben holgadamente en esa GPU y en cualquier GPU de consumo moderna con al menos 2 GB de VRAM libre.
- Cabe en GPU de consumo: si, todas las precisiones caben en tarjetas de gama media y baja; las variantes `q8`, `q8f16`, `yd-q4mf16` y `yd-q4xf16` son especialmente ligeras.
- Opciones de despliegue: ONNX Runtime en Python, C++, C#, transformers.js, WebGPU, WASM, WebNN, NPU y TensorRT. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput medidos: hasta 43.3 runs/s en GPU con `fp16`, 39.1 runs/s con `q8f16`, 38.4 runs/s con `yd-q4mf16` y 37.8 runs/s con `yd-q4xf16`; en CPU, 2.9 runs/s con `q8` y 2.0 runs/s con `int8`.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la informacion proporcionada. Como referencia interna, la comparativa entre las propias variantes del repositorio es la siguiente:

| Variante | Tamano | Fidelidad | Velocidad GPU | Memoria |
|---|---|---|---|---|
| fp16 | 1547 MB | 1.000 | 43.3 runs/s | 1523 MB |
| q8f16 | 793 MB | 1.000 | 39.1 runs/s | 1069 MB |
| yd-q4xf16 | 523 MB | 0.955 | 37.8 runs/s | 745 MB |
| yd-q4mf16 | 489 MB | 0.913 | 38.4 runs/s | 709 MB |
| q8 (CPU) | 598 MB | 0.944 | 2.9 runs/s | 459 MB |
| int8 | 1067 MB | 0.924 | 2.0 runs/s | 477 MB |

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, riesgo de alucinacion ni limitaciones de contexto o idioma del modelo base.
- No se indica que idiomas soporta el modelo ni la longitud de contexto; no debe asumirse cobertura multilingue sin verificacion.
- La licencia es MIT, heredada de perplexity-ai/PII-Tracer, por lo que el uso comercial esta permitido con atribucion, pero conviene verificar los terminos del modelo base original.
- Las variantes cuantizadas pierden fidelidad respecto a float32: `yd-q4mf16` baja a 0.913 e `int8` a 0.924; para tareas sensibles a falsos negativos en deteccion de PII conviene usar `fp16`, `int16` o `q8f16`, que mantienen fidelidad 1.000.
- Los grafos float32 de referencia no estan publicados; las mediciones de fidelidad son relativas a ese grafo no disponible.
- El repositorio tiene 57 descargas y 0 likes, y fue creado y actualizado en diciembre de 2026; es una publicacion reciente y poco validada por la comunidad.
- La memoria medida corresponde a carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- No se proporcionan datos de arquitectura, parametros ni entrenamiento del modelo base, lo que limita la evaluacion independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/PII-Tracer-ONNX
- Modelo base: https://huggingface.co/perplexity-ai/PII-Tracer
