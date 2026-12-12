# Younicorn/yolo26n-cls-ONNX

## Resumen

yolo26n-cls-ONNX es una exportación a formato ONNX del modelo de clasificación de imágenes yolo26n-cls, perteneciente a la familia Ultralytics YOLO. El repositorio, publicado por el usuario Younicorn, distribuye los grafos ONNX listos para su carga directa en cualquier runtime compatible con ONNX Runtime (Python, C++, C#, transformers.js). El modelo base se obtiene desde los assets oficiales de Ultralytics, y esta ficha cubre únicamente el artefacto ONNX derivado.

El modelo resuelve la tarea de clasificación de imágenes (image classification), no detección de objetos ni segmentación, pese a la nomenclatura de la familia YOLO. El sufijo "n" indica la variante nano, la de menor tamaño de la familia, orientada a inferencia de baja latencia en hardware modesto. La variante publicada es fp16, con pesos y cómputo en float16, y un tamaño de grafo de 6 MB.

La relevancia de este repositorio es su carácter de distribución multi-precisión en ONNX: el autor empaqueta los grafos por componente y precisión con pesos externos (`*.onnx_data`) junto al grafo principal, de modo que cualquier programa con ONNX Runtime puede cargarlos sin conversión adicional. La licencia es AGPL-3.0, heredada del modelo base de Ultralytics.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN de clasificación de imágenes (familia Ultralytics YOLO, variante nano); detalles de capas no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | fp16 (única precisión publicada); fp32 no publicado |
| Idiomas soportados | no disponible (modelo de visión; sin capacidades lingüísticas) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo es una red convolucional de clasificación de imágenes de la familia Ultralytics YOLO, en su variante nano. El artefacto publicado es una conversión a ONNX del checkpoint `yolo26n-cls.pt` distribuido en los assets oficiales de Ultralytics, con pesos y operaciones en float16. El repositorio organiza los grafos como `onnx/{componente}_{precisión}.onnx`, con los pesos externos en ficheros `*.onnx_data` adyacentes.

No se dispone de información sobre el dataset de entrenamiento, el número de imágenes, la composición de las clases ni si hubo técnicas de ajuste fino posteriores. El autor indica que las variantes que perdían calidad fueron eliminadas y no listadas, y que los grafos float32, que sirven de referencia para construir el resto, no se publican. La calidad de la variante fp16 se mide como fidelidad al float32: similitud coseno de las salidas sobre entradas reales, con un valor reportado del 100,00 % sobre el conjunto coco-cls.

## Capacidades

- Clasificación de imágenes: asigna una etiqueta de clase a una imagen de entrada; es la tarea declarada por el nombre del modelo (`-cls`).
- Inferencia en fp16 sobre GPU y WebGPU, con soporte de ejecución en CPU cuando la precisión lo permite.
- Carga directa en ONNX Runtime desde Python, C++, C#, transformers.js y otros lenguajes con binding de ONNX Runtime.
- Pesos externos empaquetados junto al grafo, lo que simplifica el despliegue sin pasos de conversión.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto.
- No dispone de capacidades multilingües, de visión generativa ni de modo thinking.

## Casos de uso

- Clasificación de imágenes en el navegador: el grafo fp16 de 6 MB puede cargarse con transformers.js o WebGPU en el cliente, clasificando imágenes sin enviar datos a un servidor y con una latencia de decenas de milisegundos.
- Etiquetado automático de lotes de imágenes: integrado en un pipeline de ONNX Runtime en Python, permite preclasificar grandes volúmenes de imágenes antes de un etiquetado humano, reduciendo el coste de anotación.
- Filtrado previo en sistemas de visión: como primera etapa de un pipeline más complejo, descarta imágenes que no pertenecen a las clases de interés antes de invocar modelos más pesados de detección o segmentación.
- Moderación de contenido por categoría visual: clasifica imágenes entrantes en categorías predefinidas para enrutar casos dudosos a revisión humana, con un coste de cómputo bajo gracias a la variante nano.
- Clasificación en dispositivos de borde: el tamaño reducido y la ejecución en fp16 permiten desplegarlo en GPUs de consumo o entornos con recursos limitados, con 278 MB de VRAM medidos en una RTX 4070 Ti.
- Prototipado rápido de aplicaciones de visión: al estar en ONNX y con pesos externos incluidos, permite validar una idea de producto en C#, C++ o Python sin depender del ecosistema de entrenamiento de Ultralytics.

## Benchmarks y rendimiento

| Metrica | Valor | Entorno |
|---|---|---|
| Fidelidad fp16 vs float32 (coco-cls) | 100,00 % (similitud coseno) | RTX 4070 Ti, ONNX Runtime 1.29, CUDA |
| Velocidad fp16 | 51,2 items/s | RTX 4070 Ti, ONNX Runtime 1.29, CUDA |
| VRAM fp16 | 278 MB | RTX 4070 Ti, ONNX Runtime 1.29, CUDA |
| Tamaño del grafo fp16 | 6 MB | — |

No se han publicado resultados de benchmarks de precisión (accuracy, top-1, top-5) sobre datasets de clasificación en la información disponible; la única métrica de calidad reportada es la fidelidad al grafo float32.

## Requisitos de hardware

- VRAM estimada para inferencia: 278 MB en fp16, medidos sobre una RTX 4070 Ti.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA y suficiente memoria; el modelo cabe holgadamente en GPUs de consumo.
- Cabe en GPU de consumo: sí, con 278 MB de VRAM en fp16; también puede ejecutarse en CPU y en WebGPU.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), con ejecución en CUDA, CPU o WebGPU según la precisión.
- Latencia y throughput: 51,2 items/s en fp16 sobre RTX 4070 Ti con ONNX Runtime 1.29; no se dispone de medidas para CPU ni para otras GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yolo26n-cls-ONNX (fp16) | no disponible | no aplica | fidelidad 100,00 % vs fp32 en coco-cls | AGPL-3.0 | ONNX, pesos externos |
| yolo26n-cls.pt (base Ultralytics) | no disponible | no aplica | métrica de tarea no disponible | AGPL-3.0 | PyTorch (.pt) |
| Otras variantes YOLO-cls de Ultralytics | no disponible | no aplica | no disponible | AGPL-3.0 | PyTorch, ONNX |

