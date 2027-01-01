# Younicorn/yolo26x-obb-ONNX

## Resumen

YOLO26x-obb-ONNX es una exportación a formato ONNX del modelo YOLO26x-OBB de Ultralytics, una variante de detección orientada (oriented bounding boxes, OBB) del modelo YOLO26 en su tamaño "x" (extra grande). El repositorio, publicado por el usuario Younicorn, ofrece los grafos ONNX listos para inferencia en múltiples precisiones (fp32 y fp16), con los pesos externos adjuntos, de modo que cualquier runtime compatible con ONNX puede cargarlos directamente. El pipeline declarado es `object-detection`.

El interés de esta ficha reside en que no se trata de un modelo nuevo entrenado por el autor, sino de una conversión reproducible del checkpoint oficial de Ultralytics a ONNX, con medidas empíricas de fidelidad, velocidad y memoria sobre hardware concreto (RTX 4070 Ti de 12 GB e Intel i7-8700K con ONNX Runtime 1.29). Es relevante para desarrolladores que necesitan desplegar detección orientada en entornos sin PyTorch (C++, C#, JavaScript en navegador con WebGPU o WASM) y que quieren comparar el coste de cada precisión antes de integrarla.

La licencia es AGPL-3.0, heredada del checkpoint original. No se declaran idiomas ni se publican benchmarks de calidad del modelo base en la información disponible; la única métrica de calidad reportada es la fidelidad de los grafos ONNX respecto al grafo fp32 de referencia.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detección de objetos YOLO con cabecera OBB (oriented bounding boxes); grafo exportado en ONNX |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión, sin ventana de contexto textual) |
| Tipos de cuantizacion | fp32 y fp16 (las variantes que perdían calidad o no aportaban ventaja fueron eliminadas) |
| Idiomas soportados | No disponible |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`); nombres `onnx/{component}_{precision}.onnx` |

## Arquitectura y entrenamiento

El modelo es YOLO26x-obb, una red de detección de objetos de la familia YOLO26 de Ultralytics en su variante orientada a cajas giradas (OBB), pensada para objetos con orientación arbitraria, como vistas aéreas de satélite o drones. El autor no entrena el modelo: toma el checkpoint oficial `yolo26x-obb.pt` publicado en los assets de Ultralytics y lo exporta a ONNX en dos precisiones (fp32 y fp16), separando los pesos externos en ficheros `.onnx_data`.

El detalle técnico más relevante es el proceso de selección de variantes: solo se publican las precisiones que conservan fidelidad respecto al grafo fp32 de referencia. La fidelidad se mide como similitud coseno de las salidas frente al grafo float32 en entradas reales (1 = idéntico); en fp16 la fidelidad reportada es 1.000 con un 100,00 % de calidad sobre la etiqueta `vision aerial-obb`. Los detalles del entrenamiento original (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades

- Detección de objetos con cajas delimitadoras orientadas (OBB), adecuada para escenas aéreas o con objetos rotados.
- Inferencia mediante ONNX Runtime en Python, C++, C# y transformers.js.
- Ejecución en navegador con WebGPU y WASM, requiriendo onnxruntime-web 1.30 o superior para WebGPU.
- Ejecución en GPU (CUDA) y CPU.
- Dos precisiones disponibles: fp32 (referencia) y fp16 (con fidelidad 1.000 respecto a fp32).
- No se declaran capacidades de tool calling, razonamiento multi-paso, agentes ni multilingüismo en la información disponible.

## Casos de uso

- Detección de vehículos y embarcaciones en imágenes aéreas o de satélite: el modelo está específicamente entrenado para OBB en `vision aerial-obb`, por lo que las cajas giradas se ajustan mejor que los rectángulos axis-aligned cuando los objetos aparecen en ángulos arbitrarios.
- Despliegue en aplicación web sin backend: con `onnxruntime-web` 1.30+ y el proveedor WebGPU (o WASM), el grafo fp16 (116 MB) puede ejecutarse en el navegador para demos interactivas o herramientas internas de anotación.
- Integración en pipeline C++ o C# sin dependencia de PyTorch: los grafos ONNX con pesos externos se cargan directamente en ONNX Runtime, simplificando la distribución de binarios y reduciendo el tamaño del despliegue.
- Procesamiento en CPU en entornos sin GPU: el autor publica precisiones destinadas a CPU y declara ejecución en CPU, útil para servidores modestos o dispositivos edge donde no hay acelerador.
- Prototipado rápido de aplicaciones de visión: la disponibilidad de fp32 (grafo de referencia) y fp16 en un único repositorio permite comparar fidelidad y velocidad sin reexportar el modelo.
- Análisis de imágenes de dron para inventario o conteo: la capacidad OBB permite estimar orientación y área de objetos alargados (vehículos, contenedores) en capturas cenitales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad del modelo base (mAP, MMLU, HumanEval, etc.) en la información disponible. El autor reporta únicamente métricas de fidelidad y rendimiento de la conversión ONNX sobre una RTX 4070 Ti (12 GB) e Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamaño | Ejecuta en | Fidelidad a fp32 | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp32 | 231 MB | GPU, CPU, WebGPU, WASM | Referencia | 34,6 imágenes/s (GPU) | 827 MB |
| fp16 | 116 MB | GPU, CPU, WebGPU, WASM | 1,000 (100,00 % en `vision aerial-obb`) | 34,8 imágenes/s (GPU) | 529 MB |

La memoria indicada corresponde al consumo del proceso con carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime incrementan el uso.

## Requisitos de hardware

- VRAM estimada: los datos reportados son de memoria del proceso (827 MB en fp32, 529 MB en fp16) con carga ligera en una RTX 4070 Ti de 12 GB; no se desglosa el consumo de VRAM exacto.
- GPU recomendadas: el autor midió en una NVIDIA RTX 4070 Ti (12 GB); el modelo también declara ejecución en CPU.
- Cabe en GPU de consumo: sí, los grafos fp16 (116 MB) y fp32 (231 MB) son pequeños y la memoria reportada (529–827 MB) es compatible con GPUs de gama media.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), onnxruntime-web con WebGPU y WASM.
- Latencia y throughput: 34,6 imágenes/s en fp32 y 34,8 imágenes/s en fp16 en GPU (RTX 4070 Ti, ONNX Runtime 1.29). No se reporta throughput en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLO26x-obb-ONNX (este) | No disponible | No aplica | 34,6–34,8 img/s en RTX 4070 Ti; fidelidad fp16 1,000 | AGPL-3.0 | Hugging Face (ONNX) |
| YOLO26x-obb (checkpoint Ultralytics) | No disponible | No aplica | No disponible | AGPL-3.0 | Assets de Ultralytics (`.pt`) |
| Otras variantes YOLO OBB de terceros | No disponible | No aplica | No disponible | Variable | No disponible |

La única comparación directa posible en la información disponible es entre el grafo ONNX y el checkpoint `.pt` original de Ultralytics, del que deriva. No se han encontrado datos de modelos comparables alternativos en la información proporcionada.

## Limitaciones y advertencias

- Licencia AGPL-3.0: cualquier uso, incluido el servicio en red, obliga a liberar el código fuente bajo la misma licencia. Para uso comercial propietario es necesario contactar con Ultralytics para una licencia comercial.
- El modelo base no ha sido entrenado por el autor de la ficha; la responsabilidad sobre el rendimiento recae en el checkpoint oficial de Ultralytics.
- No se publican métricas de precisión (mAP) ni detalles del dataset de entrenamiento; no es posible evaluar el rendimiento real en dominios distintos a `vision aerial-obb`.
- Riesgo de alucinación/detecciones falsas inherente a modelos de detección sin umbrales de confianza documentados en la ficha.
- Ejecución en navegador: con el proveedor WebGPU antiguo (`onnxruntime-web` sin el import `webgpu`) algunos grafos fp16 producen salidas incorrectas; es obligatorio usar onnxruntime-web 1.30 o superior con `executionProviders: ["webgpu"]`.
- La memoria reportada corresponde a carga ligera; lotes mayores o la piscina de memoria por defecto de ONNX Runtime consumen más.
- No se declaran idiomas ni capacidades textuales; el modelo es exclusivamente de visión.
- Sin datos de sesgos conocidos en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/yolo26x-obb-ONNX
- Checkpoint original (assets de Ultralytics): https://github.com/ultralytics/assets/releases/latest/download/yolo26x-obb.pt
