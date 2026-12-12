# Younicorn/yolo26l-seg-ONNX

## Resumen

yolo26l-seg-ONNX es una conversión a formato ONNX del modelo de segmentación de instancias yolo26l-seg, publicado por el usuario Younicorn. El repositorio empaqueta los grafos ONNX del modelo en dos precisiones (fp16 y una cuantización dinámica propia denominada yd-q8mf16), junto con los pesos externos en ficheros `*.onnx_data`. No se trata de un modelo de lenguaje, sino de un modelo de visión por computador para segmentación, empaquetado para su uso directo con ONNX Runtime desde Python, C++, C# o transformers.js.

El modelo base procede del repositorio de assets de Ultralytics (yolo26l-seg.pt), y hereda su licencia AGPL-3.0. La aportación del autor es la exportación a ONNX y la cuantización, no el entrenamiento del modelo. El tamaño del repositorio es de 0,1 GB y el modelo no registra descargas ni likes en el momento de la consulta.

La relevancia de este artefacto es práctica: ofrece grafos ONNX listos para inferencia multiplataforma con métricas de fidelidad respecto al grafo float32 de referencia y medidas de velocidad y VRAM sobre una RTX 4070 Ti. No hay información publicada sobre arquitectura interna, datos de entrenamiento ni benchmarks de precisión de la tarea (mAP) en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: yolo26l-seg de Ultralytics; arquitectura interna no detallada) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantizacion | fp16 y yd-q8mf16 (Youni Dynamic, 8,4 bits de media, cómputo en float16) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base yolo26l-seg en la información proporcionada. Por la nomenclatura de Ultralytics, se trata de un modelo de la familia YOLO orientado a segmentación (sufijo "seg") en variante de tamaño "l" (large), pero no se detallan capas, bloques ni mecanismos de atención. Tampoco se documentan los datos de entrenamiento, el número de tokens o imágenes, ni si hubo etapas de ajuste fino o preferencias.

Lo que sí documenta el autor es el proceso de exportación y cuantización. El grafo float32 actúa como referencia y no se publica; a partir de él se generan las variantes fp16 (pesos y cómputo en float16) y yd-q8mf16 (cuantización dinámica propia de 8,4 bits de media con cómputo en float16). El autor indica que las variantes que perdían calidad fueron eliminadas y no se listan. La calidad se mide como fidelidad al float32 mediante similitud coseno de las salidas sobre entradas reales, no como precisión de la tarea.

## Capacidades

- Segmentación de instancias en imágenes (tarea coco-seg según la model card).
- Inferencia en GPU y WebGPU con la variante fp16.
- Inferencia en GPU, CPU y wasm con la variante yd-q8mf16 (WebGPU cuando ninguna MatMul está a 8 bits).
- Carga directa desde ONNX Runtime en Python, C++, C# y transformers.js.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni multilingüismo, al no ser un modelo de lenguaje.

## Casos de uso

- Segmentación de objetos en pipelines de visión artificial: el grafo ONNX se carga directamente en ONNX Runtime y produce máscaras de instancia por objeto, adecuado para conteo y delimitación de objetos en imágenes.
- Despliegue en aplicaciones de escritorio multiplataforma: al ser ONNX con pesos externos, puede integrarse en aplicaciones C++ o C# sin depender de PyTorch, usando la variante yd-q8mf16 para equipos sin GPU dedicada.
- Inferencia en navegador: la variante fp16 puede ejecutarse vía WebGPU y la yd-q8mf16 vía wasm, lo que permite segmentación en cliente sin backend.
- Procesamiento en CPU en entornos sin acelerador: la variante yd-q8mf16 corre en CPU según la model card, útil para servidores sin GPU o dispositivos de borde.
- Prototipado rápido con métricas de coste conocidas: el autor publica velocidad y VRAM medidas, lo que permite estimar requisitos antes de integrar el modelo en producción.
- Sistemas de análisis de imágenes con requisitos de licencia copyleft: al ser AGPL-3.0, encaja en proyectos que ya aceptan esa licencia y necesitan un modelo de segmentación empaquetado en ONNX.

## Benchmarks y rendimiento

Los datos publicados por el autor miden fidelidad al float32, velocidad y VRAM sobre una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29 y CUDA, salvo precisiones solo para CPU.

| Precision | Tamano | Ejecuta en | Calidad (fidelidad a float32, coco-seg) | Velocidad | VRAM |
|---|---|---|---|---|---|
| fp16 | 57 MB | GPU, WebGPU | 99,84 % | 21,2 items/s | 481 MB |
| yd-q8mf16 | 30 MB | GPU, CPU, wasm (WebGPU cuando ninguna MatMul está a 8 bits) | 98,87 % | 26,6 items/s | 433 MB |

No se han publicado resultados de benchmarks de precisión de la tarea (mAP, máscaras) ni comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 481 MB con fp16 y 433 MB con yd-q8mf16, medidas sobre una RTX 4070 Ti.
- GPU recomendadas: cualquier GPU compatible con ONNX Runtime y CUDA; las medidas de referencia se tomaron en una RTX 4070 Ti (12 GB).
- Cabe en GPU de consumo: sí, con un consumo de VRAM inferior a 0,5 GB en ambas precisiones, por lo que cabe en tarjetas de gama media y baja.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), con backend CUDA para GPU y CPU o wasm para la variante cuantizada.
- Latencia y throughput estimados: 21,2 items/s con fp16 y 26,6 items/s con yd-q8mf16 sobre la RTX 4070 Ti de referencia; no se publican latencias por item ni datos para otras GPU.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. El propio autor menciona un "sibling clásico" del que se estimaron algunas medidas, pero no se identifica ni se detallan sus especificaciones. Tampoco se ofrecen datos de otros modelos de segmentación (por ejemplo, variantes de la familia YOLO-seg o Mask R-CNN) para establecer una comparación con parámetros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- No hay información sobre sesgos del modelo base ni sobre el conjunto de datos de entrenamiento, por lo que no pueden evaluarse sesgos de dominio o demográficos.
- Riesgo de alucinación no aplica en el sentido de modelos de lenguaje, pero sí existe riesgo de falsos positivos o máscaras imprecisas en segmentación; no se publican métricas de precisión de la tarea para cuantificarlo.
- La fidelidad al float32 es del 99,84 % (fp16) y del 98,87 % (yd-q8mf16); la variante cuantizada introduce una desviación medible respecto a la referencia.
- La licencia AGPL-3.0 impone obligaciones de copyleft para uso en red y distribución; debe revisarse antes de integrar el modelo en productos comerciales cerrados.
- El grafo float32 de referencia no se publica, por lo que no es posible reproducir las medidas de fidelidad ni partir de la referencia completa.
- No se documentan idiomas ni capacidades de texto; el uso está limitado a la tarea de visión para la que fue exportado.
- El repositorio no registra descargas ni likes, y no hay información sobre mantenimiento o soporte del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Younicorn/yolo26l-seg-ONNX
- Modelo base (assets de Ultralytics): https://github.com/ultralytics/assets/releases/latest/download/yolo26l-seg.pt
