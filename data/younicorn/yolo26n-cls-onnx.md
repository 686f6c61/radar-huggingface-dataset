# Younicorn/yolo26n-cls-ONNX

## Resumen

`Younicorn/yolo26n-cls-ONNX` es un repositorio de grafos ONNX derivados del modelo de clasificación de imágenes `yolo26n-cls.pt` de Ultralytics. El autor, Younicorn, publica en un único repositorio todas las precisiones disponibles (`fp32` y `fp16`) en la ruta `onnx/{component}_{precision}.onnx`, con los pesos externos adyacentes en ficheros `*.onnx_data`. El objetivo es ofrecer una versión portable del clasificador YOLO26n que cualquier runtime de ONNX Runtime pueda cargar directamente, incluyendo Python, C++, C#, transformers.js y entornos de navegador.

La relevancia del repositorio reside en su portabilidad y en la inclusión de métricas de fidelidad, velocidad y memoria medidas por el autor sobre hardware concreto (RTX 4070 Ti de 12 GB e Intel i7-8700K con ONNX Runtime 1.29). No se trata de un modelo de lenguaje, sino de un clasificador de imágenes de la familia YOLO, por lo que las secciones de arquitectura, capacidades y casos de uso se adaptan a esa naturaleza.

El repositorio tiene un tamaño de 0.0 GB, 79 descargas y 0 likes en el momento de la consulta, y se distribuye bajo licencia AGPL-3.0, heredada del modelo original de Ultralytics.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional de clasificacion de imagenes YOLO26n (variante `cls`), exportada a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | fp32 y fp16 (pesos y computo en float32 y float16) |
| Idiomas soportados | no disponible (modelo de vision, sin interfaz de texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`); ruta `onnx/{component}_{precision}.onnx` |
| Libreria | onnx |
| Pipeline | image-classification |
| Tamano por variante | fp32: 11 MB; fp16: 6 MB |
| Runtime minimo en navegador | onnxruntime-web 1.30 o superior para WebGPU y WASM |

## Arquitectura y entrenamiento

El modelo es la variante de clasificación de imágenes de la familia YOLO26n de Ultralytics, exportada a grafos ONNX. La arquitectura subyacente es una red neuronal convolucional (CNN) de clasificación de imágenes; la información disponible no detalla el número de capas, canales ni el esquema exacto de bloques. El repositorio no incluye detalles sobre el dataset de entrenamiento, el número de tokens o imágenes vistas, ni sobre si se aplicó algún tipo de ajuste fino o destilación.

La innovación técnica del repositorio es la exportación multi-precisión a ONNX con pesos externos, de modo que un mismo programa puede cargar el grafo en `fp32` o `fp16` según el hardware y el runtime. El autor indica que las variantes que perdían calidad o no aportaban ganancias fueron eliminadas y no se listan. La fidelidad se mide como similitud coseno de las salidas frente al grafo `fp32` de referencia sobre entradas reales; para `fp16` se reporta una fidelidad del 100.00 % en la métrica `vision coco-cls`. El grafo `fp32` de referencia también se publica.

## Capacidades

- Clasificación de imágenes: el pipeline declarado es `image-classification`, por lo que el modelo asigna etiquetas de clase a una imagen de entrada.
- Inferencia en múltiples runtimes: los grafos ONNX son cargables por cualquier programa de ONNX Runtime (Python, C++, C#, transformers.js).
- Ejecución en navegador: soporte de WebGPU y WASM mediante `onnxruntime-web` 1.30 o superior; para WebGPU debe importarse `onnxruntime-web/webgpu` y crear la sesión con `executionProviders: ["webgpu"]`.
- Ejecución en GPU y CPU: las precisiones `fp32` y `fp16` corren en GPU, CPU, WebGPU y WASM según la tabla del autor.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes, multilingüismo ni visión generativa; el modelo es exclusivamente un clasificador de imágenes.

## Casos de uso

- Clasificación de imágenes en el navegador: cargando el grafo `fp16` (6 MB) con `onnxruntime-web` 1.30 y el proveedor WebGPU, se puede clasificar una imagen en el cliente sin enviar datos al servidor, lo que es adecuado para aplicaciones de privacidad y para reducir costes de backend.
- Servicio de clasificación en producción con ONNX Runtime: el grafo `fp32` (11 MB) puede servirse en un proceso Python o C++ con CUDA, con una velocidad medida de 155.5 imágenes/s en GPU, adecuado para pipelines de moderación de contenido o etiquetado automático.
- Clasificación en dispositivos de borde con CPU: la variante `fp16` o `fp32` puede ejecutarse en CPU (el autor midió con un Intel i7-8700K) para escenarios de bajo consumo donde no hay GPU disponible.
- Integración en aplicaciones de escritorio C# o C++: al ser ONNX, el modelo se carga directamente desde aplicaciones nativas sin dependencias de Python, útil para herramientas de escritorio que organizan fotos o detectan categorías.
- Prototipado rápido con transformers.js: el grafo puede integrarse en proyectos JavaScript/TypeScript que ya usan transformers.js, facilitando demos y pruebas de concepto de clasificación de imágenes.
- Evaluación comparativa de precisión: el repositorio publica `fp32` y `fp16` con métricas de fidelidad, lo que permite a un equipo medir el impacto de usar `fp16` antes de desplegarlo en producción.
- Clasificación por lotes en servidores con GPU: con una velocidad de 163.0 imágenes/s en `fp16` sobre RTX 4070 Ti, el modelo es adecuado para procesar lotes de imágenes en tareas de etiquetado o análisis.

## Benchmarks y rendimiento

El autor publica métricas de precisión, velocidad y memoria medidas sobre una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29. La fidelidad es la similitud coseno de las salidas frente al grafo `fp32` sobre entradas reales (1 = idéntico). La memoria es la que ocupa el proceso en carga ligera; un lote mayor o el pool de memoria por defecto de ONNX Runtime consumen más. El tamaño es lo que carga un programa (un decoder fusionado o su par dividido, no ambos). Una celda vacía de velocidad o memoria indica que no se midió en las condiciones de esa precisión.

| Precision | Tamano | Ejecuta en | Calidad | Velocidad | Memoria |
|---|---|---|---|---|---|
| `fp32` | 11 MB | GPU, CPU, WebGPU, WASM | fidelidad a float32: referencia | 155.5 imagenes/s (GPU) | 251 MB |
| `fp16` | 6 MB | GPU, CPU, WebGPU, WASM | vision coco-cls: fidelidad 100.00 % | 163.0 imagenes/s (GPU) | 229 MB |

No se han publicado resultados de benchmarks adicionales (por ejemplo, top-1 o top-5 de ImageNet) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; la memoria de proceso medida es de 251 MB en `fp32` y 229 MB en `fp16` en carga ligera, lo que incluye el runtime y no solo los pesos.
- GPU recomendadas: el autor midió sobre una NVIDIA RTX 4070 Ti (12 GB) con CUDA; no se especifican otras GPU.
- Cabe en GPU de consumo: sí, por el tamaño de los grafos (11 MB y 6 MB) y la memoria de proceso reportada, es apto para GPU de consumo; el autor solo documenta la RTX 4070 Ti.
- CPU: medido sobre un Intel i7-8700K con ONNX Runtime 1.29.
- Navegador: WebGPU y WASM requieren `onnxruntime-web` 1.30 o superior; con el importe plano `onnxruntime-web` (proveedor WebGPU antiguo) algunos grafos `fp16` dan salidas incorrectas.
- Opciones de despliegue: ONNX Runtime en Python, C++, C#, transformers.js y onnxruntime-web (WebGPU y WASM).
- Latencia y throughput: 155.5 imágenes/s en `fp32` y 163.0 imágenes/s en `fp16` sobre RTX 4070 Ti con CUDA; no se reportan latencias por imagen ni throughput en CPU.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. El repositorio es una exportación ONNX de `yolo26n-cls.pt` de Ultralytics; no se incluyen métricas de otros clasificadores YOLO ni de alternativas como ResNet o EfficientNet, por lo que no es posible establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Licencia AGPL-3.0: es una licencia copyleft fuerte; el uso comercial y la distribución de obras derivadas pueden obligar a liberar el código fuente bajo la misma licencia. Es la licencia del modelo original de Ultralytics y debe revisarse antes de integrarlo en productos propietarios.
- Sesgos conocidos: no disponible; el repositorio no documenta sesgos del clasificador.
- Riesgo de alucinación: no aplica en el sentido de modelos de lenguaje, pero un clasificador puede asignar etiquetas erróneas con alta confianza; no se reportan métricas de calibración.
- Limitaciones de contexto o idioma: no aplica; el modelo no procesa texto.
- Precisión `fp16` en navegador: con el importe plano `onnxruntime-web` (proveedor WebGPU antiguo) algunos grafos `fp16` producen salidas incorrectas; es obligatorio usar `onnxruntime-web/webgpu` 1.30 o superior para WebGPU.
- Memoria: la memoria reportada corresponde a carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen más.
- Trazabilidad: el repositorio tiene 0 likes y 79 descargas, y no incluye detalles de entrenamiento ni de evaluación más allá de la fidelidad frente a `fp32`; conviene validar el modelo en el dominio de aplicación antes de usarlo en producción.
- Fechas del repositorio: creado el 2026-12-12 y actualizado el 2026-12-15 según los metadatos; verificar la vigencia de los enlaces de descarga de Ultralytics.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/yolo26n-cls-ONNX
- Modelo original de Ultralytics: https://github.com/ultralytics/assets/releases/latest/download/yolo26n-cls.pt
- ONNX Runtime: https://onnxruntime.ai/
- onnxruntime-web: https://www.npmjs.com/package/onnxruntime-web
- transformers.js: https://github.com/huggingface/transformers.js
