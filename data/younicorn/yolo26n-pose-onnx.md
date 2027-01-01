# Younicorn/yolo26n-pose-ONNX

## Resumen

yolo26n-pose-ONNX es un repositorio de grafos ONNX exportados del modelo YOLO26n-pose de Ultralytics, orientado a la deteccion de puntos clave (keypoint detection) sobre personas. Lo publica el usuario Younicorn en Hugging Face y no entrena un modelo nuevo: convierte los pesos oficiales `yolo26n-pose.pt` a formato ONNX en dos precisiones (fp32 y fp16) para que cualquier runtime de ONNX Runtime pueda cargarlos directamente.

El interes practico esta en la portabilidad: los grafos funcionan en Python, C++, C#, transformers.js, WebGPU y WASM con ONNX Runtime, lo que permite ejecutar estimacion de pose en navegador o en entornos sin PyTorch. El autor documenta fidelidad frente al grafo float32, tamano, velocidad y consumo de memoria medidos sobre una RTX 4070 Ti y un Intel i7-8700K.

Es relevante para desarrolladores que necesitan un detector de pose ligero (13 MB en fp32, 7 MB en fp16) desplegable en cliente o edge con un coste de integracion minimo. La licencia AGPL-3.0 heredada de Ultralytics condiciona su uso en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO (red de deteccion de un solo paso con cabeza de keypoints); grafo ONNX exportado desde yolo26n-pose.pt |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | fp32 y fp16 (variantes sin ganancia de calidad fueron eliminadas) |
| Idiomas soportados | no aplica (entrada de imagen) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El repositorio contiene grafos ONNX derivados de los pesos oficiales `yolo26n-pose.pt` de Ultralytics. No se aporta informacion sobre la arquitectura interna concreta de la variante "26n" ni sobre el proceso de entrenamiento (numero de tokens o imagenes, composicion del dataset, uso de RLHF/DPO no aplica). La tarjeta indica unicamente que se publican "ONNX graphs" con dos precisiones: `fp32` (pesos y computo en float32) y `fp16` (pesos y computo en float16).

La innovacion tecnica documentada es la propia exportacion multi-precision con pesos externos (`component_precision.onnx` acompanado de `*.onnx_data`), junto con mediciones de fidelidad respecto al grafo float32 de referencia. Para `fp16` se reporta fidelidad 1.000 respecto a fp32 en cosine similarity sobre entradas reales, y una calidad en `coco-pose` de 91.46 %.

## Capacidades

- Deteccion de puntos clave (pose estimation) sobre imagenes, con pipeline `keypoint-detection`.
- Ejecucion en GPU, CPU, WebGPU y WASM mediante ONNX Runtime.
- Carga directa desde Python, C++, C#, transformers.js y onnxruntime-web.
- Precision fp32 como referencia y fp16 como variante compacta de alta fidelidad (1.000 frente a fp32).
- No soporta generacion de texto, codigo ni capacidades linguisticas: no es un modelo de lenguaje.
- No hay informacion sobre tool calling, agentes o modo de razonamiento; no aplica.

## Casos de uso

- Estimacion de pose en navegador: usar `onnxruntime-web` (1.30 o superior) con `executionProviders: ["webgpu"]` para cargar el grafo fp16 (7 MB) y detectar keypoints en streaming de camara sin backend.
- Analisis de ejercicio en aplicaciones moviles o web: el modelo ligero (13 MB fp32 / 7 MB fp16) permite contar repeticiones o corregir postura en cliente con latencia baja.
- Procesado de video en edge: ejecutando sobre CPU con WASM o sobre GPU integrada, es adecuado para vigilancia de ergonomia o seguridad en planta.
- Control de calidad en ropa deportiva o moda: extraer keypoints para medir ajustes o posturas en lotes de imagenes en pipelines de C# o Python.
- Integracion en pipelines .NET o C++ existentes: al no depender de PyTorch, se puede enlazar con ONNX Runtime y reutilizar el codigo de aplicaciones de escritorio ya desplegadas.
- Prototipado rapido de animacion o avatares: los keypoints extraidos sirven como entrada a sistemas de rigging o retargeting en tiempo casi real.
- Deteccion de caidas o posturas anomalas: a 47.2 imagenes/s en GPU (fp32) permite procesar camaras a 30 fps con margen.

