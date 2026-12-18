# Younicorn/rf-detr-large-ONNX

## Resumen

`Younicorn/rf-detr-large-ONNX` es un repositorio de grafos ONNX cuantizados del modelo de deteccion de objetos `Roboflow/rf-detr-large`, un transformer de deteccion (RF-DETR) publicado por Roboflow. El autor, Younicorn, empaqueta en un unico repositorio todas las precisiones disponibles (`fp32`, `fp16`, `int16`, `int8` y `q8`) con pesos externos (`*.onnx_data`), de modo que cualquier runtime de ONNX Runtime (Python, C++, C#, transformers.js) pueda cargarlas directamente.

La relevancia de esta ficha radica en que permite ejecutar un detector de objetos de calidad cercana a un DETR grande en entornos muy restringidos: desde GPU de consumo y navegador con WebGPU/WASM hasta CPU y NPU, con tamanos de 34 a 122 MB por grafo y fidelidades medidas frente al grafo float32 de entre 0.913 y 0.996 en similitud coseno. El modelo base es `Roboflow/rf-detr-large` y la licencia es Apache 2.0.

No se dispone de informacion sobre parametros, arquitectura interna detallada ni datos de entrenamiento del modelo base en la informacion proporcionada; esta ficha se limita a lo documentado en la model card del repositorio ONNX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de deteccion de objetos (RF-DETR, modelo base `Roboflow/rf-detr-large`) exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | `fp32`, `fp16`, `int16` (A16W8), `int8` estatico (W8A8), `q8` dinamico (int8 en pesos y activaciones) |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El repositorio contiene grafos ONNX exportados de `Roboflow/rf-detr-large`, un modelo de deteccion de objetos basado en transformer (RF-DETR). Cada componente se publica como `onnx/{component}_{precision}.onnx` acompanado de sus pesos externos `*.onnx_data`, y el decoder puede cargarse como grafo fusionado o como par dividido. La model card no detalla la arquitectura interna del modelo base, el numero de parametros, los datos de entrenamiento ni si hubo tecnicas de ajuste (RLHF/DPO no aplica a un detector).

Las precisiones disponibles son: `fp32` (pesos y computo float32, grafo de referencia), `fp16` (pesos y computo float16), `int16` (activaciones int16 y pesos int8, A16W8), `int8` (cuantizacion estatica W8A8) y `q8` (cuantizacion dinamica int8 en pesos y activaciones). El autor indica que las variantes que perdian calidad o no aportaban nada fueron eliminadas y no se listan. La fidelidad se mide como similitud coseno de las salidas frente al grafo float32 sobre entradas reales (1 = identico).

## Capacidades

- Deteccion de objetos en imagenes mediante pipeline `object-detection`.
- Inferencia en GPU (CUDA), CPU, WebGPU y WASM segun la precision.
- Ejecucion en navegador con `onnxruntime-web` 1.30 o superior (WebGPU y WASM).
- Ejecucion en NPU, TensorRT, WebNN y WASM en las precisiones `int16` e `int8`.
- Carga directa desde Python, C++, C# y transformers.js mediante ONNX Runtime.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes ni multilingues.

## Casos de uso

- Deteccion de objetos en navegador: cargando el grafo `fp16` o `fp32` con `onnxruntime-web/webgpu` (1.30 o superior) se puede ejecutar deteccion en cliente sin backend, con 71.4 runs/s en `fp16` sobre RTX 4070 Ti.
- Vigilancia y analitica de video en edge: el grafo `int8` (40 MB, 227 MB de memoria en carga ligera, 2.2 runs/s en CPU i7-8700K) permite desplegar deteccion en dispositivos sin GPU dedicada.
- Aplicaciones moviles o embebidas con NPU: la variante `int16` (A16W8, 40 MB, fidelidad 0.996) esta pensada para NPU, WebNN y WASM, con calidad practicamente identica a float32.
- Procesamiento por lotes en servidor con CPU: `q8` (34 MB, 252 MB de memoria, 1.7 runs/s) ofrece la huella mas pequena para pipelines de CPU donde el throughput no es critico.
- Integracion en aplicaciones .NET o C++: los grafos ONNX se cargan directamente con ONNX Runtime en C# o C++, sin dependencias de Python.
- Prototipado rapido con transformers.js: el formato ONNX permite usar el modelo en ecosistemas JavaScript sin reexportar pesos.
- Control de calidad industrial en tiempo real: con `fp16` en GPU de consumo (71.4 runs/s) se pueden inspeccionar lineas de produccion a velocidad de video.

## Benchmarks y rendimiento

La model card proporciona medidas de fidelidad, velocidad y memoria por precision, tomadas en una NVIDIA RTX 4070 Ti (12 GB) con CUDA y en un Intel i7-8700K, con ONNX Runtime 1.29. La fidelidad es la similitud coseno frente al grafo float32; un run es una llamada de cada componente sobre entradas grabadas.

| Precision | Tamano | Ejecuta en | Fidelidad | Velocidad | Memoria |
|---|---|---|---|---|---|
| `fp32` | 122 MB | GPU, CPU, WebGPU, WASM | referencia | 67.7 runs/s (GPU) | 803 MB |
| `fp16` | 62 MB | GPU, CPU, WebGPU, WASM | 0.985 | 71.4 runs/s (GPU) | 497 MB |
| `int16` | 40 MB | NPU, CPU, WebNN, WASM | 0.996 | no disponible | no disponible |
| `int8` | 40 MB | NPU, TensorRT, CPU, WebNN, WASM | 0.913 | 2.2 runs/s (CPU) | 227 MB |
| `q8` | 34 MB | CPU, WASM | 0.964 | 1.7 runs/s | 252 MB |

No se han publicado resultados de benchmarks de deteccion (mAP, COCO, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: entre 34 MB y 122 MB de pesos segun precision; el proceso completo ocupa entre 227 MB (`int8`) y 803 MB (`fp32`) en carga ligera.
- GPU recomendadas: cualquier GPU con CUDA para `fp32`/`fp16`; la medicion de referencia se hizo en una RTX 4070 Ti (12 GB). `int8` puede ejecutarse en TensorRT.
- Cabe en GPU de consumo: si, con amplio margen; incluso `fp32` ocupa 803 MB de memoria de proceso.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), `onnxruntime-web` (WebGPU y WASM, version 1.30 o superior), TensorRT, WebNN y NPU.
- Latencia y throughput: 67.7 runs/s (`fp32`, GPU), 71.4 runs/s (`fp16`, GPU), 2.2 runs/s (`int8`, CPU i7-8700K), 1.7 runs/s (`q8`, CPU). No hay datos de latencia por imagen ni de `int16`.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Younicorn/rf-detr-large-ONNX` | Detector ONNX cuantizado (base RF-DETR large) | 34-122 MB por grafo | no aplica | apache-2.0 | Hugging Face |
| `Roboflow/rf-detr-large` | Detector RF-DETR large (modelo base) | no disponible | no aplica | apache-2.0 | Hugging Face |
| Otras variantes ONNX de RF-DETR | no disponible | no disponible | no aplica | no disponible | no disponible |

No se dispone de datos de rendimiento (mAP) del modelo base ni de alternativas comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa de deteccion.

## Limitaciones y advertencias

- No se han publicado metricas de deteccion (mAP, precision/recall) en la informacion disponible; la fidelidad coseno mide parecido con float32, no calidad de deteccion.
- La cuantizacion `int8` reduce la fidelidad a 0.913 frente a float32; para aplicaciones sensibles conviene validar `int16` (0.996) o `fp16` (0.985).
- En navegador, el import plano `onnxruntime-web` usa un proveedor WebGPU antiguo que puede dar salidas incorrectas con algunos grafos `fp16`; es necesario `onnxruntime-web/webgpu` 1.30 o superior.
- Las medidas de velocidad y memoria se tomaron en carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen mas.
- El modelo es exclusivamente de vision: no procesa texto ni idiomas.
- Licencia Apache 2.0 heredada de `Roboflow/rf-detr-large`; permite uso comercial con las obligaciones habituales de la licencia.
- No hay informacion sobre sesgos del modelo base ni sobre dominios de imagenes para los que fue entrenado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/rf-detr-large-ONNX
- Modelo base: https://huggingface.co/Roboflow/rf-detr-large
