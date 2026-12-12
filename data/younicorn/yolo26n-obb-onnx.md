# Younicorn/yolo26n-obb-ONNX

## Resumen

yolo26n-obb-ONNX es una exportación a formato ONNX del modelo YOLO26n-OBB, un detector de objetos orientados (oriented bounding boxes) de la familia Ultralytics YOLO, en su variante "n" (nano). El autor de la publicación en Hugging Face es el usuario Younicorn, que distribuye los grafos ONNX generados a partir de los pesos oficiales publicados por Ultralytics. El modelo resuelve la tarea de detección de objetos con cajas delimitadoras rotadas, útil en escenarios como visión aérea o satelital donde los objetos aparecen con orientación arbitraria.

La relevancia de esta ficha es acotada: se trata de un artefacto de despliegue (grafo ONNX cuantizado en fp16) más que de un modelo de lenguaje o de un modelo fundacional. No hay información sobre arquitectura interna, datos de entrenamiento ni benchmarks publicados en la información disponible. El repositorio ocupa 0,0 GB y registra 0 descargas y 0 likes en el momento de la consulta.

La model card indica que el grafo se midió sobre una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29, con una fidelidad del 92,63 % respecto al grafo float32 de referencia en la tarea "vision aerial-obb". La licencia es AGPL-3.0, heredada del modelo original de Ultralytics.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de detección de objetos YOLO; arquitectura interna no detallada en la información) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | fp16 (float16 en pesos y cómputo); el grafo float32 de referencia no se publica |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (con pesos externos en ficheros `*.onnx_data`) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna, el número de parámetros ni el proceso de entrenamiento en la documentación proporcionada. El modelo pertenece a la familia YOLO26 de Ultralytics en su variante nano con cabeza OBB (oriented bounding boxes), lo que implica que predice cajas delimitadoras rotadas en lugar de cajas alineadas a los ejes. El artefacto publicado es únicamente el grafo ONNX exportado, no los pesos originales en formato PyTorch.

La model card indica que la exportación se realizó a partir del fichero `yolo26n-obb.pt` distribuido en los assets oficiales de Ultralytics. Se publica una única precisión (fp16); según el autor, las variantes que perdían calidad fueron eliminadas y no se listan. El grafo float32 de referencia no se publica.

## Capacidades

- Detección de objetos con cajas delimitadoras orientadas (OBB) en imágenes.
- Ejecución mediante ONNX Runtime en Python, C++, C#, transformers.js y otros entornos compatibles con ONNX.
- Soporte de GPU y WebGPU para la precisión fp16.
- No dispone de generación de texto, razonamiento, código, matemáticas ni capacidades multilingües.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso.
- No se documentan capacidades de visión más allá de la detección OBB (sin OCR, captioning ni VQA).

## Casos de uso

- Detección de vehículos y embarcaciones en imágenes aéreas o satelitales: la cabeza OBB permite ajustar cajas rotadas a objetos alargados con orientación arbitraria, lo que mejora el ajuste frente a cajas alineadas a los ejes.
- Análisis de imágenes de dron para inventario agrícola: detección de hileras de cultivos o elementos alineados en direcciones no canónicas.
- Inspección industrial con cámaras fijas: localización de piezas orientadas en cinta transportadora donde la rotación es relevante para el recorte posterior.
- Despliegue en aplicaciones web mediante WebGPU: el grafo fp16 puede cargarse en el navegador a través de ONNX Runtime Web o transformers.js, sin backend Python.
- Integración en pipelines C++ o C# de visión por computador: al ser ONNX estándar, se enlaza con las APIs nativas de ONNX Runtime sin dependencia de PyTorch.
- Prototipado rápido en GPU de consumo: el consumo medido de 378 MB de VRAM y 44,0 items/s en una RTX 4070 Ti permite ejecutar el modelo junto con otros procesos en tarjetas de 12 GB.
- Evaluación comparativa de fidelidad de cuantización: útil para medir la pérdida de precisión de fp16 frente a float32 en tareas de detección OBB.

## Benchmarks y rendimiento

La model card proporciona una única medición de rendimiento, realizada sobre una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29 y CUDA:

| Metrica | Valor |
|---|---|
| Precision | fp16 |
| Tamano del grafo | 6 MB |
| Calidad (fidelidad a float32) | 92,63 % (similitud coseno en visión aerial-obb) |
| Velocidad | 44,0 items/s |
| VRAM | 378 MB |

No se han publicado resultados de benchmarks estándar (mAP, MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 378 MB medidos en fp16 sobre RTX 4070 Ti.
- GPU recomendadas: cualquier GPU compatible con CUDA y ONNX Runtime 1.29 o superior; el autor midió sobre RTX 4070 Ti.
- Cabe holgadamente en GPU de consumo: 378 MB de VRAM dejan margen amplio en tarjetas de 8 GB o menos.
- Soporte de WebGPU para ejecución en navegador según la model card.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, Web), transformers.js; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 44,0 items/s medidos en RTX 4070 Ti con ONNX Runtime 1.29 y CUDA.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. La model card solo menciona el grafo float32 de referencia del mismo modelo, que no se publica, y el fichero `.pt` original de Ultralytics del que deriva. No se han encontrado en la documentación cifras de otros detectores OBB (por ejemplo, variantes de mayor tamaño de la misma familia) que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Solo se publica la precisión fp16; el grafo float32 de referencia no está disponible, lo que impide reproducir la comparación de fidelidad.
- La fidelidad del 92,63 % respecto a float32 implica una pérdida medible de calidad en las predicciones; no es una réplica exacta del modelo original.
- No hay información sobre el dataset de entrenamiento, los sesgos ni los dominios de aplicación previstos.
- El repositorio registra 0 descargas y 0 likes, y no hay pipeline declarado; la trazabilidad y el mantenimiento no están garantizados.
- La licencia AGPL-3.0 impone obligaciones de copyleft fuerte: el uso en servicios en red puede requerir la publicación del código fuente derivado. Es necesario revisar las condiciones antes de un uso comercial.
- Al ser un modelo de visión, no procesa texto ni mantiene conversaciones; no aplica la noción de alucinación lingüística, pero sí la de falsos positivos y negativos en detección.
- No se documentan limitaciones de contexto ni de idioma porque el modelo no opera sobre lenguaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Younicorn/yolo26n-obb-ONNX
- Pesos originales de Ultralytics: https://github.com/ultralytics/assets/releases/latest/download/yolo26n-obb.pt
- Repositorio de Ultralytics: https://github.com/ultralytics
