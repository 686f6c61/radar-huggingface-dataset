# Younicorn/yolo26m-seg-ONNX

## Resumen
`yolo26m-seg-ONNX` es un paquete de grafos ONNX exportados del modelo de segmentacion de instancias `yolo26m-seg.pt` publicado por Ultralytics (variante "m" de la familia YOLO26 en tarea de segmentacion). Lo distribuye el usuario Younicorn en Hugging Face e incluye en un unico repositorio todas las precisiones disponibles (`fp32` y `fp16`) con sus pesos externos `*.onnx_data` al lado.

El objetivo es permitir el despliegue del modelo en cualquier runtime compatible con ONNX Runtime (Python, C++, C#, transformers.js) sin depender de PyTorch, tanto en GPU (CUDA), como en CPU, WebGPU o WASM. La precision `fp16` ocupa 48 MB y mantiene una similitud coseno del 99,78 % frente al grafo `fp32` de referencia en el conjunto COCO-Seg, lo que la hace practica para entornos con memoria limitada y para ejecucion en navegador.

El repositorio es pequeno (0,1 GB) y tiene un uso muy reducido (93 descargas, 0 likes en el momento de la consulta). Su relevancia actual radica en servir como artefacto de inferencia listo para produccion de un modelo de segmentacion YOLO26 de ultima generacion bajo licencia AGPL-3.0.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional YOLO26 en tarea de segmentacion de instancias, exportada a ONNX |
| Parametros totales | no disponible (el paquete ocupa 95 MB en fp32 y 48 MB en fp16, pero no se indica el numero de parametros) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de vision; no aplica ventana de contexto textual) |
| Tipos de cuantizacion | fp32 y fp16 (las variantes que perdieron calidad o no aportaron mejoria fueron eliminadas por el autor) |
| Idiomas soportados | no disponible (modelo de vision, no textual) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`), disponibles en `onnx/{component}_{precision}.onnx` |

## Arquitectura y entrenamiento
Se trata de la exportacion a ONNX del checkpoint oficial `yolo26m-seg.pt` de Ultralytics, la variante media ("m") de la familia YOLO26 para segmentacion de instancias. El grafo original es una red convolucional de deteccion/segmentacion YOLO; el repositorio no proporciona detalles adicionales sobre capas, bloques o componentes especificos de la exportacion.

No se publica informacion sobre datos de entrenamiento (numero de tokens, composicion del dataset, tecnicas de alineacion como RLHF o DPO, ni innovaciones tecnicas concretas) en la model card. La unica metrica declarada es la fidelidad numerica de `fp16` frente a `fp32` (similitud coseno 99,78 % / 1.000 reportada) y la calidad evaluada en `coco-seg`. Los grafos `fp32` y `fp16` se ejecutan indistintamente en GPU, CPU, WebGPU y WASM; para WebGPU se requiere `onnxruntime-web` 1.30 o posterior con el proveedor `onnxruntime-web/webgpu` y la opcion `executionProviders: ["webgpu"]`.

## Capacidades
- Segmentacion de instancias de imagenes: genera mascaras por objeto junto con sus cajas de deteccion.
- Inferencia en GPU CUDA, CPU, WebGPU y WASM a traves de ONNX Runtime (Python, C++, C#, transformers.js).
- Ejecucion en navegador con el proveedor WebGPU de ONNX Runtime (1.30+) o en modo WASM.
- Doble precision: `fp32` para maxima fidelidad y `fp16` para menor huella (48 MB frente a 95 MB).
- No dispone de capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes ni multilingues, al ser un modelo puramente de vision.

## Casos de uso
- Segmentacion en navegador sin backend: se puede cargar el grafo `fp16` con `onnxruntime-web` 1.30+ usando WebGPU y realizar segmentacion de imagenes del usuario directamente en el cliente, evitando enviar datos a un servidor.
- Procesado de imagenes por lotes en servidor con ONNX Runtime (Python o C++): insercion del grafo en un pipeline de vision para generar mascaras de objetos en flujos de analisis de imagen, con 33 imagenes/s medidos en una RTX 4070 Ti para `fp32`.
- Integracion en aplicaciones de escritorio en C#/C++: carga directa del ONNX con pesos externos, sin dependencia de PyTorch ni CUDA obligatoria, adecuado para herramientas de escritorio de edicion o inspeccion de imagenes.
- Despliegue en entornos CPU o sin GPU: la ejecucion WASM o CPU de ONNX Runtime permite segmentacion en dispositivos modestos aunque la model card no reporta velocidad en CPU.
- Aplicaciones edge con presupuesto de memoria reducido: el grafo `fp16` (48 MB y 439 MB de pico de proceso) encaja en equipos con poca RAM/VRAM y puede integrarse en contenedores ligeros.
- Prototipado rapido de producto con transformers.js: uso del modelo en demos web o extensiones que ya emplean el ecosistema JS/ONNX sin infraestructura adicional.
- Validacion de calidad de modelos de segmentacion: el grafo `fp32` sirve como referencia fidelidad 1.000 para comparar otras exportaciones o cuantizaciones.

## Benchmarks y rendimiento
La model card no publica resultados de benchmarks estandar (mAP, MMLU, HumanEval u otros). Los unicos datos numericos disponibles son los de fidelidad, velocidad y memoria del propio repositorio:

| Precision | Tamano | Ejecucion | Calidad / fidelidad | Velocidad | Memoria |
|---|---|---|---|---|---|
| `fp32` | 95 MB | GPU, CPU, WebGPU, WASM | referencia (fidelidad 1.000) | 33,3 imagenes/s (GPU) | 609 MB |
| `fp16` | 48 MB | GPU, CPU, WebGPU, WASM | coco-seg: 99,78 % de fidelidad frente a fp32; fidelidad 1.000 | 32,7 imagenes/s (GPU) | 439 MB |

Medido en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29 (GPU con CUDA). El autor aclara que la memoria corresponde a una carga ligera del proceso; lotes mayores o el pool de memoria por defecto de ONNX Runtime incrementan el consumo. No se midieron velocidades ni memoria en CPU/WebGPU/WASM.

## Requisitos de hardware
- GPU: validado en una NVIDIA RTX 4070 Ti (12 GB) con CUDA para `fp32` y `fp16` (33,3 y 32,7 imagenes/s respectivamente).
- Memoria: 609 MB de proceso con `fp32` y 439 MB con `fp16` en carga ligera; el pool de memoria por defecto de ONNX Runtime o lotes grandes consumen mas.
- CPU: compatible con ejecucion en CPU (probado en Intel i7-8700K), sin datos de velocidad publicados.
- Navegador: compatible con WebGPU (requiere `onnxruntime-web` 1.30 o posterior) y WASM; la model card advierte que el import antiguo de WebGPU en `onnxruntime-web` puede producir resultados incorrectos para algunos grafos `fp16`.
- Opciones de despliegue: ONNX Runtime en Python, C++, C#, transformers.js, o `onnxruntime-web` en navegador; no se indica soporte de vLLM, llama.cpp, Ollama ni TGI (no aplica a un modelo de vision).
- Latencia y throughput: 33,3 imagenes/s (`fp32`) y 32,7 imagenes/s (`fp16`) en RTX 4070 Ti; sin datos de latencia individual ni de throughput en CPU/WebGPU/WASM.

## Comparativa con modelos similares
No hay informacion en la model card sobre modelos comparables. Como referencia de la propia familia, el repositorio solo incluye las variantes `fp32` y `fp16` del mismo `yolo26m-seg.pt` y no publica resultados frente a otros pesos YOLO, versiones `n`/`s`/`l`/`x` ni frente a otros modelos de segmentacion (SAM, Mask R-CNN, etc.). No disponible.

## Limitaciones y advertencias
- Licencia AGPL-3.0 (heredada de Ultralytics): el uso comercial de codigo derivado puede exigir liberar el codigo fuente; revisar implicaciones antes de integrarlo en productos cerrados.
- Fidelidad de `fp16`: aunque se reporta 99,78 % de similitud coseno frente a `fp32`, existe una diferencia pequena que puede ser relevante en tareas sensibles; para maxima precision usar `fp32`.
- Compatibilidad WebGPU: con el import antiguo de `onnxruntime-web` algunos grafos `fp16` dan salidas incorrectas segun el autor; es necesario `onnxruntime-web` 1.30 o posterior con `onnxruntime-web/webgpu`.
- Consumo de memoria dependiente del runtime: el pool de memoria por defecto de ONNX Runtime o lotes mayores incrementan el uso declarado (609 MB / 439 MB en carga ligera).
- El repositorio no documenta rendimiento en CPU, WebGPU ni WASM, ni limites de tamano de imagen o licencia adicional; no hay informacion sobre sesgos del modelo de segmentacion.
- Uso muy bajo (93 descargas, 0 likes) y mantenimiento por un usuario individual (Younicorn): conviene verificar la integridad de los pesos externos `*.onnx_data` al descargarlos.

## Enlaces
- Hugging Face: https://huggingface.co/Younicorn/yolo26m-seg-ONNX
- Checkpoint original: https://github.com/ultralytics/assets/releases/latest/download/yolo26m-seg.pt
