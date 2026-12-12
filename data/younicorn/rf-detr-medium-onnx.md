# Younicorn/rf-detr-medium-ONNX

## Resumen

`Younicorn/rf-detr-medium-ONNX` es una redistribución en formato ONNX de `Roboflow/rf-detr-medium`, un modelo de detección de objetos en tiempo real de la familia RF-DETR (Real-Time DEtection TRansformer) desarrollada por Roboflow. El repositorio, publicado por el usuario Younicorn, no entrena un modelo nuevo: convierte los pesos originales a grafos ONNX en once precisiones distintas (fp16, int8, int16, q4f16, q8, q8f16 y cinco variantes propietarias "Youni Dynamic") para su despliegue en distintos backends de hardware.

La relevancia del artefacto está en la portabilidad: cualquier runtime compatible con ONNX Runtime (Python, C++, C#, transformers.js, WebGPU, NPU) puede cargar los grafos directamente, con pesos externos adjuntos en ficheros `*.onnx_data`. El tamaño de los grafos va de 21 MB (q4f16, yd-q4sf16) a 61 MB (fp16), lo que permite ejecución en entornos muy restringidos, incluido el navegador.

El modelo base es un detector de objetos, no un modelo de lenguaje: no genera texto ni mantiene conversaciones. La información disponible no incluye datos sobre arquitectura interna, número de parámetros, resolución de entrada ni clases del dataset de entrenamiento del modelo original, por lo que esos campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR (detector de objetos transformer en tiempo real); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | fp16, int16 (A16W8), int8 (W8A8), q4f16, q8 (dinámica), q8f16, yd-q4mf16 (4,85 bits medios), yd-q4sf16 (4,5 bits medios), yd-q4xf16 (5,3 bits medios), yd-q8mf16 (8,4 bits medios), yd-q8xf16 (9,0 bits medios) |
| Idiomas soportados | no disponible (modelo de visión; no procesa lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El repositorio no contiene información sobre la arquitectura interna del modelo base ni sobre su proceso de entrenamiento. Por el nombre de la familia (RF-DETR) se trata de un detector de objetos basado en transformer orientado a inferencia en tiempo real, pero los datos concretos de capas, mecanismos de atención, resolución de entrada, dataset y número de tokens de entrenamiento no están disponibles en la información proporcionada.

Lo que sí documenta la model card es el proceso de conversión y cuantización: los grafos float32 originales (no publicados) sirven de referencia, y cada variante cuantizada se evalúa midiendo la similitud coseno de sus salidas frente a las del grafo float32 sobre entradas reales. Las variantes que perdían calidad fueron descartadas y no se listan. Las cinco variantes "Youni Dynamic" son esquemas de cuantización propietarios con precisión media variable (de 4,5 a 9,0 bits) y cómputo en float16.

## Capacidades

- Detección de objetos en imágenes (tarea propia de RF-DETR); el repositorio no detalla clases, dominios ni resolución soportada.
- Inferencia en múltiples backends: GPU CUDA, WebGPU, NPU, CPU, TensorRT y wasm, según la precisión elegida.
- Ejecución en navegador mediante transformers.js o WebGPU para las variantes compatibles.
- Selección de precisión según el compromiso calidad/velocidad/memoria requerido.
- No soporta generación de texto, tool calling, agentes ni capacidades multilingües: es un modelo puramente visual.

## Casos de uso

- Detección de objetos en el navegador: cargando la variante `q4f16` (21 MB) o `q8f16` (35 MB) con transformers.js y WebGPU, se puede ofrecer detección en cliente sin enviar imágenes al servidor, útil para privacidad y latencia.
- Despliegue en dispositivos de borde con NPU: las variantes `int8` e `int16` (39 MB) están pensadas para aceleradores NPU, adecuadas para cámaras inteligentes o sistemas embebidos con presupuesto de memoria reducido.
- Servicios de visión en CPU sin GPU: `q8` (33 MB, int8 dinámico) permite ejecutar detección en servidores sin acelerador, con una fidelidad de 0,965 respecto a float32.
- Integración en aplicaciones .NET o C++: al ser ONNX estándar, se carga desde ONNX Runtime en C#, C++ o Python sin dependencias del ecosistema PyTorch.
- Prototipado rápido de pipelines de visión: el tamaño reducido de los grafos permite incluirlos en contenedores ligeros y arrancar en segundos.
- Evaluación comparativa de esquemas de cuantización: las once precisiones publicadas con su fidelidad medida permiten elegir el punto de operación óptimo para un hardware concreto antes de comprometerse con un despliegue.

## Benchmarks y rendimiento

La model card no publica métricas de precisión de detección (mAP, etc.) sobre datasets, sino únicamente la fidelidad de cada grafo cuantizado respecto al float32 (similitud coseno de salidas sobre entradas reales; 1 = idéntico).

| Precision | Tamano | Backend | Fidelidad a float32 |
|---|---|---|---|
| fp16 | 61 MB | GPU, WebGPU | 0,973 |
| int16 | 39 MB | NPU | 0,970 |
| int8 | 39 MB | NPU, TensorRT, CPU | 0,914 |
| q4f16 | 21 MB | GPU, WebGPU | 0,918 |
| q8 | 33 MB | CPU | 0,965 |
| q8f16 | 35 MB | GPU, wasm | 0,979 |
| yd-q4mf16 | 22 MB | GPU, CPU, wasm | 0,940 |
| yd-q4sf16 | 21 MB | GPU, CPU, wasm | 0,914 |
| yd-q4xf16 | 24 MB | GPU, CPU, wasm | 0,933 |
| yd-q8mf16 | 35 MB | GPU, CPU, wasm | 0,979 |
| yd-q8xf16 | 37 MB | GPU, CPU, wasm | 0,994 |

No se han publicado resultados de benchmarks de detección (mAP u otros) en la información disponible. Las columnas de velocidad y VRAM de la model card aparecen vacías.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; los grafos ocupan entre 21 y 61 MB, por lo que el consumo de memoria es muy bajo en cualquier acelerador moderno.
- GPU recomendadas: la medición de referencia se hizo en una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29 y CUDA; cualquier GPU con soporte CUDA o WebGPU debería bastar.
- Cabe en GPU de consumo: sí, con holgura, dado el tamaño de los grafos; también en iGPU vía WebGPU y en CPU.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), TensorRT (variante int8), transformers.js, WebGPU y wasm.
- Latencia y throughput: no disponibles; la model card deja vacías las columnas de velocidad y VRAM.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de otros detectores comparables (YOLO, DETR, etc.) ni métricas de precisión del modelo base que permitan una comparación rigurosa. El único punto de referencia documentado es el propio modelo original `Roboflow/rf-detr-medium`, del que este repositorio es una conversión a ONNX con licencia idéntica (apache-2.0).

## Limitaciones y advertencias

- Es una conversión de terceros (usuario Younicorn), no una publicación oficial de Roboflow; no hay garantía de soporte ni de mantenimiento.
- Los grafos float32 de referencia no se publican, por lo que no es posible reproducir la medición de fidelidad de forma independiente.
- La fidelidad medida es una similitud coseno de salidas, no una métrica de detección: no indica directamente cuánto cae el mAP en cada cuantización.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción.
- No se documentan sesgos, dominios de entrenamiento ni clases del modelo base; conviene consultar la model card de `Roboflow/rf-detr-medium` antes de usarlo.
- Licencia apache-2.0 heredada del modelo base, que permite uso comercial; aun así, verificar los términos del modelo original por si hubiera condiciones adicionales no reflejadas aquí.
- Al ser un modelo de visión, no debe esperarse ningún comportamiento de lenguaje, razonamiento textual ni tool calling.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/rf-detr-medium-ONNX
- Modelo base: https://huggingface.co/Roboflow/rf-detr-medium
