# Younicorn/yolo26x-sem-ONNX

## Resumen

Younicorn/yolo26x-sem-ONNX es un repositorio de grafos ONNX exportados a partir del modelo de segmentación semántica yolo26x-sem de Ultralytics, distribuido por el usuario Younicorn en Hugging Face. El objetivo del proyecto es ofrecer el modelo en formato ONNX con pesos externos, de modo que cualquier programa basado en ONNX Runtime (Python, C++, C#, o el navegador mediante transformers.js y onnxruntime-web) pueda cargarlo directamente sin depender del stack original de PyTorch.

El repositorio publica dos precisiones activas, fp32 y fp16, además del grafo fp32 de referencia a partir del cual se construyen las demás variantes. Las variantes que perdían calidad o no aportaban mejora fueron eliminadas, según indica la model card. El repositorio ocupa 0,3 GB y declara la tarea image-segmentation, con licencia AGPL-3.0 heredada del checkpoint original.

Su relevancia práctica radica en la portabilidad: el modelo puede ejecutarse en GPU, CPU, WebGPU y WASM con ONNX Runtime, lo que habilita despliegues en servidores, aplicaciones de escritorio y entornos web con un único formato de pesos. No hay resultados de benchmarks generales publicados en la información disponible, solo medidas de fidelidad y rendimiento de la exportación.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de segmentación semántica YOLO (yolo26x-sem, familia YOLO26 de Ultralytics); detalles internos no disponibles |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica: modelo de visión para segmentación de imágenes |
| Tipos de cuantizacion | fp32 y fp16 (variantes que perdían calidad o no aportaban mejora fueron retiradas del repositorio) |
| Idiomas soportados | No aplica al modelo (procesa imágenes); idiomas no disponibles en metadatos |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`), rutas `onnx/{component}_{precision}.onnx` |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna ni el procedimiento de entrenamiento. Se trata de la exportación a ONNX del checkpoint `yolo26x-sem.pt` publicado en los assets de Ultralytics, un modelo de la familia YOLO26 orientado a segmentación semántica, tarea declarada en los metadatos (`pipeline_tag: image-segmentation`). El repositorio distribuye todos los grafos ONNX en un único lugar, con pesos externos en archivos `*.onnx_data` adyacentes al grafo.

No hay información sobre composición del dataset, número de tokens o imágenes de entrenamiento, uso de RLHF/DPO (no aplica en visión) ni innovaciones de entrenamiento. En cuanto a la exportación, la model card solo indica que el grafo fp32 es la referencia a partir del cual se generan las demás precisiones y que la fidelidad se mide como similitud de coseno de las salidas frente al fp32 sobre entradas reales. Para el gráfico fp16 se reporta una fidelidad del 99,93 % frente a fp32 en una referencia "vision coco-sem" citada en la tabla, junto con un valor de similitud coseno de 0,999.

## Capacidades

- Segmentación semántica de imágenes (pipeline declarado: image-segmentation).
- Exportación en dos precisiones operativas: fp32 y fp16.
- Ejecución portable mediante ONNX Runtime en GPU (CUDA), CPU, WebGPU y WASM.
- Integración desde Python, C++, C#, y en navegador con onnxruntime-web 1.30 o superior.
- En navegador: WebGPU requiere importar `onnxruntime-web/webgpu` (1.30+) y crear la sesión con `executionProviders: ["webgpu"]`; el import estándar `onnxruntime-web` mantiene el proveedor WebGPU antiguo y puede producir salidas incorrectas en algunos grafos fp16.
- WASM funciona desde cualquiera de los dos imports.
- Soporte de tool calling/function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (no es un modelo de lenguaje).
- Capacidades multilingües: no aplica.
- Capacidades especiales: no se mencionan modos de razonamiento, visión generativa, audio ni otras.

## Casos de uso

- Segmentación semántica en servidores con ONNX Runtime: cargar `onnx/{component}_{precision}.onnx` con el proveedor CUDA de ONNX Runtime en un servicio de inferencia, aprovechando la fidelidad de fp16 (99,93 % frente a fp32) para reducir el tamaño de 150 MB a 75 MB.
- Aplicaciones web en el navegador con WebGPU: importar `onnxruntime-web/webgpu` (1.30+) y ejecutar el grafo fp16 en el cliente para segmentación sin coste de servidor, con soporte WEBGPU y WASM como alternativas.
- Aplicaciones de escritorio en C++ o C#: integrar los grafos ONNX y pesos externos en herramientas de edición de imágenes o visión industrial usando ONNX Runtime nativo.
- Entornos sin GPU: ejecutar la variante fp32 o fp16 en CPU mediante ONNX Runtime; la model card indica que se midieron precisiones para CPU en un Intel i7-8700K, aunque no publica cifras de velocidad para ese caso.
- Pipelines híbridos con `transformers.js`: incorporar el modelo a una aplicación JavaScript que ya use transformers.js, cargando los grafos ONNX del repositorio.
- Despliegue en entornos con memoria limitada: fp16 reduce el tamaño cargado por programa a 75 MB (frente a 150 MB en fp32) y la memoria del proceso a 543 MB (frente a 757 MB) según las mediciones de la model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (mIoU, MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card solo incluye métricas de la exportación medidas en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Ejecucion | Fidelidad vs fp32 | Velocidad | Memoria de proceso |
|---|---|---|---|---|---|
| fp32 | 150 MB | GPU, CPU, WebGPU, WASM | referencia | 38,0 imagenes/s (GPU) | 757 MB |
| fp16 | 75 MB | GPU, CPU, WebGPU, WASM | 99,93 % (vision coco-sem), coseno 0,999 | 46,5 imagenes/s (GPU) | 543 MB |

Notas de la model card: la memoria corresponde a la carga ligera del proceso; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen más. El tamaño corresponde a lo que carga un programa (un decodificador combinado o su par dividido, no ambos). Las celdas vacías de velocidad o memoria no se midieron en las condiciones propias de esa precisión.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; la medición de referencia usa una NVIDIA RTX 4070 Ti de 12 GB con ONNX Runtime 1.29, con memoria de proceso de 757 MB en fp32 y 543 MB en fp16 en carga ligera.
- GPU recomendadas: la model card solo menciona la RTX 4070 Ti 12 GB como banco de pruebas; no recomienda modelos concretos.
- Cabida en GPU de consumo: sí, según la medición en la RTX 4070 Ti; no se especifican otras.
- Opciones de despliegue: ONNX Runtime (CUDA para GPU, CPU), onnxruntime-web con WebGPU (import `onnxruntime-web/webgpu`, versión 1.30 o superior) o WASM; ONNX Runtime 1.29 para las mediciones. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: 38,0 imágenes/s en fp32 (GPU) y 46,5 imágenes/s en fp16 (GPU) en la RTX 4070 Ti; sin datos de latencia.

## Comparativa con modelos similares

No hay información proporcionada sobre otros modelos comparables (mismo tamaño o misma tarea) en la documentación disponible. Las únicas referencias internas son las propias precisiones del repositorio (fp32 frente a fp16). Por tanto, la comparativa con alternativas externas no está disponible.

## Limitaciones y advertencias

- Licencia AGPL-3.0, heredada de `yolo26x-sem.pt` de Ultralytics: impone obligaciones de copyleft de red en usos comerciales y de servicios, por lo que conviene revisar el cumplimiento antes de producción.
- La model card advierte de que, en el navegador, el import estándar `onnxruntime-web` contiene el proveedor WebGPU antiguo y algunos grafos fp16 pueden dar salidas incorrectas; es necesario usar `onnxruntime-web/webgpu` 1.30 o superior con `executionProviders: ["webgpu"]`.
- Algunas variantes de cuantización/precisión fueron eliminadas por pérdida de calidad o por no aportar mejora; solo están disponibles fp32 y fp16.
- No se publican datos de entrenamiento, sesgos, ni evaluación de calidad de segmentación (mIoU u otras); el único dato de calidad es la fidelidad de fp16 frente a fp32 (99,93 %, coseno 0,999) sobre la referencia "vision coco-sem" citada.
- La memoria de proceso medida corresponde a carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- No hay información sobre rendimiento en CPU ni en WebGPU/WASM, pese a que la tabla indica que se midieron precisiones para CPU.
- No es un modelo de lenguaje: no soporta generación de texto, tool calling, agentes ni capacidades multilingües.
- Los metadatos no indican idiomas soportados ni parámetros totales del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/yolo26x-sem-ONNX
- Checkpoint original (yolo26x-sem.pt): https://github.com/ultralytics/assets/releases/latest/download/yolo26x-sem.pt
