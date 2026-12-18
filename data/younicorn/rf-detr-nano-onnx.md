# Younicorn/rf-detr-nano-ONNX

## Resumen

`Younicorn/rf-detr-nano-ONNX` es un repositorio de grafos ONNX cuantizados del modelo de deteccion de objetos `Roboflow/rf-detr-nano`, un detector basado en la arquitectura RF-DETR (Real-Time Detection Transformer) desarrollada por Roboflow. El autor, Younicorn, publica en un unico repositorio todas las precisiones disponibles del modelo base: fp32, fp16, int16, int8 y q8, junto con sus pesos externos (`*.onnx_data`).

El problema que resuelve es el despliegue portable de un detector de objetos en entornos muy diversos: cualquier runtime compatible con ONNX (Python, C++, C#, transformers.js, ONNX Runtime Web) puede cargar los grafos directamente, incluyendo navegador mediante WebGPU y WASM. La cuantizacion reduce el tamano de 108 MB (fp32) hasta 29 MB (q8), lo que facilita la inferencia en CPU, NPU y dispositivos con memoria limitada.

Es relevante ahora porque ofrece una matriz de compromisos calidad/velocidad/memoria medida y documentada (fidelidad coseno frente al grafo fp32, throughput en GPU y CPU, consumo de memoria), lo que permite elegir la precision adecuada sin tener que re-cuantizar ni validar manualmente cada variante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR (Real-Time Detection Transformer), detector de objetos basado en transformer |
| Parametros totales | no disponible (el modelo base es la variante "nano"; no se indica el numero exacto) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | fp32, fp16, int16 (A16W8), int8 estatico (W8A8), q8 dinamico (int8 en pesos y activaciones) |
| Idiomas soportados | no disponible (modelo de vision) |
| Licencia | apache-2.0 (heredada de Roboflow/rf-detr-nano) |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`); un grafo por componente y precision (`onnx/{component}_{precision}.onnx`) |
| Tamano del repo | 0.6 GB |
| Pipeline | object-detection |
| Libreria | onnx |

## Arquitectura y entrenamiento

El modelo base es `Roboflow/rf-detr-nano`, un detector de objetos de la familia RF-DETR (Real-Time Detection Transformer). El repositorio de Younicorn no reentrena el modelo: exporta el modelo base a ONNX y genera variantes cuantizadas por componente. Cada grafo se publica como `onnx/{component}_{precision}.onnx` con sus pesos externos adyacentes (`*.onnx_data`), de modo que una aplicacion carga solo el componente y la precision que necesita (un decoder fusionado o su par dividido, no ambos).

Las precisiones disponibles y su definicion tecnica son: `fp32` (pesos y computo en float32, grafo de referencia), `fp16` (pesos y computo en float16), `int16` (activaciones int16 con pesos int8, A16W8), `int8` (int8 estatico, W8A8) y `q8` (int8 dinamico en pesos y activaciones). Las variantes que perdian calidad o no aportaban mejora fueron eliminadas y no se listan. No se proporcionan datos de entrenamiento (tokens, composicion del dataset, RLHF/DPO) porque el repositorio es una exportacion cuantizada, no un entrenamiento nuevo.

Las mediciones de fidelidad, velocidad y memoria se realizaron en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29: GPU con CUDA y CPU para las precisiones disenadas para ella. La fidelidad es la similitud coseno de las salidas frente al grafo float32 sobre entradas reales (1 = identico). Una "run" corresponde a una llamada de todos los componentes sobre entradas grabadas.

## Capacidades

- Deteccion de objetos en imagenes (pipeline `object-detection`).
- Inferencia en multiples backends via ONNX Runtime: Python, C++, C#, transformers.js, ONNX Runtime Web.
- Ejecucion en navegador mediante WebGPU y WASM (requiere onnxruntime-web 1.30 o posterior; para WebGPU hay que importar `onnxruntime-web/webgpu` y crear la sesion con `executionProviders: ["webgpu"]`, ya que el import plano `onnxruntime-web` conserva el proveedor WebGPU antiguo y algunos grafos `fp16` dan salidas incorrectas).
- Ejecucion en NPU, TensorRT, CPU, WebNN y WASM segun la precision (ver tabla de precisiones).
- No dispone de generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes, capacidades multilingues ni vision multimodal: es exclusivamente un detector de objetos.

## Casos de uso

- Deteccion de objetos en el navegador sin backend: cargando el grafo `fp16` o `q8` con onnxruntime-web (WebGPU o WASM) se puede ejecutar deteccion en cliente, por ejemplo para previsualizar detecciones antes de subir una imagen a un servidor.
- Servicio de inferencia en CPU para entornos sin GPU: la variante `int8` (9.6 runs/s en CPU, 106 MB de memoria) o `q8` (5.9 runs/s, 121 MB) permiten desplegar deteccion en servidores modestos o contenedores sin acelerador.
- Despliegue en dispositivos edge con NPU: `int16` (A16W8, 35 MB) e `int8` estan pensados para NPU, WebNN y WASM, adecuados para camaras inteligentes o dispositivos con memoria restringida.
- Integracion en aplicaciones de escritorio en C++ o C#: los grafos ONNX con pesos externos se cargan directamente desde el runtime de ONNX, sin dependencias de frameworks de deep learning completos.
- Pipeline de analisis de imagenes en produccion con GPU: `fp32` (83.3 runs/s en GPU, 391 MB) o `fp16` (85.8 runs/s, 283 MB, fidelidad 1.000) ofrecen el maximo rendimiento y calidad de referencia para procesado por lotes.
- Prototipado y validacion de calidad: el grafo `fp32` publicado actua como referencia para comparar fidelidad de las variantes cuantizadas (por ejemplo, `int8` con fidelidad 0.941 frente a `q8` con 0.970) y decidir el compromiso adecuado antes de desplegar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de deteccion (mAP, COCO, etc.) en la informacion disponible. El autor publica mediciones de fidelidad, velocidad y memoria de las variantes cuantizadas frente al grafo fp32:

| Precision | Tamano | Ejecuta en | Fidelidad (coseno vs fp32) | Velocidad | Memoria |
|---|---|---|---|---|---|
| `fp32` | 108 MB | GPU, CPU, WebGPU, WASM | referencia | 83.3 runs/s (GPU) | 391 MB |
| `fp16` | 55 MB | GPU, CPU, WebGPU, WASM | 1.000 | 85.8 runs/s (GPU) | 283 MB |
| `int16` | 35 MB | NPU, CPU, WebNN, WASM | 0.994 | no disponible | no disponible |
| `int8` | 35 MB | NPU, TensorRT, CPU, WebNN, WASM | 0.941 | 9.6 runs/s (CPU) | 106 MB |
| `q8` | 29 MB | CPU, WASM | 0.970 | 5.9 runs/s | 121 MB |

Notas de medicion: la velocidad y memoria vacias no se midieron en las condiciones propias de esa precision. La memoria es la que ocupa el proceso en carga ligera; un batch mayor o el pool de memoria por defecto de ONNX Runtime consumen mas. El tamano es lo que carga un programa (un decoder fusionado o su par dividido, no ambos). Una run es una llamada de todos los componentes sobre entradas grabadas. Equipo de medida: NVIDIA RTX 4070 Ti (12 GB) e Intel i7-8700K, ONNX Runtime 1.29.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: entre 106 MB (`int8`) y 391 MB (`fp32`) de memoria de proceso en carga ligera; `fp16` 283 MB y `q8` 121 MB. Un batch mayor o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- GPU recomendadas: el autor midio con una NVIDIA RTX 4070 Ti (12 GB) usando CUDA; `fp32` y `fp16` son las variantes ejecutadas en GPU (83.3 y 85.8 runs/s respectivamente). No se especifican otras GPU.
- Cabe en GPU consumer: si, el modelo es muy pequeno (108 MB en fp32) y se midio en una RTX 4070 Ti; no se dan datos de otras tarjetas consumer.
- Opciones de despliegue: cualquier runtime ONNX (Python, C++, C#, transformers.js), ONNX Runtime con CUDA, TensorRT (`int8`), NPU, WebNN, WASM y WebGPU en navegador (onnxruntime-web 1.30 o posterior).
- Latencia y throughput: 83.3 runs/s (fp32, GPU), 85.8 runs/s (fp16, GPU), 9.6 runs/s (int8, CPU) y 5.9 runs/s (q8). Para `int16` no se midio velocidad ni memoria.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de deteccion (mAP, COCO) ni de otros detectores comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa con alternativas. La unica comparacion disponible es interna al repositorio, entre precisiones del mismo modelo (ver tabla de benchmarks y rendimiento): `fp16` mantiene fidelidad 1.000 con la mitad de tamano y ligera mejora de velocidad en GPU; `int8` reduce el tamano a 35 MB con fidelidad 0.941; `q8` reduce a 29 MB con fidelidad 0.970.

## Limitaciones y advertencias

- El repositorio no incluye resultados de benchmarks de deteccion (mAP), solo fidelidad coseno frente al grafo fp32; la calidad real de deteccion de cada variante cuantizada no esta documentada.
- La variante `int8` presenta la fidelidad mas baja (0.941) frente al resto; `q8`, con fidelidad 0.970, es mas fiel pero solo se ejecuta en CPU y WASM.
- Para `int16` no se publican datos de velocidad ni de memoria.
- En navegador, el import plano `onnxruntime-web` conserva el proveedor WebGPU antiguo y algunos grafos `fp16` producen salidas incorrectas; es necesario importar `onnxruntime-web/webgpu` (1.30 o posterior) y crear la sesion con `executionProviders: ["webgpu"]`.
- Las mediciones de velocidad y memoria se hicieron en carga ligera y con un hardware concreto (RTX 4070 Ti e i7-8700K); no son extrapolables sin validacion a otros equipos o batches mayores.
- El modelo es exclusivamente de deteccion de objetos: no soporta texto, idiomas, tool calling ni agentes.
- Licencia apache-2.0, heredada del modelo base, sin restricciones adicionales indicadas para uso comercial.
- No se detallan sesgos del modelo base ni limitaciones de dominio (tipos de objetos, condiciones de imagen) en la informacion disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Younicorn/rf-detr-nano-ONNX
- Modelo base: https://huggingface.co/Roboflow/rf-detr-nano
