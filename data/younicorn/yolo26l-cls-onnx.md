# Younicorn/yolo26l-cls-ONNX

## Resumen

`Younicorn/yolo26l-cls-ONNX` es un repositorio de grafos ONNX derivados del modelo de clasificación de imágenes `yolo26l-cls.pt` publicado en los assets oficiales de Ultralytics. El autor, Younicorn, ha convertido los pesos originales a formato ONNX en dos precisiones (fp32 y fp16) con pesos externos (`*.onnx_data`), de modo que cualquier runtime compatible con ONNX (ONNX Runtime en Python, C++, C# o `onnxruntime-web` en navegador) pueda cargarlos directamente sin herramientas de conversión adicionales.

El modelo resuelve la tarea de clasificación de imágenes de propósito general (pipeline `image-classification`). Está pensado para inferencia en producción heterogénea: GPU con CUDA, CPU, WebGPU y WASM. El repositorio ocupa unos 0,1 GB, con un grafo fp32 de 57 MB y un grafo fp16 de 28 MB, y reporta velocidades de 89,6 y 101,6 imágenes/s respectivamente sobre una RTX 4070 Ti con ONNX Runtime 1.29.

Su relevancia actual está en ofrecer una alternativa lista para desplegar en entornos donde no se desea depender del framework PyTorch original, incluyendo navegadores mediante `onnxruntime-web` 1.30 o superior. La licencia AGPL-3.0 heredada de Ultralytics es una restricción crítica para uso comercial propietario.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | YOLO (familia ultralytics) para clasificación de imágenes; detalles internos no disponibles |
| Parámetros totales | no disponible (el sufijo `l` indica variante large, recuento exacto no publicado) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantización | fp32, fp16 |
| Idiomas soportados | no disponible (modelo de visión; sin etiquetas de idioma) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

Se trata de una red convolucional de la familia YOLO en su variante de clasificación (`-cls`), exportada a ONNX. La model card no describe la arquitectura interna, el número de capas ni los datos de entrenamiento; únicamente indica que los grafos provienen de `yolo26l-cls.pt`, distribuido en los releases de Ultralytics, y que mantienen la licencia AGPL-3.0 del archivo original.

No hay información sobre el corpus de entrenamiento, número de tokens o imágenes, composición del dataset ni si hubo ajuste con RLHF/DPO (procedimiento no habitual en modelos de visión). La innovación técnica destacable del repositorio no está en el modelo sino en el empaquetado: publica fp32 y fp16 en un mismo repositorio, con pesos externos, y reporta métricas de fidelidad frente al grafo fp32 (cosine similarity 1,000 para fp16) y comprobaciones de calidad sobre `vision coco-cls`. El autor señala que las variantes que perdían calidad o no aportaban ganancia fueron eliminadas.

## Capacidades

- Clasificación de imágenes: salida de etiquetas/clases a partir de una imagen de entrada.
- Inferencia multiplataforma mediante ONNX Runtime en Python, C++, C# y en navegador con `onnxruntime-web` (WebGPU y WASM).
- Soporte de WebGPU con `onnxruntime-web` 1.30 o superior; el import plano `onnxruntime-web` usa un proveedor WebGPU antiguo que puede dar salidas incorrectas en algunos grafos fp16.
- Precisión configurable: fp32 como referencia de fidelidad y fp16 con menor tamaño y mayor velocidad.
- No dispone de generación de texto, tool calling, capacidades de agente, razonamiento multi-paso ni modo thinking.
- Capacidades multilingües: no disponibles / no aplicables.
- No se documentan capacidades de detección, segmentación, visión-lenguaje ni audio.

## Casos de uso

- Moderación de contenido visual en servidores: clasificar imágenes subidas por usuarios antes de publicarlas, ejecutando el grafo fp32 o fp16 en ONNX Runtime sobre CPU o GPU según la carga.
- Clasificación en el navegador sin backend: usar `onnxruntime-web` con WebGPU para etiquetar imágenes en el cliente y reducir el envío de datos al servidor.
- Etiquetado masivo de datasets: procesar lotes de imágenes con el grafo fp32 en GPU (89,6 imágenes/s en la RTX 4070 Ti de referencia) para generar etiquetas preliminares.
- Pipelines de control de calidad industrial: clasificar piezas o productos en cadenas de inspección donde el runtime ONNX se integra en aplicaciones C++ o C# existentes.
- Aplicaciones de escritorio y móviles con ONNX Runtime: incorporar clasificación de imágenes en apps nativas sin arrastrar PyTorch como dependencia.
- Prototipado en entornos con recursos limitados: el grafo fp16 de 28 MB y 315 MB de memoria en carga ligera permite desplegar en máquinas modestas o contenedores pequeños.
- Servicios de búsqueda y organización de imágenes: preetiquetar fotos para indexación por categoría antes de un análisis más fino.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (top-1/top-5, MMLU, HumanEval, etc.) en la información disponible. La model card sí publica métricas de fidelidad y rendimiento operativo:

| Precisión | Tamaño | Plataformas | Fidelidad a fp32 | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp32 | 57 MB | GPU, CPU, WebGPU, WASM | referencia | 89,6 imágenes/s (GPU) | 445 MB |
| fp16 | 28 MB | GPU, CPU, WebGPU, WASM | 1,000 (cosine similarity) | 101,6 imágenes/s (GPU) | 315 MB |

Mediciones realizadas en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29. La velocidad y la memoria de fp16 se midieron en sus propias condiciones; la memoria corresponde a carga ligera y aumenta con lotes mayores o con el pool de memoria por defecto de ONNX Runtime.

## Requisitos de hardware

- VRAM estimada: no disponible como cifra de VRAM; la model card reporta consumo de memoria del proceso de 445 MB (fp32) y 315 MB (fp16) en carga ligera.
- GPU recomendadas: la referencia medida es una NVIDIA RTX 4070 Ti (12 GB) con CUDA; no se publican mediciones en A100, H100 ni otras GPU.
- Cabe en GPU de consumo: sí, con los consumos de memoria indicados (445 MB fp32 / 315 MB fp16), ampliamente por debajo de los 8 GB de una GPU de gama media.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), `onnxruntime-web` con WebGPU (requiere versión 1.30 o superior) y WASM.
- Latencia y throughput: 89,6 imágenes/s en fp32 y 101,6 imágenes/s en fp16 sobre RTX 4070 Ti; no se publican latencias por imagen ni throughput en CPU.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada (ni resultados de precisión del propio modelo ni especificaciones de alternativas). No disponible.

