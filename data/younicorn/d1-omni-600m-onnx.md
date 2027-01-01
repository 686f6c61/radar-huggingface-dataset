# Younicorn/d1-omni-600M-ONNX

## Resumen

d1-omni-600M-ONNX es la conversion a formato ONNX del modelo LiquidAI/d1-omni-600M, publicado por el usuario Younicorn. El modelo base pertenece a la familia d1-omni de Liquid AI, orientada a la extraccion de caracteristicas y tareas de clasificacion y decision ("system-one", segun las etiquetas del repositorio), con capacidad multimodal de tipo image-text-to-text y un enfoque declarado para despliegue en el borde (edge). El paquete ONNX incluye varias precisiones en un unico repositorio, lo que permite ejecutar el mismo modelo en Python, C++, C# o en el navegador mediante transformers.js y onnxruntime-web.

La relevancia de esta publicacion es practica: ofrece grafos ONNX listos para ONNX Runtime con precisiones que cubren GPU (fp16, fp8), CPU y NPU (int16) y un formato dinamico de 4,5 bits (yd-q4sf16), junto con metricas de fidelidad frente al grafo float32 y resultados de calidad en tareas de clasificacion. El tamano del repositorio es de 5,2 GB y el autor reporta mediciones sobre una NVIDIA RTX 4070 Ti de 12 GB y un Intel i7-8700K.

El modelo esta publicado bajo la LFM Open License v1.0, la misma del modelo base de LiquidAI, y declara soporte para 15 idiomas. No se dispone de informacion detallada sobre la arquitectura interna ni sobre el proceso de entrenamiento en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (tags: d1_omni, liquid, lfm2.5) |
| Parametros totales | 600M (segun el nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3, W8A8), int16 (A16W8), yd-q4sf16 (dinamica, 4,5 bits de media, computo float16) |
| Idiomas soportados | en, de, es, fr, it, nl, pl, pt, ar, hi, ja, ru, tr, vi, zh (15 idiomas) |
| Licencia | lfm-open-license-v1.0 (otra) |
| Formato de pesos | ONNX (con pesos externos `*.onnx_data`) |

## Arquitectura y entrenamiento

No se ha publicado informacion detallada sobre la arquitectura interna ni sobre el proceso de entrenamiento en la informacion disponible. Las etiquetas del repositorio indican que el modelo base es d1-omni de Liquid AI, con etiquetas asociadas a "liquid", "lfm2.5", "system-one", "decision", "classification" y "calibration", lo que sugiere un modelo disenado para tareas de decision y clasificacion en lugar de generacion abierta extensa. El pipeline declarado es image-text-to-text y el tag principal de tarea es feature-extraction.

La contribucion tecnica de este repositorio concreto es la conversion y cuantizacion a ONNX del modelo base. El autor documenta un esquema de precisiones con medidas de fidelidad (similitud coseno de las salidas frente al grafo float32 sobre entradas reales): fp16 y fp8 alcanzan una fidelidad de 1,000; int16 de 0,999; y yd-q4sf16 de 0,928. Los grafos float32 son la referencia de la que se construyen las demas precisiones y no se publican. Las variantes que perdian calidad o no aportaban ganancia fueron eliminadas. Para web, el autor indica que WebGPU requiere onnxruntime-web 1.30 o superior, y que las capas de 8 bits (yd-q4sf16) no cargan en el proveedor WebGPU antiguo incluido en el import `onnxruntime-web`; WASM funciona desde cualquiera de los dos imports.

## Capacidades

- Procesamiento multimodal image-text-to-text: el pipeline declarado acepta imagenes y texto como entrada.
- Extraccion de caracteristicas (tag de tarea principal: feature-extraction).
- Clasificacion y decision: el autor reporta resultados en tareas de clasificacion como analisis de sentimiento, prioridad de tickets, asignacion de equipos, toxicidad y zero-shot (CIFAR-10 y STL-10).
- Clasificacion zero-shot sobre imagenes: top-1 de 82,00 % en CIFAR-10 y 95,20 % en STL-10 en fp16.
- Multilingue: 15 idiomas declarados (en, de, es, fr, it, nl, pl, pt, ar, hi, ja, ru, tr, vi, zh).
- Ejecucion multiplataforma: ONNX Runtime en Python, C++, C# y navegador (WebGPU y WASM).
- Soporte de calibracion: etiqueta "calibration" en el repositorio.
- No disponible: soporte de tool calling o function calling, razonamiento multi-paso, modo thinking, audio.

## Casos de uso

- Clasificacion de tickets de soporte en produccion: el modelo se evalua especificamente en prioridad y asignacion de equipo (en y de), con puntuaciones entre el 33 % y el 51 % en fp16, por lo que seria adecuado como primera etapa de enrutamiento combinada con otro modelo o como linea base a ajustar.
- Moderacion de contenido: la clasificacion de toxicidad alcanza el 94,00 % en ingles y el 74,67-78,00 % en frances segun la precision, lo que permite desplegar un filtro previo en el servidor o incluso en el navegador con WASM.
- Analisis de sentimiento multilingue: la tarea sentiment-fr obtiene un 65,33 % en fp16; puede integrarse en un pipeline de encuestas o resenas para los 15 idiomas soportados.
- Inferencia en dispositivos de borde sin GPU: la precision int16 (1.264 MB) esta pensada para NPU, CPU, WebNN y WASM, lo que permite ejecutar el modelo en portatiles, navegadores o hardware embebido.
- Aplicaciones web sin backend: con onnxruntime-web 1.30 o superior y WebGPU, el modelo fp16 (1.712 MB) o yd-q4sf16 (720 MB) puede ejecutarse en el cliente del navegador, evitando enviar datos a un servidor.
- Clasificacion zero-shot de imagenes: los resultados en CIFAR-10 (82,00 %) y STL-10 (95,20 %) lo hacen util para etiquetado rapido de imagenes sin entrenamiento especifico.
- Servicio de inferencia de alta velocidad en GPU: con fp8 en TensorRT se reportan 480,6 textos/s frente a 422,1 textos/s en fp16 con CUDA, lo que resulta adecuado para clasificacion de alto volumen en lotes.