## Benchmarks y rendimiento

Datos medidos por el autor sobre una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Dispositivos | Calidad (coco-pose) | Fidelidad a fp32 | Velocidad | Memoria |
|---|---|---|---|---|---|---|
| fp32 | 13 MB | GPU, CPU, WebGPU, WASM | referencia | referencia | 47.2 imagenes/s (GPU) | 285 MB |
| fp16 | 7 MB | GPU, CPU, WebGPU, WASM | 91.46 % | 1.000 | 42.0 imagenes/s (GPU) | 315 MB |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc. no aplican al modelo).

## Requisitos de hardware

- Memoria: 285 MB en proceso para fp32 y 315 MB para fp16 en carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- GPU: medido en RTX 4070 Ti (12 GB) con CUDA; cabe con holgura en tarjetas consumer con 2 GB o mas. No se reportan mediciones en A100, H100 ni otras GPU de datacenter.
- Consumer GPU: si, cabe en cualquier GPU consumer moderna al ocupar menos de 0,5 GB de memoria en carga ligera.
- CPU: soportado mediante ONNX Runtime (medido con i7-8700K para las precisiones destinadas a CPU; el rendimiento concreto por precision no aparece en la tabla).
- Web: WebGPU con onnxruntime-web 1.30 o superior; WASM desde cualquiera de las dos importaciones de onnxruntime-web.
- Despliegue: ONNX Runtime (Python, C++, C#, onnxruntime-web), transformers.js; vLLM, llama.cpp, Ollama y TGI no son aplicables a modelos de vision ONNX.
- Latencia y throughput: 47.2 imagenes/s en fp32 y 42.0 imagenes/s en fp16 sobre RTX 4070 Ti.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yolo26n-pose-ONNX | no disponible | no aplica | 91.46 % en coco-pose (fp16), 47.2 img/s fp32 en RTX 4070 Ti | AGPL-3.0 | Hugging Face, pesos ONNX fp32/fp16 |
| yolo26n-pose.pt (Ultralytics) | no disponible | no aplica | referencia de calidad | AGPL-3.0 | Repositorio de assets de Ultralytics |
| Otras variantes ONNX de YOLO-pose | no disponible | no aplica | no disponible | AGPL-3.0 | Repositorios de la comunidad |

No se dispone de datos comparativos adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia AGPL-3.0 heredada de `yolo26n-pose.pt`: el uso en productos comerciales cerrados exige cumplir obligaciones de apertura o licenciamiento comercial con Ultralytics.
- Grafo fp16 en navegador: con la importacion simple `onnxruntime-web` (proveedor WebGPU antiguo) algunos grafos fp16 producen salidas incorrectas; es obligatorio `onnxruntime-web/webgpu` 1.30 o superior.
- Los pesos externos (`*.onnx_data`) deben viajar junto al `.onnx`; no son autosuficientes.
- No se documentan sesgos ni rendimiento por demografia o dominio distinto de `coco-pose`.
- No hay informacion sobre precision en imagenes de baja resolucion, oclusiones o grupos numerosos.
- El modelo y los grafos derivan de pesos de terceros; el autor del repositorio no aporta datos de entrenamiento ni garantias adicionales.
- No se publica el numero de parametros ni arquitectura interna de la variante `n`.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/yolo26n-pose-ONNX
- Pesos originales (Ultralytics): https://github.com/ultralytics/assets/releases/latest/download/yolo26n-pose.pt
- ONNX Runtime Web: https://onnxruntime.ai/docs/tutorials/web/