## Limitaciones y advertencias

- Licencia AGPL-3.0: obliga a liberar el código fuente de las obras derivadas que se distribuyan o se ofrezcan como servicio en red; es incompatible con productos propietarios cerrados sin licencia comercial de Ultralytics.
- La model card no documenta sesgos, dominios de entrenamiento ni clases concretas, por lo que el riesgo de sesgo y de alucinación de etiquetas no puede evaluarse con los datos disponibles.
- No hay información sobre idiomas ni sobre el conjunto de etiquetas; la salida depende exclusivamente del modelo original `yolo26l-cls.pt`.
- En navegador, el import `onnxruntime-web` por defecto usa un proveedor WebGPU antiguo que puede producir salidas incorrectas en algunos grafos fp16; debe usarse `onnxruntime-web/webgpu` 1.30 o superior.
- Los pesos externos (`*.onnx_data`) deben distribuirse junto al grafo ONNX; cargar solo el `.onnx` fallará.
- La memoria reportada corresponde a carga ligera; lotes grandes o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- El repositorio tiene 98 descargas y 0 likes en el momento de la consulta, sin validación comunitaria adicional.
- No se publican métricas de precisión (top-1/top-5) del modelo base, solo fidelidad frente a fp32.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/yolo26l-cls-ONNX
- Pesos originales (Ultralytics assets): https://github.com/ultralytics/assets/releases/latest/download/yolo26l-cls.pt