## Benchmarks y rendimiento

Resultados de clasificacion y fidelidad reportados por el autor:

| Precision | Tamano | Plataforma | Fidelidad a float32 | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 1.712 MB | GPU, CPU, WebGPU, WASM | 1,000 | 422,1 textos/s (GPU) | 2.497 MB |
| fp8 | 779 MB | TensorRT, CUDA | 1,000 | 480,6 textos/s | 1.693 MB |
| int16 | 1.264 MB | NPU, CPU, WebNN, WASM | 0,999 | no disponible | no disponible |
| yd-q4sf16 | 720 MB | GPU, CPU, WebGPU, WASM | 0,928 | 411,1 textos/s (GPU) | 1.531 MB |

Calidad por tarea en fp16 y yd-q4sf16:

| Tarea | fp16 | yd-q4sf16 |
|---|---|---|
| classification sentiment-fr | 65,33 % | 61,67 % |
| classification tickets-priority-de | 42,00 % | 39,00 % |
| classification tickets-priority-en | 43,33 % | 43,33 % |
| classification tickets-team-de | 36,00 % | 36,67 % |
| classification tickets-team-en | 51,33 % | 49,33 % |
| classification toxicity-en | 94,00 % | 95,33 % |
| classification toxicity-fr | 74,67 % | 78,00 % |
| classification zeroshot-fr | 67,67 % | 69,00 % |
| zero-shot cifar10 (top1) | 82,00 % | 82,00 % |
| zero-shot stl10 (top1) | 95,20 % | 95,20 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. No hay datos de comparacion con modelos similares en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma separada; el autor reporta consumo de memoria del proceso de 1.531 MB (yd-q4sf16), 1.693 MB (fp8), 2.497 MB (fp16) en carga ligera. Conviene anadir margen para lotes mayores y el pool de memoria por defecto de ONNX Runtime.
- GPU recomendadas: no hay lista oficial; las mediciones se hicieron en una NVIDIA RTX 4070 Ti de 12 GB con CUDA, y fp8 requiere TensorRT o CUDA.
- Cabe en GPU de consumo: si, cualquier GPU con al menos aproximadamente 2 GB libres para fp16, y fp8 con soporte de TensorRT/CUDA.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), TensorRT (fp8), ONNX Runtime Web con WebGPU o WASM (onnxruntime-web 1.30 o superior), y ejecucion en NPU con int16.
- Latencia y throughput estimados: 422,1 textos/s (fp16, GPU), 480,6 textos/s (fp8, TensorRT), 411,1 textos/s (yd-q4sf16, GPU) segun el autor. No hay cifras de CPU o WASM.
- Nota de compatibilidad: fp8 no incluye la parte de vision; para vision debe usarse fp16. En navegador, yd-q4sf16 requiere el proveedor WebGPU de onnxruntime-web 1.30 o superior.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables con datos de parametros, contexto o rendimiento que permitan una comparativa fiable. Como referencia estructural, el unico punto de comparacion directo es el propio modelo base (LiquidAI/d1-omni-600M), del que este repositorio es la conversion ONNX, pero no se dispone de sus metricas para una tabla comparativa.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no disponible; el modelo esta orientado a extraccion de caracteristicas y clasificacion, donde el riesgo se manifiesta como etiquetas erroneas mas que como texto inventado, pero no hay evaluaciones publicadas al respecto.
- Limitaciones de contexto e idioma: longitud de contexto no disponible. Los resultados de calidad solo se reportan en un subconjunto de idiomas (en, de, fr) y en tareas de clasificacion; no hay evidencia publicada para el resto de los 15 idiomas.
- Restricciones de licencia: se distribuye bajo LFM Open License v1.0, una licencia "other". Conviene revisar sus terminos antes de uso comercial, en especial por la copia literal del modelo base y la clausula de licencia vinculada a LiquidAI/d1-omni-600M.
- Fidelidad reducida en yd-q4sf16: la similitud coseno frente a float32 es de 0,928 y varias tareas caen 2-4 puntos porcentuales respecto a fp16; para produccion sensible es preferible fp16 o int16 (fidelidad 0,999).
- Sin vision en fp8: la precision fp8 no incluye el componente de vision, por lo que no es valida para image-text-to-text.
- WebGPU: el import `onnxruntime-web` antiguo no carga las capas de 8 bits de yd-q4sf16 y algunas grafos fp16 producen salidas incorrectas; es necesario onnxruntime-web 1.30 o superior con `executionProviders: ["webgpu"]`.
- Los grafos float32 de referencia no se publican, por lo que no se puede verificar de forma independiente la fidelidad reportada sin reconstruir la referencia.
- Mediciones de velocidad y memoria realizadas en un unico entorno (RTX 4070 Ti, i7-8700K, ONNX Runtime 1.29); pueden no ser representativas de otros sistemas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/d1-omni-600M-ONNX
- Modelo base: https://huggingface.co/LiquidAI/d1-omni-600M
- Licencia LFM Open License v1.0: https://huggingface.co/LiquidAI/d1-omni-600M