No se dispone de datos de benchmarks comparativos con modelos de clasificación de otras familias (ResNet, EfficientNet, ViT) en la información proporcionada.

## Limitaciones y advertencias

- Licencia AGPL-3.0: el uso comercial en servicios en red obliga a liberar el código fuente derivado bajo la misma licencia; revisar implicaciones antes de desplegar en producción.
- Modelo de clasificación, no de detección ni segmentación: no proporciona cajas delimitadoras ni máscaras.
- Solo se publica la precisión fp16; el grafo float32 de referencia no está disponible, lo que impide reproducir la comparación de fidelidad.
- El autor elimina las variantes que pierden calidad, por lo que no hay alternativas de precisión publicadas en este repositorio.
- No se documentan sesgos del dataset de entrenamiento, clases soportadas ni composición de los datos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño reportado es 0.0 GB, lo que puede indicar que los ficheros no están subidos o que el tamaño no se ha calculado; verificar antes de depender de él.
- La fecha de creación indicada (2026-12-12) es posterior a la fecha actual, lo que sugiere un posible error en los metadatos del repositorio.
- No se dispone de información sobre el rendimiento en CPU, WebGPU ni en GPU distintas de la RTX 4070 Ti.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/yolo26n-cls-ONNX
- Checkpoint base: https://github.com/ultralytics/assets/releases/latest/download/yolo26n-cls.pt
- Repositorio Ultralytics: https://github.com/ultralytics
- ONNX Runtime: https://onnxruntime.ai/
