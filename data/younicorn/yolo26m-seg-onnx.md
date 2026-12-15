# Younicorn/yolo26m-seg-ONNX

## Resumen

`yolo26m-seg-ONNX` es un repositorio de grafos ONNX del modelo de segmentación de instancias YOLO26m-seg, publicado por el usuario Younicorn. El modelo original procede del proyecto Ultralytics y este repositorio ofrece los pesos convertidos a ONNX en dos precisiones (fp16 y fp32) con pesos externos en archivos `*.onnx_data`. El objetivo es permitir la carga directa de los grafos desde cualquier programa compatible con ONNX Runtime (Python, C++, C#, transformers.js, etc.) sin necesidad de convertir el modelo manualmente.

El repositorio es relevante porque unifica todas las precisiones disponibles en un único lugar, con métricas medidas de fidelidad, velocidad y memoria. El modelo resuelve tareas de segmentación de instancias sobre imágenes, con una ventana de inferencia de aproximadamente 32-33 imágenes por segundo en una RTX 4070 Ti. El repositorio ocupa 0,1 GB y se distribuye bajo licencia AGPL-3.0, la misma del modelo original de Ultralytics.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26m-seg (red de deteccion y segmentacion de instancias de la familia YOLO, Ultralytics); grafo exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | fp16 y fp32 (variantes con perdida de calidad o sin ganancia fueron eliminadas) |
| Idiomas soportados | no disponible (modelo de vision) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |
| Tamano del repositorio | 0,1 GB |
| Libreria | onnx |
| Descargas | 41 |
| Likes | 0 |

## Arquitectura y entrenamiento

El modelo subyacente es `yolo26m-seg.pt`, un modelo de segmentación de instancias de la familia YOLO de Ultralytics, del cual este repositorio publica los grafos ONNX. La arquitectura es una red convolucional de detección y segmentación de instancias típica de la familia YOLO, aunque la model card no detalla la composición interna de capas, el número de parámetros ni los datos de entrenamiento utilizados por Ultralytics.

La innovación de este repositorio es la exportación a ONNX con pesos externos y la publicación conjunta de dos precisiones: fp16 (pesos y cómputo en float16) y fp32 (pesos y cómputo en float32, referencia). Según la model card, las variantes que perdían calidad o no aportaban ganancia fueron eliminadas. La fidelidad se mide como similitud coseno de las salidas frente al grafo float32 sobre entradas reales.

## Capacidades

- Segmentación de instancias sobre imágenes: genera máscaras por instancia además de las detecciones.
- Inferencia en múltiples backends mediante ONNX Runtime: Python, C++, C#, transformers.js, WebGPU y WASM.
- Ejecución en GPU (CUDA) y en CPU, según la precisión.
- Dos niveles de precisión intercambiables: fp16 (menor tamaño y memoria) y fp32 (referencia de calidad).
- No dispone de capacidades de generación de texto, tool calling, agentes, razonamiento multi-paso ni procesamiento de lenguaje natural.

## Casos de uso

- Segmentación de objetos en pipelines de visión por computador: el modelo puede cargarse directamente desde ONNX Runtime en Python o C++ para producir máscaras por instancia en aplicaciones de conteo y medición de objetos.
- Despliegue en navegador con transformers.js o WebGPU: al ser un grafo ONNX con pesos externos, puede ejecutarse en el cliente sin servidor, usando la precisión fp16 para reducir el tamaño de descarga (48 MB).
- Integración en aplicaciones .NET o C#: cualquier programa ONNX Runtime puede cargar los grafos sin dependencias de PyTorch, lo que simplifica el despliegue en entornos corporativos.
- Procesamiento en CPU para entornos sin GPU: la model card indica que ambas precisiones se ejecutan en CPU, lo que permite desplegar en servidores sin acelerador.
- Automatización de anotación de imágenes: el modelo puede generar máscaras preliminares para acelerar el etiquetado de datasets de segmentación.
- Análisis de imágenes en tiempo casi real: con 32,7 imágenes/s en fp16 sobre una RTX 4070 Ti, es adecuado para aplicaciones de videovigilancia o inspección industrial con requisitos moderados de latencia.

## Benchmarks y rendimiento

La model card proporciona métricas medidas en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Ejecucion | Calidad | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 48 MB | GPU, CPU, WebGPU, WASM | vision coco-seg: fidelidad 99,78 % | 32,7 imagenes/s (GPU) | 439 MB |
| fp32 | 95 MB | GPU, CPU, WebGPU, WASM | fidelidad a float32: referencia | 33,3 imagenes/s (GPU) | 609 MB |

No se han publicado resultados de benchmarks estándar (mAP, COCO mask AP, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: la model card reporta 439 MB de memoria de proceso en fp16 y 609 MB en fp32 en carga ligera; un batch mayor o el pool de memoria por defecto de ONNX Runtime consume más.
- GPU recomendadas: la medición se realizó en una NVIDIA RTX 4070 Ti (12 GB); no se especifican otras GPU.
- Cabe en GPU de consumo: sí, con un consumo de memoria inferior a 1 GB en carga ligera, por lo que cabe en cualquier GPU consumer moderna con CUDA.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), WebGPU y WASM.
- Latencia y throughput: 32,7 imágenes/s en fp16 y 33,3 imágenes/s en fp32 sobre RTX 4070 Ti; no se reportan latencias en CPU.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. El modelo original `yolo26m-seg.pt` de Ultralytics sería la referencia directa, pero no se incluyen datos de otros modelos de segmentación en la model card.

## Limitaciones y advertencias

- Licencia AGPL-3.0: impone obligaciones de copyleft para uso en red y distribución; es necesario revisar las implicaciones para uso comercial.
- Modelo de visión: no procesa texto ni lenguaje natural; no es apto para tareas de NLP.
- La model card no documenta sesgos, riesgos de alucinación (no aplica en el sentido de generación de texto) ni limitaciones de idioma.
- No se detallan los datos de entrenamiento ni el número de parámetros, lo que limita la evaluación de su comportamiento fuera de los datos de validación.
- Las métricas de calidad se limitan a la fidelidad frente al grafo float32 en `coco-seg`; no se reportan métricas absolutas de precisión (mAP) en la información disponible.
- El repositorio tiene muy pocas descargas (41) y ningún like, lo que reduce la evidencia comunitaria sobre su uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/yolo26m-seg-ONNX
- Modelo original: https://github.com/ultralytics/assets/releases/latest/download/yolo26m-seg.pt
