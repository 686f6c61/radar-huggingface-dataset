# Younicorn/nsfw_image_detection_26-ONNX

## Resumen

`nsfw_image_detection_26-ONNX` es la versión en formato ONNX del clasificador de imágenes `Falconsai/nsfw_image_detection_26`, publicada por el usuario Younicorn. Se trata de un modelo de clasificación de imágenes basado en Vision Transformer (ViT) que determina si una imagen contiene contenido no apto para todo público (NSFW), tarea habitual en pipelines de moderación de contenido. El repositorio no contiene un único modelo, sino un conjunto de grafos ONNX exportados en seis precisiones distintas (fp16, int16, int8, q8, q4f16 y q4), lo que permite elegir el equilibrio entre tamaño, velocidad y plataforma de ejecución.

La relevancia de esta ficha radica en que el modelo está pensado para ejecutarse fuera del ecosistema PyTorch: cualquier programa con ONNX Runtime (Python, C++, C#, transformers.js) puede cargar los grafos directamente, incluidos entornos de navegador con WebGPU o WASM. Según la model card, todas las precisiones publicadas mantienen una fidelidad de 1.000 (similitud coseno respecto al grafo float32 de referencia) sobre entradas reales, y las variantes que perdían calidad o no aportaban ventajas fueron eliminadas del repositorio.

El repositorio ocupa 1,0 GB en total, aunque cada precisión individual pesa entre 49 MB (q4) y 172 MB (fp16). El modelo base está bajo licencia Apache 2.0, por lo que su uso comercial está permitido con las obligaciones habituales de atribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificación de imágenes) |
| Tipos de cuantizacion | fp16, int16 (A16W8), int8 estático (W8A8), q8 dinámico, q4f16, q4 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo es un clasificador de imágenes basado en Vision Transformer, heredado de `Falconsai/nsfw_image_detection_26`. La model card de esta versión ONNX no detalla el número de capas, dimensiones ocultas ni el proceso de entrenamiento del modelo base (datos, número de tokens o imágenes, uso de RLHF/DPO), por lo que esos datos deben consultarse en la ficha del modelo original.

La aportación técnica de este repositorio es exclusivamente la conversión y cuantización a ONNX. Cada precisión se distribuye como `onnx/{component}_{precision}.onnx` acompañado de sus pesos externos `*.onnx_data`. Las precisiones disponibles son: fp16 (pesos y cómputo en float16), int16 (activaciones int16 con pesos int8, A16W8), int8 estático (W8A8), q8 dinámico (pesos y activaciones int8), q4f16 (pesos de 4 bits con cómputo float16) y q4 (pesos de 4 bits con cómputo float32). Los grafos float32 de referencia no se publican.

Según las mediciones del autor en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29, la fidelidad respecto al grafo float32 es de 1.000 en todas las precisiones. En cuanto a rendimiento: fp16 alcanza 208,9 ejecuciones/s en GPU con 449 MB de memoria; q4f16 alcanza 184,9 ejecuciones/s en GPU con 265 MB; int8 y q8 rinden 14,7 ejecuciones/s en CPU con 117 MB y 112 MB respectivamente; q4 rinde 11,0 ejecuciones/s en CPU con 71 MB. Una ejecución equivale a una llamada de todos los componentes sobre entradas grabadas.

## Capacidades

- Clasificación binaria de imágenes en contenido NSFW o seguro (pipeline `image-classification`).
- Ejecución en múltiples plataformas mediante ONNX Runtime: Python, C++, C#, transformers.js.
- Ejecución en navegador con WebGPU y WASM (requiere onnxruntime-web 1.30 o superior; la importación `onnxruntime-web/webgpu` es necesaria para el proveedor WebGPU actual).
- Ejecución en NPU y WebNN en las precisiones int16 e int8.
- Ejecución en TensorRT con la precisión int8.
- No dispone de generación de texto, tool calling, razonamiento multi-paso ni capacidades multilingües, al ser un clasificador de imágenes.

## Casos de uso

- Moderación de contenido en plataformas de subida de imágenes: el modelo clasifica cada imagen entrante y permite rechazar o marcar automáticamente contenido NSFW antes de que llegue a revisión humana, usando la precisión int8 en CPU para servidores sin GPU.
- Filtrado en el navegador del usuario: con la precisión q4f16 o fp16 y onnxruntime-web 1.30, el clasificador puede ejecutarse en el cliente vía WebGPU antes de subir una imagen, reduciendo el tráfico y protegiendo la privacidad del contenido.
- Pipelines de moderación en aplicaciones móviles o de escritorio: las precisiones int16 e int8 están orientadas a NPU, lo que permite integrar el clasificador en dispositivos sin GPU dedicada.
- Servicios de moderación a gran escala: la precisión fp16 alcanza 208,9 ejecuciones/s en una RTX 4070 Ti, suficiente para procesar lotes de imágenes en tiempo real en un servidor con una sola GPU de gama media.
- Integración en sistemas de terceros no basados en Python: al ser grafos ONNX, pueden cargarse desde aplicaciones C++ o C# sin dependencias de PyTorch, lo que facilita su incorporación en backends existentes.
- Clasificación por lotes en entornos con memoria limitada: la precisión q4 ocupa 49 MB y consume 71 MB de memoria en CPU, adecuada para contenedores pequeños o funciones serverless con límites estrictos de RAM.
- Auditoría de contenido en repositorios de imágenes: el modelo puede ejecutarse sobre conjuntos de datos almacenados para etiquetar automáticamente imágenes NSFW y generar informes de moderación.

