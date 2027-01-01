# Younicorn/yoloe-26l-seg-ONNX

## Resumen

Yoloe-26l-seg-ONNX es un repositorio de grafos ONNX derivados del modelo YOLOE-26L-Seg de Ultralytics, publicado por el usuario Younicorn. No se trata de un modelo entrenado desde cero, sino de una conversión a formato ONNX del checkpoint original `yoloe-26l-seg.pt` distribuido por Ultralytics, orientada a tareas de segmentación de imágenes (image-segmentation). El objetivo es ofrecer una alternativa portable que cualquier runtime de ONNX (Python, C++, C#, transformers.js) pueda cargar directamente sin depender del framework de origen.

El repositorio empaqueta dos precisiones (fp32 y fp16) con pesos externos (`*.onnx_data`) y proporciona métricas de fidelidad respecto al grafo float32 de referencia, así como tasas de rendimiento medidas en una RTX 4070 Ti y un Intel i7-8700K. El tamaño total del repo es de 0,3 GB y la licencia es AGPL-3.0, heredada del modelo original de Ultralytics. Su relevancia radica en la portabilidad: permite desplegar un modelo YOLOE de segmentación en entornos sin PyTorch, incluidos navegadores con WebGPU/WASM.

No se dispone de información sobre arquitectura interna detallada, número de parámetros, contexto (no aplica a modelos de visión) ni composición del dataset de entrenamiento en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de vision tipo YOLO; detalles internos no disponibles) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión, no textual) |
| Tipos de cuantizacion | fp32, fp16 |
| Idiomas soportados | No disponible |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |
| Pipeline | image-segmentation |
| Tamano del repo | 0,3 GB |
| Precisión fp32 | 114 MB, fidelidad de referencia, 26,8 imágenes/s en GPU |
| Precisión fp16 | 58 MB, fidelidad 99,74 % (coco-seg), 28,5 imágenes/s en GPU |

## Arquitectura y entrenamiento

La información proporcionada no describe la arquitectura interna del modelo. Se trata de una exportación a ONNX del checkpoint `yoloe-26l-seg.pt` de Ultralytics, un modelo de la familia YOLOE orientado a segmentación de imágenes. No se detallan el número de capas, el backbone, la cabeza de segmentación ni el mecanismo de asociación de máscaras.

Tampoco se especifican detalles del entrenamiento: número de tokens o imágenes, composición del dataset, técnicas de ajuste (RLHF/DPO u otras) ni innovaciones técnicas. Las únicas métricas técnicas disponibles son la fidelidad de los grafos cuantizados respecto al fp32 de referencia y el rendimiento medido en hardware concreto.

## Capacidades

- Segmentación de imágenes: el pipeline declarado es `image-segmentation`, por lo que el modelo genera máscaras de segmentación sobre imágenes de entrada.
- Ejecución multiplataforma: los grafos ONNX son cargables desde Python, C++, C# y transformers.js, sin necesidad de PyTorch.
- Ejecución en navegador: soporte para WebGPU (requiere onnxruntime-web 1.30 o superior e importar `onnxruntime-web/webgpu`) y WASM.
- Precisión ajustable: dos variantes (fp32 y fp16) con pesos externos para reducir el consumo de memoria y el tamaño de carga.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni multilingüismo textual.

## Casos de uso

- Segmentación de objetos en producción sin PyTorch: integrar el grafo ONNX en servicios escritos en C++ o C# que no quieren arrastrar dependencias de PyTorch, cargando el modelo directamente con ONNX Runtime.
- Inferencia en navegador con WebGPU: desplegar segmentación en una aplicación web del lado cliente usando `onnxruntime-web/webgpu` (1.30+) y evitar el envío de imágenes a un servidor.
- Aplicaciones de escritorio con .NET: empaquetar el grafo fp16 (58 MB) dentro de una aplicación C# y ejecutar segmentación local con ONNX Runtime.
- Procesamiento embebido con WASM: usar la variante WASM para segmentación en entornos donde WebGPU no está disponible y el modelo debe correr en CPU.
- Pipelines de anotación y etiquetado: emplear el modelo para generar máscaras preliminares sobre lotes de imágenes, aprovechando la tasa de ~27-28 imágenes/s medida en una RTX 4070 Ti.
- Evaluación comparativa de fidelidad: utilizar las métricas de fidelidad coco-seg (99,74 % para fp16) para decidir entre fp32 y fp16 según la tolerancia a pérdida de calidad en el caso de uso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Tan solo se proporcionan métricas de fidelidad y rendimiento propias del repositorio, medidas en una RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Fidelidad vs fp32 | Velocidad (GPU) | Memoria |
|---|---|---|---|---|
| fp32 | 114 MB | Referencia | 26,8 imágenes/s | 621 MB |
| fp16 | 58 MB | 99,74 % (coco-seg) | 28,5 imágenes/s | 445 MB |

## Requisitos de hardware

- VRAM estimada: 621 MB en fp32 y 445 MB en fp16 para cargas ligeras (según el fabricante; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen más).
- GPU recomendadas: RTX 4070 Ti (12 GB) fue la GPU de medida; por el tamaño reducido del grafo, cualquier GPU con soporte CUDA debería caber.
- Cabe en GPU de consumo: sí, con amplio margen, dado el consumo de memoria de ~0,6 GB en fp32.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), onnxruntime-web (WebGPU y WASM con versión 1.30 o superior), transformers.js.
- Latencia y throughput estimados: 26,8 imágenes/s (fp32) y 28,5 imágenes/s (fp16) en RTX 4070 Ti con ONNX Runtime 1.29.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables ni datos de terceros.

## Limitaciones y advertencias

- Licencia AGPL-3.0: implica obligaciones de copyleft para uso en red; revisar implicaciones antes de usar en productos comerciales cerrados.
- Solo se documentan precisiones fp32 y fp16; el autor indica que las variantes que perdían calidad o no aportaban mejoras fueron eliminadas.
- En navegador, con `onnxruntime-web` estándar (sin importar `onnxruntime-web/webgpu`), algunos grafos fp16 producen salidas incorrectas; es necesario onnxruntime-web 1.30 o superior.
- No se dispone de información sobre sesgos, idiomas, ni evaluación en dominios distintos de coco-seg.
- Al ser una conversión de terceros del checkpoint de Ultralytics, no hay garantía de soporte oficial ni de actualizaciones.
- No se han publicado resultados de benchmarks estándar que permitan verificar la calidad del modelo fuera de la fidelidad respecto a fp32.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/yoloe-26l-seg-ONNX
- Checkpoint original de Ultralytics: https://github.com/ultralytics/assets/releases/latest/download/yoloe-26l-seg.pt
