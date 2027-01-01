# Younicorn/yolo26n-obb-ONNX

## Resumen

Yolo26n-obb-ONNX es un repositorio de grafos ONNX exportados del modelo Ultralytics yolo26n-obb (variante nano orientada a deteccion de objetos rotados, OBB, es decir, orientated bounding boxes). Lo publica el usuario Younicorn y su proposito es ofrecer el modelo en formato ONNX listo para consumir desde cualquier runtime compatible (ONNX Runtime en Python, C++, C#, onnxruntime-web para navegador, etc.) sin depender del pipeline de PyTorch original.

El repositorio incluye dos precisiones: fp32 (10 MB, pesos y computo en float32) y fp16 (6 MB, pesos y computo en float16), con pesos externos almacenados junto a cada grafo (`*.onnx_data`). Incluye tambien el grafo fp32 de referencia a partir del cual se derivan el resto. Segun la model card, la fidelidad frente al grafo float32 se mide por similitud coseno, y la precision fp16 conserva una fidelidad de 1.000 y una metrica de calidad de "vision aerial-obb" del 92,63 % (dato reportado tal cual por el autor, interpretado como fidelidad relativa al fp32 en ese dominio de imagenes aereas).

Es relevante ahora por dos motivos: primero, permite ejecutar el modelo en el navegador via onnxruntime-web 1.30+ con backend WebGPU, algo que la exportacion solo-PyTorch no facilita; segundo, expone el modelo con licencia AGPL-3.0 y un tamaño muy pequeno (6-10 MB), lo que lo hace adecuado para inferencia en el edge y despliegues sin GPU dedicada. El modelo base soporta deteccion con cajas orientadas, util en imagenes aereas/satelitales o documentos con rotacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN tipo YOLO (familia Ultralytics YOLO, variante nano OBB) |
| Parametros totales | no disponible (tamano del grafo: 10 MB fp32, 6 MB fp16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | fp32 y fp16 (grafos ONNX; pesos externos `*.onnx_data`) |
| Idiomas soportados | no disponible / no aplica (modelo de vision) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (con pesos externos `*.onnx_data`) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna ni el proceso de entrenamiento del modelo base. Segun la informacion disponible, se trata de una exportacion a ONNX del modelo `yolo26n-obb.pt` publicado en los releases de `ultralytics/assets`. El sufijo "obb" indica una cabeza de deteccion de cajas delimitadoras orientadas (rotated bounding boxes), y "n" indica la variante nano, coherente con el tamano de 10 MB en fp32.

No se dispone de datos sobre el numero de tokens, dataset de entrenamiento, composicion, ni uso de RLHF/DPO (no aplica, al ser un modelo de deteccion). Tampoco se documenta ninguna innovacion tecnica adicional del exportador mas alla de la generacion de grafos fp32 y fp16 con pesos externos y su verificacion de fidelidad por similitud coseno frente al grafo float32 de referencia (fp16 reportado con fidelidad 1.000 y calidad 92,63 % en el dominio aerial-obb).

## Capacidades

- Deteccion de objetos con cajas delimitadoras orientadas (OBB) sobre imagenes.
- Inferencia en GPU (CUDA), CPU, navegador via WebGPU y navegador via WASM.
- Ejecucion multiplataforma a traves de ONNX Runtime (Python, C++, C#, onnxruntime-web), sin dependencia de PyTorch.
- Soporte de aceleracion hardware mediante providers de ONNX Runtime (CUDA, WebGPU, WASM).
- Procesamiento de imagenes en el navegador con onnxruntime-web 1.30 o superior.
- No dispone de capacidades de generacion de texto, codigo, matematicas, vision generativa, tool calling ni agentes, al no ser un modelo de lenguaje.

## Casos de uso

- Deteccion en imagenes aereas y satelitales: el modelo esta orientado a OBB, lo que permite localizar y orientar objetos como edificios, vehiculos o embarcaciones en imagenes con rotaciones arbitrarias; el autor reporta una metrica de calidad del 92,63 % en el dominio aerial-obb.
- Inferencia en el navegador: gracias a ONNX Runtime Web (WebGPU o WASM) el grafo puede cargarse directamente en una aplicacion web sin servidor de backend, usando onnxruntime-web 1.30 o superior para el provider WebGPU.
- Despliegue en edge y dispositivos con CPU: el grafo fp32 ocupa 10 MB y fp16 6 MB, lo que permite ejecutarlo en entornos con recursos limitados donde no cabe una instalacion completa de PyTorch.
- Integracion en aplicaciones C++/C#: cualquier programa ONNX Runtime carga los grafos y sus pesos externos directamente, lo que facilita integrar deteccion en aplicaciones de escritorio o embebidas.
- Revision de documentos con rotacion: la deteccion OBB es aplicable a documentos escaneados o formularios inclinados para localizar campos y elementos con orientacion.
- Pipelines de analisis de imagenes en produccion con liberacion de codigo: al estar bajo AGPL-3.0, encaja en proyectos que ya adoptan una licencia compatible con AGPL y necesitan un detector ligero exportable y portable.
- Prototipado rapido multiplataforma: al disponer de fp32 y fp16 en un único repositorio, es posible comparar calidad y rendimiento entre precisiones sin reexportar el modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (mAP, MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card incluye mediciones propias de rendimiento:

| Precision | Tamano | Ejecuta en | Calidad | Fidelidad a fp32 | Velocidad | Memoria |
|---|---|---|---|---|---|---|
| fp32 | 10 MB | GPU, CPU, WebGPU, WASM | referencia | referencia | 46,0 imagenes/s (GPU) | 283 MB |
| fp16 | 6 MB | GPU, CPU, WebGPU, WASM | vision aerial-obb: 92,63 % | 1,000 | 45,6 imagenes/s (GPU) | 313 MB |

Nota: las cifras se midieron en una NVIDIA RTX 4070 Ti (12 GB) e Intel i7-8700K con ONNX Runtime 1.29. La fidelidad es la similitud coseno de las salidas frente al grafo float32. La memoria es la del proceso en carga ligera; Batches mayores o el memory pool por defecto de ONNX Runtime consumen mas.

## Requisitos de hardware

- VRAM estimada: no disponible como cifra de VRAM; la memoria de proceso reportada es de 283 MB (fp32) y 313 MB (fp16) en carga ligera.
- GPU recomendadas: el autor mide sobre una NVIDIA RTX 4070 Ti (12 GB); no se listan modelos como A100, H100 o portatiles.
- Compatibilidad con GPU consumer: si, cabe en GPU consumer dado el tamano del grafo (6-10 MB) y la memoria de proceso medida (~300 MB); el modelo cabe incluso en GPU de gama baja con CUDA.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, WebGPU, WASM); en navegador, onnxruntime-web 1.30 o superior (import `onnxruntime-web/webgpu` para el provider WebGPU). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de vision ONNX.
- Latencia y throughput estimados: 46,0 imagenes/s en GPU para fp32 y 45,6 imagenes/s en GPU para fp16 (segun el autor, ONNX Runtime 1.29, RTX 4070 Ti).
- En CPU: el autor indica que se midio con i7-8700K para las precisiones destinadas a CPU, pero no publica cifras de velocidad en CPU.

## Comparativa con modelos similares

No se dispone de informacion comparativa con otros modelos en la documentacion proporcionada. Como referencia, el propio autor indica que los modelos alternativos derivados que perdian calidad o no aportaban mejoras fueron eliminados del repositorio; no se han incluido tablas comparativas frente a otros detectorores OBB equivalentes (por ejemplo, otras variantes YOLO OBB de Ultralytics).

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/yolo26n-obb-ONNX | no disponible (grafo 6-10 MB) | no aplica | 46,0 img/s GPU (fp32) | AGPL-3.0 | ONNX en Hugging Face |
| Otras variantes YOLO OBB (Ultralytics) | no disponible | no aplica | no disponible | AGPL-3.0 | releases de ultralytics/assets |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia AGPL-3.0: impone obligaciones de copyleft en red; el uso comercial en servicios o aplicaciones distribuidas puede exigir liberar el codigo fuente de la aplicacion, salvo que se disponga de licencia comercial de Ultralytics.
- Modelo de vision OBB: no soporta lenguaje, agentes, tool calling ni razonamiento textual; cualquier expectativa de LLM es erronea.
- Fidelidad reportada de fp16: el autor reporta 1.000 de similitud coseno, pero llama a la calidad "vision aerial-obb: 92,63 %"; conviene validar en dominio propio (no hay mAP publicado).
- Memoria: la mayor parte del consumo viene del proceso ONNX Runtime; el modelo en si pesa 6-10 MB.
- Compatibilidad del navegador: con un import plano de `onnxruntime-web` (antes de 1.30) algunos grafos fp16 dan salidas incorrectas; es necesario usar `onnxruntime-web/webgpu` 1.30 o superior.
- Pesos externos: los grafos dependen de ficheros `*.onnx_data` adyacentes; hay que distribuir ambos para cargar el modelo.
- Sin informacion sobre sesgos, dominios de entrenamiento, robustez ni restricciones de uso adicionales mas alla de lo indicado en la model card.
- No hay resultados de benchmarks estandar ni comparación publicada con modelos de la misma categoria.

## Enlaces

- [Hugging Face: Younicorn/yolo26n-obb-ONNX](https://huggingface.co/Younicorn/yolo26n-obb-ONNX)
- Modelo base Ultralytics (pesos .pt), referenciado en la model card: https://github.com/ultralytics/assets/releases/latest/download/yolo26n-obb.pt
- ONNX Runtime y onnxruntime-web (documentacion y libreria): no se han aportado URLs concretas en la busqueda web; el autor menciona onnxruntime-web 1.30 o superior con provider WebGPU y ONNX Runtime 1.29 para las mediciones.
