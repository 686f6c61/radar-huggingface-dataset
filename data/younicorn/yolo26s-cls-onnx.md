# Younicorn/yolo26s-cls-ONNX

## Resumen

yolo26s-cls-ONNX es una conversión a formato ONNX del modelo de clasificación de imágenes yolo26s-cls, publicado por el usuario Younicorn en Hugging Face. Se trata de una variante de la familia YOLO de Ultralytics orientada a la tarea de clasificación (no a detección), exportada a grafos ONNX en dos precisiones distintas: fp16 y una cuantización propia denominada "Youni Dynamic" (yd-q8xf16). El repositorio empaqueta todos los grafos en una única ubicación con la convención `onnx/{componente}_{precisión}.onnx`, con pesos externos en ficheros `*.onnx_data` adyacentes.

El interés del artefacto reside en su portabilidad: cualquier programa compatible con ONNX Runtime (Python, C++, C#, transformers.js) puede cargar los grafos directamente, sin depender del framework original de entrenamiento. El modelo base procede del repositorio de assets de Ultralytics y hereda su licencia AGPL-3.0. No se especifican parámetros, longitud de contexto ni idiomas, ya que es un modelo de visión y no de lenguaje.

La información disponible es escasa: el repositorio no registra descargas ni interacciones, no indica el pipeline de Hugging Face y la model card se limita a describir las precisiones publicadas y sus métricas de fidelidad y velocidad medidas en una RTX 4070 Ti. Los grafos float32 de referencia, según el autor, no se publican.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | red neuronal convolucional de clasificación de imágenes (familia YOLO de Ultralytics, variante cls); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | fp16 (float16 en pesos y cómputo) y yd-q8xf16 (Youni Dynamic, 9,0 bits de media, cómputo float16) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`); no se publican los grafos float32 de referencia |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base yolo26s-cls más allá de su pertenencia a la familia YOLO de Ultralytics en su variante de clasificación. La model card no detalla el número de capas, el tipo de bloques convolucionales ni el esquema de atención, y tampoco documenta el dataset de entrenamiento, el número de tokens o imágenes procesadas, ni si hubo etapas de ajuste fino supervisado adicionales.

La innovación documentada es de naturaleza de despliegue, no de entrenamiento. El autor publica dos precisiones: fp16, con pesos y cómputo en float16, y yd-q8xf16, una cuantización dinámica propia ("Youni Dynamic") que promedia 9,0 bits y mantiene el cómputo en float16. Según la model card, las variantes que perdían calidad fueron descartadas y no se listan. La calidad se expresa como fidelidad al grafo float32: similitud coseno de las salidas respecto al grafo de referencia sobre entradas reales, con 1 indicando identidad total.

## Capacidades

- Clasificación de imágenes: el modelo está diseñado para asignar una categoría a una imagen de entrada, evaluado sobre el dataset coco-cls según la model card.
- Ejecución multiplataforma mediante ONNX Runtime: los grafos pueden cargarse desde Python, C++, C#, transformers.js y otros entornos compatibles.
- Inferencia en GPU y WebGPU para la precisión fp16; la precisión yd-q8xf16 añade soporte de CPU y wasm (WebGPU solo cuando no hay operaciones MatMul a 8 bits).
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni multilingüismo, por tratarse de un modelo de visión.
- No se documentan modos especiales como thinking mode, visión-lenguaje, audio u otras modalidades.

## Casos de uso

- Clasificación de imágenes en producción con ONNX Runtime: el grafo fp16 puede integrarse en servicios de inferencia en GPU con un consumo de VRAM de 280 MB, adecuado para despliegues con muchos procesos concurrentes sobre la misma tarjeta.
- Etiquetado automático de grandes lotes de imágenes: con 167,1 items/s en la precisión yd-q8xf16 sobre una RTX 4070 Ti, el modelo permite procesar volúmenes elevados por unidad de tiempo en tareas de clasificación por lotes.
- Inferencia en el navegador: la precisión yd-q8xf16 declara soporte wasm, lo que permite ejecutar la clasificación en cliente sin backend, útil en aplicaciones web que necesitan preprocesar o filtrar imágenes localmente.
- Despliegue en CPU sin GPU dedicada: la variante cuantizada está pensada para CPU, lo que facilita su uso en entornos de borde o servidores sin acelerador, con un coste de calidad medido como fidelidad del 98,50 % respecto a float32.
- Integración en pipelines de C++ o C#: al ser ONNX estándar, el modelo puede incrustarse en aplicaciones de escritorio o sistemas embebidos que ya usan ONNX Runtime, sin necesidad de portar el framework de Ultralytics.
- Prototipado rápido de clasificadores de imágenes: al publicarse todos los grafos en un único repositorio con convención de nombres clara, un equipo puede comparar fp16 frente a la cuantización dinámica con el mismo código de carga y elegir el equilibrio entre velocidad y fidelidad.

## Benchmarks y rendimiento

Los únicos datos publicados en la model card son mediciones de fidelidad, velocidad y VRAM sobre una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29 y CUDA, evaluadas sobre el dataset coco-cls:

| Precision | Tamano | Ejecuta en | Calidad (fidelidad a float32) | Velocidad | VRAM |
|---|---|---|---|---|---|
| fp16 | 14 MB | GPU, WebGPU | 99,50 % | 48,3 items/s | 280 MB |
| yd-q8xf16 | 9 MB | GPU, CPU, wasm | 98,50 % | 167,1 items/s | 273 MB |

No se han publicado resultados de benchmarks estándar (exactitud top-1, top-5 u otras métricas de clasificación) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 280 MB en fp16 y 273 MB en yd-q8xf16, según las mediciones del autor sobre una RTX 4070 Ti.
- GPU recomendadas: cualquier GPU con soporte CUDA y suficiente VRAM para los grafos; el autor mide sobre una RTX 4070 Ti (12 GB), pero el consumo real es inferior a 0,3 GB, por lo que tarjetas de gama baja también deberían poder ejecutarlo.
- Cabe en GPU de consumo: sí, con amplio margen, dado el reducido consumo de VRAM declarado.
- Opciones de despliegue: ONNX Runtime en Python, C++, C#, transformers.js; la variante yd-q8xf16 añade CPU y wasm. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de visión de este tipo.
- Latencia y throughput estimados: 48,3 items/s en fp16 y 167,1 items/s en yd-q8xf16 sobre la RTX 4070 Ti, según la model card.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La model card no incluye comparaciones con otras variantes de YOLO de clasificación, con MobileNet, EfficientNet ni con otros clasificadores de imágenes. Los datos de fidelidad y velocidad solo son comparables internamente entre las dos precisiones publicadas en este mismo repositorio.

## Limitaciones y advertencias

- La licencia AGPL-3.0 impone obligaciones copyleft fuertes: el uso comercial en servicios en red puede requerir la publicación del código fuente derivado; conviene revisar las implicaciones antes de integrarlo en producción.
- El repositorio no registra descargas ni interacciones y la fecha de creación indicada es 2026-12-12, lo que no permite validar su madurez ni su mantenimiento.
- No se publican los grafos float32 de referencia, por lo que la fidelidad declarada no es verificable de forma independiente a partir del repositorio.
- Las métricas de calidad son de fidelidad al grafo float32, no de exactitud de clasificación sobre coco-cls; no se informa de top-1 ni top-5.
- La cuantización yd-q8xf16 tiene soporte WebGPU limitado: solo cuando no hay operaciones MatMul a 8 bits, según la model card.
- No se documentan sesgos, riesgos de alucinación ni limitaciones idiomáticas, ya que no es un modelo de lenguaje; para un clasificador de imágenes, los sesgos dependerían del dataset de entrenamiento del modelo base, que no se detalla.
- El pipeline de Hugging Face no está declarado, lo que puede dificultar la carga automática con las utilidades estándar de la librería transformers.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Younicorn/yolo26s-cls-ONNX
- Pesos originales del modelo base: https://github.com/ultralytics/assets/releases/latest/download/yolo26s-cls.pt
- Repositorio de assets de Ultralytics (origen del modelo y de la licencia): https://github.com/ultralytics/assets/releases/latest
