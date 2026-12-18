# Younicorn/yolo26m-seg-ONNX

## Resumen

`yolo26m-seg-ONNX` es un paquete de grafos ONNX derivados del modelo Ultralytics `yolo26m-seg.pt`, una red de segmentacion de instancias de la familia YOLO (variante media, tarea de segmentacion). Lo publica el usuario Younicorn en Hugging Face y su proposito es ofrecer el modelo en formato ONNX listo para consumir desde cualquier runtime ONNX Runtime (Python, C++, C#, transformers.js) sin depender del ecosistema PyTorch ni de Ultralytics.

El repositorio agrupa todas las precisiones en un mismo lugar bajo la ruta `onnx/{component}_{precision}.onnx`, con los pesos externos en ficheros `*.onnx_data` adyacentes. Se publican dos precisiones utiles (`fp32` y `fp16`); el autor indica que las variantes que perdian calidad o no aportaban nada fueron eliminadas. El grafo `fp32` se incluye como referencia de fidelidad.

Es relevante porque permite desplegar segmentacion de instancias en entornos sin PyTorch, incluido navegador via WebGPU y WASM con `onnxruntime-web` 1.30 o superior, y porque documenta mediciones concretas de tamano, velocidad, memoria y fidelidad frente al grafo `fp32`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal YOLO (familia Ultralytics `yolo26m-seg`), tarea de segmentacion de instancias; exportada a grafo ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: modelo de vision) |
| Tipos de cuantizacion | `fp32` y `fp16` (variantes con perdida de calidad o sin ganancia fueron eliminadas) |
| Idiomas soportados | no disponible (modelo de vision, sin entrada de texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`); ruta `onnx/{component}_{precision}.onnx` |

## Arquitectura y entrenamiento

El modelo original es `yolo26m-seg.pt`, de Ultralytics, una red de la familia YOLO para segmentacion de instancias (deteccion de objetos con mascara por instancia). El repositorio no documenta la arquitectura interna (backbone, neck, cabezas), el numero de parametros, ni los datos de entrenamiento; no se indica numero de tokens, composicion del dataset ni si hubo RLHF/DPO (no aplica en un modelo de vision de este tipo).

La aportacion del repositorio es la exportacion a ONNX en dos precisiones. El autor indica que `fp16` alcanza una fidelidad del 99,78 % (similitud coseno de las salidas frente al grafo `fp32` sobre entradas reales, en la tarea `coco-seg`). Se documenta tambien que el proveedor WebGPU antiguo incluido en el import plano de `onnxruntime-web` produce salidas incorrectas con algunos grafos `fp16`, por lo que se recomienda `onnxruntime-web/webgpu` 1.30 o superior.

## Capacidades

- Segmentacion de instancias en imagenes: genera mascaras por objeto ademas de las detecciones.
- Inferencia en GPU (CUDA), CPU, WebGPU y WASM mediante ONNX Runtime.
- Ejecucion en navegador con `onnxruntime-web` 1.30 o superior (WebGPU y WASM).
- Integracion en programas ONNX Runtime en Python, C++, C# y transformers.js.
- Soporte de precision `fp32` y `fp16`, con pesos externos `*.onnx_data`.
- No dispone de generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues: es un modelo puramente de vision.

## Casos de uso

- Segmentacion de objetos en pipelines de vision por computador en produccion: se carga el grafo ONNX en ONNX Runtime (C++ o Python) y se obtienen mascaras por instancia sin arrastrar PyTorch ni Ultralytics; adecuado por su formato ligero (95 MB en `fp32`, 48 MB en `fp16`) y su portabilidad entre lenguajes.
- Procesamiento en el navegador: aplicaciones web que segmentan imagenes en cliente usando `onnxruntime-web/webgpu` 1.30 o superior; `fp16` reduce el tamano a 48 MB y la memoria a 439 MB, lo que facilita la carga en navegador.
- Analisis de imagenes en servidores sin GPU: el grafo `fp32` corre en CPU con ONNX Runtime, util para entornos donde no hay CUDA disponible.
- Edicion y anotacion asistida de imagenes: generacion automatica de mascaras para herramientas de recorte o retoque, aprovechando la salida de segmentacion de instancias.
- Control de calidad industrial o conteo de objetos: deteccion y segmentacion de piezas en lineas de produccion con inferencia a 33,3 imagenes/s en GPU (RTX 4070 Ti, `fp32`), suficiente para flujos en tiempo real moderado.
- Prototipado rapido en C# o transformers.js: al publicarse como ONNX estandar, se integra en aplicaciones de escritorio .NET o en ecosistemas JavaScript sin conversiones adicionales.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (medidos en una NVIDIA RTX 4070 Ti de 12 GB y un Intel i7-8700K con ONNX Runtime 1.29):

| Precision | Tamano | Ejecucion | Calidad (fidelidad a fp32) | Velocidad | Memoria |
|---|---|---|---|---|---|
| `fp32` | 95 MB | GPU, CPU, WebGPU, WASM | referencia (float32) | 33,3 imagenes/s (GPU) | 609 MB |
| `fp16` | 48 MB | GPU, CPU, WebGPU, WASM | 99,78 % (coco-seg) | 32,7 imagenes/s (GPU) | 439 MB |

No se han publicado resultados de benchmarks estandar (mAP, mask mAP) en la informacion disponible. La velocidad y la memoria corresponden a carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen mas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; la model card reporta memoria del proceso de 609 MB (`fp32`) y 439 MB (`fp16`) en carga ligera.
- GPU recomendadas: el autor midio en una NVIDIA RTX 4070 Ti (12 GB) con CUDA; no se documentan otras GPU.
- Cabe en GPU de consumo: si, con margen amplio dado el consumo de memoria reportado (menos de 1 GB en carga ligera).
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), `onnxruntime-web` 1.30 o superior para WebGPU y WASM. No se mencionan vLLM, llama.cpp ni Ollama (no aplican a un modelo de vision ONNX).
- Latencia y throughput: 33,3 imagenes/s en GPU para `fp32` y 32,7 imagenes/s para `fp16` (RTX 4070 Ti, ONNX Runtime 1.29). No se reportan datos de CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `yolo26m-seg-ONNX` (este) | no disponible | no aplica | 33,3 img/s GPU (`fp32`), fidelidad `fp16` 99,78 % | AGPL-3.0 | Hugging Face, ONNX |
| `yolo26m-seg.pt` (Ultralytics original) | no disponible | no aplica | no disponible en esta ficha | AGPL-3.0 | GitHub Ultralytics |
| Otras variantes YOLO-seg de Ultralytics (n/s/l/x) | no disponible | no aplica | no disponible | AGPL-3.0 | GitHub Ultralytics |

La comparativa se limita al modelo original del que deriva y a otras variantes de la misma familia; no se dispone de datos de benchmarks para comparar con alternativas de segmentacion de instancias (por ejemplo, Mask R-CNN o SAM) en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia AGPL-3.0: impone obligaciones de copyleft fuerte; el uso comercial en productos propietarios o servicios en red requiere evaluar el cumplimiento (ofrecer el codigo fuente) o negociar licencia con Ultralytics.
- Modelo de vision: no procesa texto ni tiene capacidades de lenguaje, razonamiento o agentes.
- Calidad `fp16`: la fidelidad frente a `fp32` es del 99,78 %, no identica; para casos sensibles conviene usar `fp32` como referencia.
- WebGPU: con el import plano de `onnxruntime-web` (proveedor WebGPU antiguo) algunos grafos `fp16` dan salidas incorrectas; es obligatorio `onnxruntime-web/webgpu` 1.30 o superior.
- Memoria: las cifras reportadas son de carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- Sin datos de sesgos, robustez ni rendimiento fuera del dominio de entrenamiento original (COCO-seg) en la informacion disponible.
- El autor ha eliminado variantes de cuantizacion que perdian calidad; no hay versiones int8 ni otras precisiones publicadas.
- No se documentan parametros totales, arquitectura interna ni datos de entrenamiento del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/yolo26m-seg-ONNX
- Modelo original (Ultralytics assets): https://github.com/ultralytics/assets/releases/latest/download/yolo26m-seg.pt
