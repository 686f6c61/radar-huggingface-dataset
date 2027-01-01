# Younicorn/yolo26x-ONNX

## Resumen

Younicorn/yolo26x-ONNX es un repositorio de grafos ONNX derivados de los pesos oficiales de YOLO26x (`yolo26x.pt`, distribuidos por Ultralytics), orientado a deteccion de objetos en imagen. El autor empaqueta en un unico repositorio todas las precisiones utiles del modelo original, con pesos externos (`*.onnx_data`) anexos a cada grafo, de modo que cualquier runtime de ONNX Runtime (Python, C++, C#, transformers.js) pueda cargarlos directamente.

El repositorio incluye dos precisiones publicadas, `fp32` (223 MB) y `fp16` (112 MB), tras descartar las variantes que perdian calidad o no aportaban nada. La `fp16` alcanza una fidelidad de 1.000 respecto al grafo `float32` en entradas reales y un F1 de 76,71 % en COCO val, ligeramente superior al 76,62 % del `fp32`, con 35,3 imagenes/s en GPU (RTX 4070 Ti) frente a 35,0 imagenes/s. El repo ocupa 0,4 GB en total, no declara parametros, contexto ni idiomas, y se publica bajo licencia AGPL-3.0, heredada de los pesos de Ultralytics.

Su relevancia actual esta en el despliegue multiplataforma: al ofrecer grafos ONNX listos para WebGPU y WASM (con onnxruntime-web 1.30 o superior), permite ejecutar un detector de objetos de gama alta tanto en servidor con CUDA como en navegador, sin reexportar los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector YOLO26x (familia Ultralytics) exportado a ONNX; detalles de arquitectura no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | `fp32` y `fp16` (variantes con perdida de calidad o sin ganancia fueron eliminadas) |
| Idiomas soportados | no disponible (pipeline de deteccion de objetos) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`); cada variante incluye grafo `component_{precision}.onnx` y datos auxiliares |

## Arquitectura y entrenamiento

El repositorio no contiene entrenamiento propio: son exportaciones a ONNX de los pesos `yolo26x.pt` publicados por Ultralytics en sus releases de assets. La arquitectura subyacente es la de la familia YOLO (detector en una pasada), aunque la ficha no detalla si es un transformer, CNN hibrida o una combinacion; los datos concretos de capas, atencion o backbone no estan disponibles en la informacion proporcionada. Se desconoce tambien el dataset de entrenamiento, el numero de tokens o imagenes, y si hubo etapas de RLHF/DPO (no aplica a un detector).

Los dos grafos publicados corresponden a computo en float32 y float16. El autor reporta fidelidad coseno de 1.000 de `fp16` respecto a `fp32` sobre entradas reales, y una concordancia del 99,91 % en COCO val-agreement, lo que indica que la version media precision mantiene practicamente las respuestas del grafo de referencia. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal, dado que no aplican a este tipo de modelo.

## Capacidades

- Deteccion de objetos en imagen con pipeline `object-detection` (clases y formato de salida segun el modelo YOLO26x original, no detallados).
- Inferencia en GPU con CUDA, CPU, WebGPU y WASM mediante ONNX Runtime.
- Ejecucion en navegador con onnxruntime-web 1.30 o posterior (`import onnxruntime-web/webgpu`, `executionProviders: ["webgpu"]`); la version antigua de WebGPU en `onnxruntime-web` puede producir salidas incorrectas con algunos grafos `fp16`.
- Integracion en programas ONNX Runtime de Python, C++, C# y transformers.js.
- Soporte de lotes (batch) variable; el autor advierte que lotes mayores o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- No dispone de capacidades de texto, razonamiento, codigo, tool calling, agentes ni multilingues: es unicamente un detector de objetos.

## Casos de uso

- Deteccion en servicios backend con GPU: cargar `onnx/fp16` en ONNX Runtime con provider CUDA para procesar flujos de camaras a ~35 imagenes/s en una RTX 4070 Ti, aprovechando el menor tamano (112 MB) y fidelidad 1.000 respecto a fp32.
- Procesamiento en navegador sin servidor: usar el grafo `fp16` con onnxruntime-web 1.30 y provider WebGPU para ejecutar deteccion en el cliente (por ejemplo, en una aplicacion web de analisis de imagenes) sin enviar fotos a un backend.
- Despliegue en dispositivos sin GPU: ejecutar el grafo `fp32` en CPU (el autor midio sobre Intel i7-8700K) para entornos con cargas bajas o intermitentes, donde el rendimiento por imagen no es critico.
- Pipelines de vision en C++ o C#: integrar el grafo directamente en aplicaciones de escritorio o sistemas embebidos con ONNX Runtime nativo, evitando dependencias de PyTorch o Ultralytics en produccion.
- Analisis de imagenes por lotes en investigacion: usar `fp32` como referencia (223 MB, 839 MB de memoria en carga ligera) para comparar resultados con otras variantes o para depurar diferencias de precision.
- Prototipado rapido con transformers.js: validar el detector en una demo web antes de invertir en infraestructura GPU dedicada, aprovechando que ambos grafos caben en memoria de consumer.

## Benchmarks y rendimiento

Datos publicados por el autor, medidos en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Plataformas | Calidad (COCO val) | Fidelidad a fp32 | Velocidad | Memoria del proceso |
|---|---|---|---|---|---|---|
| `fp32` | 223 MB | GPU, CPU, WebGPU, WASM | F1 76,62 % | referencia | 35,0 imagenes/s (GPU) | 839 MB |
| `fp16` | 112 MB | GPU, CPU, WebGPU, WASM | F1 76,71 %; agreement COCO val-agreement 99,91 % | 1.000 | 35,3 imagenes/s (GPU) | 529 MB |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada de inferencia: el autor reporta memoria de proceso de 839 MB para `fp32` y 529 MB para `fp16` en carga ligera; un batch mayor o el pool de memoria por defecto de ONNX Runtime consume mas.
- GPU recomendadas: el autor valido con una NVIDIA RTX 4070 Ti (12 GB) usando CUDA. Para este tamano de grafo, cualquier GPU con suficientes GB de VRAM y soporte CUDA deberia servir; no se han publicado medidas en otras GPU.
- Cabe en GPU de consumo: si, el propio autor lo midio en una RTX 4070 Ti; por el consumo de memoria (~0,5-0,8 GB), tambien cabria en tarjetas de gama media y baja con soporte CUDA.
- CPU: validado en Intel i7-8700K para las precisiones hechas para CPU (el autor no detalla velocidades en CPU).
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), onnxruntime-web (WebGPU y WASM, version 1.30 o posterior para WebGPU), transformers.js. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector de vision).
- Latencia y throughput: ~35 imagenes/s en GPU (RTX 4070 Ti) para ambas precisiones; latencia por imagen no publicada.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye datos de otros modelos comparables (otras exportaciones ONNX de YOLO u otros detectores) ni sus parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Licencia AGPL-3.0, heredada de los pesos `yolo26x.pt` de Ultralytics: implica obligaciones de copyleft de red para uso en servicios; conviene revisar las implicaciones antes de integrarlo en productos propietarios.
- El repositorio es solo una exportacion ONNX; no se documentan parametros, arquitectura exacta, dataset de entrenamiento ni clases detectadas, por lo que la trazabilidad tecnica depende del proyecto Ultralytics.
- Riesgo de alucinacion y sesgo: no hay informacion sobre sesgos del detector ni sobre el dataset empleado en el entrenamiento; el rendimiento reportado (F1 76,62 % en COCO val) implica una tasa de error no trivial (falsos positivos y falsos negativos).
- En navegador, usar `onnxruntime-web` 1.30 o posterior con el provider WebGPU: la version antigua de WebGPU en `onnxruntime-web` genera salidas incorrectas con algunos grafos `fp16`.
- El consumo de memoria crece con el batch y con el pool de memoria por defecto de ONNX Runtime; las cifras de 839 MB y 529 MB son de carga ligera.
- No dispone de capacidades de texto, contexto ni idiomas: cualquier tarea que requiera razonamiento o lenguaje debe combinarse con otro modelo.
- Los grafos `fp32` y `fp16` usan pesos externos (`*.onnx_data`) junto al grafo; el despliegue debe incluir ambos ficheros y no mezclar variantes.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/yolo26x-ONNX
- Pesos originales: https://github.com/ultralytics/assets/releases/latest/download/yolo26x.pt
- Ultralytics assets: https://github.com/ultralytics/assets
- ONNX Runtime (referencia del runtime recomendado): no disponible en la informacion proporcionada.
