# Younicorn/yolo26l-sem-ONNX

## Resumen

YOLO26L-SEM-ONNX es la exportación a formato ONNX del modelo de segmentación semántica `yolo26l-sem.pt` de Ultralytics, publicada por el usuario Younicorn en Hugging Face. El repositorio agrupa en un único espacio los grafos ONNX del modelo en dos precisiones (`fp32` y `fp16`), junto con sus pesos externos (`*.onnx_data`), de modo que cualquier programa compatible con ONNX Runtime puede cargarlos directamente sin necesidad de convertir el checkpoint original.

El modelo resuelve la tarea de segmentación semántica de imágenes, asignando una clase a cada píxel. Su relevancia práctica reside en la portabilidad: al estar en ONNX, funciona en Python, C++, C#, transformadores.js o en navegador mediante onnxruntime-web (WebGPU y WASM), lo que facilita el despliegue en entornos donde no se dispone de PyTorch. El tamaño del repositorio es de 0,1 GB y el grafo `fp32` ocupa 67 MB.

La ficha se basa únicamente en la información disponible en la model card y en los metadatos de Hugging Face; no se han publicado detalles sobre arquitectura interna, dataset de entrenamiento ni parámetros del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de segmentación semántica YOLO (familia YOLO26, variante L), exportada a ONNX; detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | fp32 y fp16 (solo estas dos precisiones se publican; las variantes que perdían calidad o no aportaban mejora fueron eliminadas) |
| Idiomas soportados | no disponible (modelo de visión; no procesa texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`); un archivo por componente y precisión (`onnx/{component}_{precision}.onnx`) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo más allá de identificarlo como la exportación ONNX de `yolo26l-sem.pt`, un modelo de segmentación semántica de la familia YOLO26 de Ultralytics en su variante L. No se proporcionan datos sobre número de capas, mecanismos de atención, bloques de detección o cabeza de segmentación.

Tampoco se documenta el entrenamiento: no hay información sobre el número de tokens o imágenes, la composición del dataset, el uso de técnicas de aumento de datos, ni si se aplicó algún tipo de ajuste fino o destilación. La única referencia técnica relevante es que el grafo `fp32` actúa como referencia de fidelidad para el resto de precisiones, y que la fidelidad se mide como similitud coseno de las salidas frente al grafo `fp32` sobre entradas reales. En `fp16`, la fidelidad reportada es del 99,92 % en la tarea `vision coco-sem`.

## Capacidades

- Segmentación semántica de imágenes: asigna una clase a cada píxel de la imagen de entrada.
- Inferencia en múltiples precisiones: `fp32` (referencia de calidad) y `fp16` (mayor velocidad y menor huella de memoria).
- Ejecución multiplataforma vía ONNX Runtime: Python, C++, C#, transformadores.js y navegador.
- Soporte en navegador con WebGPU y WASM mediante onnxruntime-web 1.30 o superior (la importación `onnxruntime-web/webgpu` es necesaria para el proveedor WebGPU actual; la importación simple mantiene un proveedor WebGPU antiguo que puede producir salidas incorrectas en algunos grafos `fp16`).
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni multilingüismo, al ser un modelo exclusivamente de visión.
- No se menciona modo de pensamiento, visión aumentada, audio ni otras capacidades especiales.

## Casos de uso

- Segmentación de imágenes en producción sin dependencia de PyTorch: el grafo ONNX se carga directamente con ONNX Runtime en servicios Python o C++, lo que simplifica el empaquetado y reduce el tamaño de la imagen del contenedor frente a un despliegue con el framework original.
- Inferencia en navegador: aplicaciones web que necesitan segmentar imágenes en el cliente pueden usar onnxruntime-web con WebGPU o WASM, evitando enviar datos a un servidor y aprovechando la precisión `fp16` (34 MB) para reducir la descarga.
- Procesamiento en dispositivos con recursos limitados: la precisión `fp16` ocupa 34 MB de pesos y 463 MB de memoria en carga ligera, lo que permite ejecutarla en equipos con GPU de gama media o incluso en CPU.
- Análisis de imágenes médicas o industriales donde se requiere segmentación por píxel: el modelo puede integrarse en pipelines de inspección visual para delimitar regiones de interés, siempre que la licencia AGPL-3.0 sea compatible con el uso previsto.
- Integración en aplicaciones de escritorio en C# o C++: al ser ONNX, puede embeberse en software nativo sin necesidad de un entorno Python, lo que es útil en herramientas de edición de imagen o sistemas de visión embebidos.
- Prototipado rápido de pipelines de visión: la disponibilidad de dos precisiones permite comparar calidad y velocidad en un mismo entorno antes de decidir el despliegue final, usando `fp32` como referencia y `fp16` para producción.
- Automatización de tareas de etiquetado: el modelo puede generar máscaras semánticas preliminares que luego se revisan manualmente, acelerando la creación de datasets de segmentación.

## Benchmarks y rendimiento

La model card incluye una tabla de prestaciones medida en una NVIDIA RTX 4070 Ti (12 GB) con un Intel i7-8700K y ONNX Runtime 1.29. La fidelidad se mide como similitud coseno frente al grafo `fp32` sobre entradas reales (1 = idéntico). La memoria corresponde al proceso en carga ligera; un lote mayor o el pool de memoria por defecto de ONNX Runtime consumen más.

| Precisión | Tamaño | Ejecución | Calidad | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp32 | 67 MB | GPU, CPU, WebGPU, WASM | fidelidad a float32: referencia | 39,8 imágenes/s (GPU) | 579 MB |
| fp16 | 34 MB | GPU, CPU, WebGPU, WASM | vision coco-sem: fidelidad 99,92 % | 48,0 imágenes/s (GPU) | 463 MB |

No se han publicado resultados de benchmarks estándar (mAP, IoU, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no se proporciona un dato de VRAM dedicada; la model card indica memoria del proceso en carga ligera de 579 MB para `fp32` y 463 MB para `fp16` en las condiciones medidas.
- GPU recomendadas: la medición de referencia se realizó en una NVIDIA RTX 4070 Ti (12 GB) con CUDA; no se especifican otras GPU.
- Cabe en GPU de consumo: sí, según la medición en RTX 4070 Ti; no se confirma compatibilidad con GPU de gama inferior.
- Opciones de despliegue: ONNX Runtime en Python, C++, C#, transformadores.js y onnxruntime-web (WebGPU y WASM, versión 1.30 o superior para el proveedor WebGPU actual).
- Latencia y throughput estimados: 39,8 imágenes/s en GPU para `fp32` y 48,0 imágenes/s en GPU para `fp16`, medidos en RTX 4070 Ti con ONNX Runtime 1.29. No se reportan cifras para CPU ni para WASM.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La model card no incluye comparativas con otras variantes de YOLO ni con modelos de segmentación semántica de otros autores, y no se han encontrado datos de parámetros, contexto ni rendimiento de alternativas en la información disponible.

## Limitaciones y advertencias

- Licencia AGPL-3.0: es una licencia copyleft fuerte; el uso comercial o la integración en productos propietarios puede requerir liberar el código fuente o adquirir una licencia comercial de Ultralytics. Es imprescindible revisar las implicaciones legales antes de usarlo en producción.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero un modelo de segmentación puede producir máscaras incorrectas en clases no vistas durante el entrenamiento o en condiciones de imagen distintas a las del dataset original.
- Sesgos conocidos: no se documentan sesgos específicos, pero al ser un modelo entrenado sobre un dataset no descrito, su comportamiento en dominios distintos (imágenes médicas, satelitales, etc.) es incierto.
- Limitaciones de contexto o idioma: no aplica el concepto de contexto de texto; el modelo procesa una imagen por inferencia y no tiene capacidades lingüísticas.
- Caveat importante para producción: en navegador, la importación `onnxruntime-web` sin el sufijo `/webgpu` mantiene un proveedor WebGPU antiguo que puede producir salidas incorrectas en algunos grafos `fp16`; es necesario usar `onnxruntime-web/webgpu` (versión 1.30 o superior) para el proveedor actual.
- La memoria reportada corresponde a carga ligera; lotes mayores o la configuración por defecto del pool de memoria de ONNX Runtime incrementan el consumo.
- No se publican detalles de arquitectura, parámetros ni dataset, lo que dificulta evaluar la idoneidad del modelo para dominios específicos sin pruebas propias.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Younicorn/yolo26l-sem-ONNX
- Checkpoint original de Ultralytics: https://github.com/ultralytics/assets/releases/latest/download/yolo26l-sem.pt
- Repositorio de Ultralytics (referencia de licencia y assets): https://github.com/ultralytics/assets