## Benchmarks y rendimiento

La model card no publica métricas de precisión, recall, F1 ni resultados de benchmarks estándar (MMLU, HumanEval, etc.) para el modelo base ni para las versiones ONNX. Los únicos datos disponibles son las mediciones de fidelidad y rendimiento del autor:

| Precision | Tamano | Plataforma | Fidelidad a float32 | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 172 MB | GPU, CPU, WebGPU, WASM | 1.000 | 208,9 runs/s (GPU) | 449 MB |
| int16 | 89 MB | NPU, CPU, WebNN, WASM | 1.000 | no disponible | no disponible |
| int8 | 89 MB | NPU, TensorRT, CPU, WebNN, WASM | 1.000 | 14,7 runs/s (CPU) | 117 MB |
| q8 | 87 MB | CPU, WASM | 1.000 | 14,7 runs/s | 112 MB |
| q4f16 | 50 MB | GPU, CPU, WebGPU, WASM | 1.000 | 184,9 runs/s (GPU) | 265 MB |
| q4 | 49 MB | CPU, WASM | 1.000 | 11,0 runs/s | 71 MB |

No se han publicado resultados de benchmarks de calidad de clasificación (exactitud, precisión, recall) en la información disponible.

## Requisitos de hardware

- VRAM estimada: entre 265 MB (q4f16) y 449 MB (fp16) en GPU según las mediciones del autor; las precisiones para CPU (int8, q8, q4) consumen entre 71 MB y 117 MB de RAM.
- GPU recomendadas: el autor midió con una NVIDIA RTX 4070 Ti (12 GB); cualquier GPU con CUDA y al menos 1 GB de VRAM libre es suficiente para las precisiones fp16 y q4f16.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo moderna con soporte CUDA, dado el bajo consumo de memoria (menos de 500 MB).
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), onnxruntime-web 1.30 o superior (WebGPU y WASM), TensorRT (precisión int8), WebNN y NPU (precisiones int16 e int8).
- Latencia y throughput: fp16 a 208,9 ejecuciones/s en GPU; q4f16 a 184,9 ejecuciones/s en GPU; int8 y q8 a 14,7 ejecuciones/s en CPU; q4 a 11,0 ejecuciones/s en CPU. No hay datos de latencia por imagen individual.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La comparativa con el modelo base `Falconsai/nsfw_image_detection_26` (formato PyTorch, no ONNX) es la única referencia directa:

| Modelo | Formato | Precisiones | Licencia | Disponibilidad |
|---|---|---|---|---|
| Younicorn/nsfw_image_detection_26-ONNX | ONNX | fp16, int16, int8, q8, q4f16, q4 | Apache 2.0 | Hugging Face (75 descargas) |
| Falconsai/nsfw_image_detection_26 | PyTorch (modelo base) | no disponible | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- El modelo es un clasificador binario NSFW; no se han publicado métricas de exactitud, precisión o recall, por lo que no es posible evaluar su tasa de falsos positivos y falsos negativos sin pruebas propias.
- Riesgo de alucinación no aplica en el sentido habitual, pero sí existe riesgo de clasificación errónea en imágenes ambiguas o de contexto artístico o médico.
- La model card no documenta sesgos conocidos del modelo base; se recomienda auditar el comportamiento en distintos grupos demográficos y tipos de contenido antes de usarlo en producción.
- La licencia Apache 2.0 permite uso comercial con atribución, pero el modelo está etiquetado como `not-for-all-audiences`, lo que refleja la naturaleza del contenido que clasifica.
- Para WebGPU en navegador es obligatorio usar onnxruntime-web 1.30 o superior con la importación `onnxruntime-web/webgpu`; la importación genérica `onnxruntime-web` puede producir salidas incorrectas en algunos grafos fp16.
- Los grafos float32 de referencia no se publican, por lo que no es posible reproducir las mediciones de fidelidad del autor sin partir de otra fuente.
- No se dispone de información sobre idiomas soportados ni sobre el proceso de entrenamiento del modelo base.

## Enlaces

- Repositorio ONNX: https://huggingface.co/Younicorn/nsfw_image_detection_26-ONNX
- Modelo base: https://huggingface.co/Falconsai/nsfw_image_detection_26
