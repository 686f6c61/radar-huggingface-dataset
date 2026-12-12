# Younicorn/yolo26x-seg-ONNX

## Resumen

yolo26x-seg-ONNX es la conversión a formato ONNX del modelo de segmentación de instancias YOLO26x-seg, distribuido por el usuario Younicorn. El modelo original forma parte de la familia YOLO26 de Ultralytics y está orientado a tareas de detección y segmentación de objetos en imágenes, una de las variantes de mayor tamaño (sufijo "x") de dicha familia. El repositorio publica únicamente los grafos ONNX, no los pesos originales en PyTorch.

La relevancia de esta publicación radica en que empaqueta en un solo repositorio dos precisiones distintas del mismo grafo (`fp16` y `yd-q8mf16`), con los pesos externos adjuntos en ficheros `*.onnx_data`, de modo que cualquier programa compatible con ONNX Runtime (Python, C++, C#, transformers.js) puede cargarlos directamente sin necesidad de exportar el modelo desde Ultralytics. Esto simplifica el despliegue en entornos donde no se dispone de PyTorch o donde se prefiere un runtime más ligero.

El repositorio es de tamaño reducido (0,2 GB), no acumula descargas ni interacciones y no incluye información sobre el pipeline ni sobre los idiomas soportados. La licencia es AGPL-3.0, heredada del modelo original de Ultralytics, lo que condiciona su uso en productos comerciales cerrados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional de detección y segmentación (familia YOLO26 de Ultralytics); grafo ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | `fp16` (float16 en pesos y cómputo) y `yd-q8mf16` (Youni Dynamic, 8,4 bits de media, cómputo en float16) |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos en ficheros `*.onnx_data` |

## Arquitectura y entrenamiento

El modelo subyacente es yolo26x-seg, una red de la familia YOLO26 de Ultralytics especializada en segmentación de instancias, es decir, produce máscaras por objeto además de cajas delimitadoras y etiquetas de clase. La variante "x" corresponde al tamaño más grande de la familia, aunque la model card no detalla el número de parámetros ni la profundidad de la red. No se dispone de información sobre la composición del dataset de entrenamiento, el número de imágenes utilizadas ni si se aplicaron técnicas de aumento de datos o destilación.

La aportación del repositorio no es el entrenamiento sino la conversión y cuantización. Se publican dos grafos: uno en `fp16`, con pesos y cómputo en media precisión, y otro en `yd-q8mf16`, una cuantización dinámica propietaria denominada "Youni Dynamic" que aplica 8,4 bits de media a los pesos manteniendo el cómputo en float16. Según la model card, las variantes que perdían calidad fueron descartadas y no se listan; los grafos en float32 sirven de referencia para medir la fidelidad pero no se publican. La fidelidad se mide como similitud coseno entre las salidas del grafo cuantizado y las del grafo float32 sobre entradas reales.

## Capacidades

- Segmentación de instancias: genera máscaras por objeto, además de cajas delimitadoras y clases, sobre imágenes de entrada.
- Detección de objetos: el grafo produce las salidas habituales de la familia YOLO para localización y clasificación.
- Inferencia en GPU, CPU y WebAssembly: el grafo `yd-q8mf16` está pensado para ejecutarse también en CPU y wasm, y en WebGPU cuando no hay operaciones MatMul a 8 bits.
- Compatibilidad con múltiples lenguajes y entornos: al ser ONNX, se puede cargar desde Python, C++, C# o transformers.js mediante ONNX Runtime.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, al no ser un modelo de lenguaje.
- No dispone de modo de razonamiento (thinking mode), visión-lenguaje ni audio.

## Casos de uso

- Segmentación de objetos en imágenes para pipelines de visión artificial: el grafo ONNX se carga directamente en ONNX Runtime y produce máscaras por instancia, adecuado para tareas de conteo o medición de áreas en imágenes industriales.
- Despliegue en aplicaciones de escritorio o web sin PyTorch: al publicarse como ONNX con pesos externos, puede integrarse en aplicaciones C#, C++ o JavaScript que ya usan ONNX Runtime, evitando añadir la dependencia de Ultralytics.
- Procesamiento en CPU o entornos sin GPU: la variante `yd-q8mf16` está diseñada para ejecutarse en CPU y wasm, lo que permite segmentar imágenes en servidores sin acelerador o en el navegador.
- Prototipado rápido de sistemas de segmentación: al estar el grafo ya exportado y con dos precisiones disponibles, se puede comparar calidad y velocidad sin tener que exportar el modelo desde el `.pt` original.
- Automatización de anotación de datasets: las máscaras generadas pueden servir como preanotaciones para revisión humana en flujos de etiquetado de imágenes.
- Análisis de imágenes en tiempo casi real en GPU de gama media: con 16,2 items/s en `fp16` sobre una RTX 4070 Ti, es viable para lotes moderados de imágenes en tareas de inspección o monitorización.
- Inferencia en el navegador con WebGPU: la variante `fp16` puede ejecutarse en WebGPU, lo que habilita aplicaciones de segmentación del lado del cliente sin servidor.

## Benchmarks y rendimiento

Los únicos datos publicados en la model card son medidas de fidelidad, velocidad y VRAM sobre una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29 y CUDA, salvo las precisiones exclusivas de CPU. La calidad se expresa como fidelidad al grafo float32 (similitud coseno de salidas sobre entradas reales, donde 1 equivale a idéntico).

| Precision | Tamano | Ejecuta en | Calidad (coco-seg) | Velocidad | VRAM |
|---|---|---|---|---|---|
| `fp16` | 127 MB | GPU, WebGPU | fidelidad 99,86 % | 16,2 items/s | 818 MB |
| `yd-q8mf16` | 67 MB | GPU, CPU, wasm | fidelidad 98,51 % | 22,8 items/s | 723 MB |

No se han publicado resultados de benchmarks estándar (mAP, máscaras AP, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 818 MB en `fp16` y 723 MB en `yd-q8mf16`, según las medidas del autor sobre una RTX 4070 Ti.
- GPU recomendadas: el autor midió sobre una NVIDIA RTX 4070 Ti (12 GB); por el reducido consumo de VRAM, cabe en GPUs consumer de gama media y baja, aunque no se detallan modelos concretos.
- Cabe en GPU consumer: sí, con menos de 1 GB de VRAM en ambas precisiones, por lo que es apto para tarjetas de 4 GB o superiores.
- Opciones de despliegue: ONNX Runtime en Python, C++, C# y transformers.js; también WebGPU para la variante `fp16` y wasm para `yd-q8mf16`. No se mencionan vLLM, llama.cpp ni Ollama, que no aplican a un modelo de visión.
- Latencia y throughput: 16,2 items/s en `fp16` y 22,8 items/s en `yd-q8mf16` sobre RTX 4070 Ti con ONNX Runtime 1.29.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La model card no incluye comparaciones con otras variantes de YOLO26 ni con modelos de segmentación de otros autores, y no se han publicado métricas estándar que permitan una comparación rigurosa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yolo26x-seg-ONNX | no disponible | no aplica | fidelidad 99,86 % (`fp16`) | AGPL-3.0 | ONNX en Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La licencia AGPL-3.0 es copyleft fuerte: su uso en servicios en red puede obligar a liberar el código fuente del servicio, lo que supone una restricción relevante para productos comerciales cerrados.
- El repositorio no publica los grafos float32 de referencia, solo las versiones `fp16` y `yd-q8mf16`, por lo que no es posible verificar la fidelidad declarada sin el original.
- La cuantización `yd-q8mf16` pierde un 1,49 % de fidelidad respecto al grafo float32 según el autor; en aplicaciones sensibles a la precisión de las máscaras conviene validar con datos propios.
- No se detallan sesgos conocidos, composición del dataset de entrenamiento ni dominios de aplicación previstos, lo que dificulta evaluar su robustez fuera de los datos de validación del autor.
- Al ser un modelo de visión, no procesa texto ni mantiene conversaciones; no aplica la noción de alucinación lingüística, pero sí puede producir detecciones o máscaras erróneas en escenas fuera de distribución.
- El repositorio tiene cero descargas y cero interacciones, y fue creado y actualizado el mismo día, por lo que no cuenta con validación de la comunidad.
- No se indica la versión de ONNX Runtime mínima requerida ni la compatibilidad con versiones antiguas del runtime.
- El pipeline no está declarado en Hugging Face, lo que puede afectar a la carga automática desde algunas herramientas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Younicorn/yolo26x-seg-ONNX
- Pesos originales de Ultralytics: https://github.com/ultralytics/assets/releases/latest/download/yolo26x-seg.pt
- Repositorio de Ultralytics (referencia de la familia YOLO26): https://github.com/ultralytics
