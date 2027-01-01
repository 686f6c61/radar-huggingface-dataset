# Younicorn/rf-detr-medium-ONNX

## Resumen

Younicorn/rf-detr-medium-ONNX es un repositorio de grafos ONNX cuantizados del modelo de deteccion de objetos Roboflow/rf-detr-medium, un detector de la familia RF-DETR (Real-Time Detection Transformer). Lo publica el usuario Younicorn y su proposito es ofrecer el mismo modelo base en multiples precisiones (fp32, fp16, int16, int8 y q8) dentro de un unico repositorio, de modo que cualquier programa de ONNX Runtime pueda cargarlas directamente en Python, C++, C#, transformers.js, WebGPU o WASM.

El modelo resuelve la necesidad de desplegar un detector de objetos entrenado en PyTorch sobre entornos de inferencia ligeros, sin GPU dedicada o incluso en el navegador, manteniendo una fidelidad controlada respecto al grafo float32 de referencia (coseno entre 0,919 y 0,973 segun la precision). Es relevante ahora porque la cuantizacion estatica y dinamica a 8 y 16 bits reduce el peso de 121 MB (fp32) a 33-39 MB en las variantes enteras, con velocidades medidas de hasta 74,3 ejecuciones por segundo en una RTX 4070 Ti.

El repositorio ocupa 0,7 GB, incluye pesos externos (`*.onnx_data`) junto a cada grafo y esta disponible bajo licencia Apache 2.0, la misma que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR (Real-Time Detection Transformer); arquitectura interna no detallada en la informacion disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (modelo de vision para deteccion de objetos) |
| Tipos de cuantizacion | fp32, fp16, int16 (A16W8: activaciones int16, pesos int8), int8 (W8A8 estatica), q8 (int8 dinamica) |
| Idiomas soportados | no disponible (modelo de vision, no linguistico) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`), convencion `onnx/{component}_{precision}.onnx` |

## Arquitectura y entrenamiento

El modelo es una conversion a ONNX de Roboflow/rf-detr-medium, un detector de objetos de la familia RF-DETR, que emplea una arquitectura transformer para deteccion. La informacion disponible no detalla la arquitectura interna, el numero de parametros, el dataset de entrenamiento ni si hubo fases de RLHF o ajuste fino.

La innovacion tecnica del repositorio reside en la cuantizacion multiplataforma: cada precision se publica como grafo ONNX con pesos externos, incluyendo variantes para NPU, TensorRT, CPU, WebNN, WASM y WebGPU. Las variantes que perdian calidad o no aportaban mejora fueron eliminadas. Se documenta una fidelidad medida como similitud coseno frente al grafo float32 sobre entradas reales: fp16 0,973, int16 0,970, q8 0,965 e int8 0,919.

## Capacidades

- Deteccion de objetos sobre imagenes (pipeline `object-detection`).
- Ejecucion en GPU, CPU, NPU, WebNN, WASM y WebGPU segun la precision elegida.
- Integracion directa con cualquier programa de ONNX Runtime: Python, C++, C#, transformers.js.
- Despliegue en navegador: WebGPU requiere onnxruntime-web 1.30 o posterior (importando `onnxruntime-web/webgpu`); WASM funciona con cualquiera de los dos imports.
- Seleccion de precision segun compromiso entre fidelidad, tamano y velocidad.
- Soporte de TensorRT e inferencia en NPU en la variante int8.
- No dispone de capacidades linguisticas, de tool calling ni de agentes; es exclusivamente un modelo de vision.

## Casos de uso

- Deteccion de objetos en el navegador: las variantes q8, int8 y Wasm permiten ejecutar deteccion directamente en el cliente sin servidor, gracias a que los grafos pesan entre 33 y 39 MB.
- Vigilancia y analitica de video en el borde: la variante int8 (W8A8) esta pensada para NPU y TensorRT, adecuada para dispositivos con acelerador dedicado y 143 MB de memoria en carga ligera.
- Procesamiento por lotes en CPU: con q8 o int8 se obtienen 2,8 y 3,9 ejecuciones por segundo respectivamente en un Intel i7-8700K, suficiente para pipelines offline de moderado volumen.
- Inferencia en tiempo real con GPU de consumo: fp16 alcanza 74,3 ejecuciones por segundo en una RTX 4070 Ti con 373 MB de memoria, adecuado para video en directo.
- Integracion en aplicaciones .NET o C++: al ser grafos ONNX estandar, se cargan desde C# o C++ sin dependencias de PyTorch.
- Comparacion de precisiones en produccion: el repositorio incluye el grafo fp32 de referencia, lo que permite validar fidelidad de cada variante sobre datos propios antes de desplegar.
- Sistemas de conteo o localizacion de objetos en entornos con memoria muy limitada: q8 ocupa 161 MB en proceso y 33 MB de grafo.

## Benchmarks y rendimiento

El autor publica mediciones de fidelidad, velocidad y memoria, no benchmarks de precision de deteccion (mAP u similares), que no estan disponibles en la informacion proporcionada.

| Precision | Tamano | Plataformas | Fidelidad (coseno vs fp32) | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp32 | 121 MB | GPU, CPU, WebGPU, WASM | referencia | 71,8 runs/s (GPU) | 563 MB |
| fp16 | 61 MB | GPU, CPU, WebGPU, WASM | 0,973 | 74,3 runs/s (GPU) | 373 MB |
| int16 | 39 MB | NPU, CPU, WebNN, WASM | 0,970 | no medido | no medido |
| int8 | 39 MB | NPU, TensorRT, CPU, WebNN, WASM | 0,919 | 3,9 runs/s (CPU) | 143 MB |
| q8 | 33 MB | CPU, WASM | 0,965 | 2,8 runs/s (CPU) | 161 MB |

Mediciones tomadas en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29. Una ejecucion consiste en una llamada de cada componente sobre entradas grabadas. Los valores de velocidad y memoria en blanco no fueron medidos en las condiciones propias de esa precision.

## Requisitos de hardware

- VRAM/memoria estimada: 563 MB en proceso para fp32, 373 MB para fp16, 143 MB para int8 y 161 MB para q8, en carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- GPU recomendadas: el autor valida sobre NVIDIA RTX 4070 Ti (12 GB) con CUDA; fp16 y fp32 son las variantes con mejor rendimiento en GPU (74,3 y 71,8 runs/s). Para TensorRT se indica la variante int8.
- Cabe en GPU de consumo: si, con margen amplio (menos de 600 MB en todas las precisiones medidas), incluidas tarjetas de gama media y baja.
- CPU: Intel i7-8700K valida int8 (3,9 runs/s) y q8 (2,8 runs/s); int16 apunta a NPU, CPU, WebNN y WASM.
- Navegador: WebGPU requiere onnxruntime-web 1.30 o posterior con `executionProviders: ["webgpu"]`; WASM funciona con ambos imports. Con la version 1.30 o anterior del proveedor WebGPU integrado en el import estandar, algunos grafos fp16 dan salidas incorrectas.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), WebGPU, WASM/WebNN y TensorRT para int8. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de vision.
- Latencia y throughput: 74,3 runs/s (fp16 GPU), 71,8 runs/s (fp32 GPU), 3,9 runs/s (int8 CPU) y 2,8 runs/s (q8 CPU) segun las mediciones del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/rf-detr-medium-ONNX | no disponible | no aplica | 74,3 runs/s fp16 GPU; 3,9 runs/s int8 CPU | apache-2.0 | Hugging Face (110 descargas, 0 likes) |
| Roboflow/rf-detr-medium | no disponible | no aplica | no disponible en la informacion | apache-2.0 | Hugging Face (modelo base) |
| Otras variantes RF-DETR (small, large) | no disponible | no aplica | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base, ya que no se dispone de datos sobre alternativas comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La fidelidad frente a fp32 se reduce con la cuantizacion: 0,919 en int8, 0,965 en q8, 0,970 en int16 y 0,973 en fp16; conviene validar sobre datos propios antes de produccion.
- No se publican metricas de precision de deteccion (mAP u otras) en ninguna de las variantes; solo similitud coseno de salida, que no equivale directamente a calidad de deteccion.
- Compromiso latencia-precision: int8 y q8 son mucho mas lentas en CPU (3,9 y 2,8 runs/s) que fp16 en GPU (74,3 runs/s); eleccion de precision condicionada por el hardware.
- WebGPU: con el import estandar de onnxruntime-web (proveedor antiguo), algunos grafos fp16 generan salidas incorrectas; es necesario onnxruntime-web 1.30 o posterior con el import `onnxruntime-web/webgpu`.
- Datos incompletos: no hay informacion sobre sesgos, dominio de entrenamiento, resolucion de entrada ni idiomas.
- El modelo es exclusivamente de deteccion de objetos; no sirve para tareas linguisticas, de razonamiento o de agentes.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Roboflow/rf-detr-medium al redistribuir.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Younicorn/rf-detr-medium-ONNX
- Modelo base Roboflow/rf-detr-medium: https://huggingface.co/Roboflow/rf-detr-medium
- ONNX Runtime: https://onnxruntime.ai/
- onnxruntime-web: https://www.npmjs.com/package/onnxruntime-web
