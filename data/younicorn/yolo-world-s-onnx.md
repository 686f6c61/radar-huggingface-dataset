# Younicorn/yolo-world-s-ONNX

## Resumen

Younicorn/yolo-world-s-ONNX es un paquete de grafos ONNX derivados del modelo YOLO-World v2 en su variante small (yolov8s-worldv2), un detector de objetos de código abierto con capacidad de detección guiada por texto (open-vocabulary). El repositorio no entrena un modelo nuevo, sino que exporta y cuantiza los pesos originales de Ultralytics a múltiples precisiones (fp32, fp16 e int16 con activaciones int16 y pesos int8) para su uso directo en cualquier runtime compatible con ONNX.

El interés del paquete reside en que reúne todas las precisiones en un único repositorio con nombres homogéneos (`onnx/{componente}_{precision}.onnx`), lo que facilita el despliegue en entornos muy distintos: GPU con CUDA, CPU, WebGPU/WASM en navegador o NPU. El modelo base YOLO-World v2 permite detectar objetos a partir de descripciones textuales sin reentrenamiento, algo relevante para aplicaciones de visión por computador que necesitan flexibilidad en las clases detectadas.

El repositorio ocupa 0,1 GB, tiene 113 descargas y 0 likes en el momento de la consulta, y se publicó bajo licencia AGPL-3.0, heredada del modelo original de Ultralytics.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO-World v2 small (yolov8s-worldv2), detector de objetos open-vocabulary basado en YOLOv8 |
| Parametros totales | No disponible (no se indica el recuento en la informacion proporcionada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | fp32, fp16, int16 (activaciones int16, pesos int8, A16W8) |
| Idiomas soportados | No disponible (modelo de vision; las etiquetas de texto dependen del codificador de texto del modelo base) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo subyacente es YOLO-World v2 en variante small (yolov8s-worldv2), un detector de objetos de una etapa basado en la arquitectura YOLOv8 de Ultralytics, extendido con un mecanismo de detección guiada por texto que permite especificar clases mediante descripciones en lenguaje natural en lugar de depender exclusivamente de un conjunto fijo de categorías. El repositorio no documenta el proceso de entrenamiento del modelo base (número de tokens, composición del dataset ni si hubo etapas de ajuste con RLHF/DPO, que no aplican a un detector), por lo que esos datos se consideran no disponibles en la información proporcionada.

La innovación técnica del paquete es la exportación a ONNX con pesos externos y la cuantización a int16 (activaciones int16 y pesos int8, esquema A16W8), que reduce el tamaño del grafo a 13 MB frente a los 52 MB del grafo fp32 y los 26 MB del fp16. Según la model card, las variantes que perdían calidad o no aportaban ganancias fueron eliminadas. El grafo fp32 se publica como referencia de la que se derivan las demás precisiones.

## Capacidades

- Detección de objetos en imágenes mediante grafos ONNX ejecutables en ONNX Runtime (Python, C++, C#, transformers.js).
- Detección open-vocabulary heredada de YOLO-World v2: permite especificar clases mediante texto, aunque el repositorio no detalla el flujo de codificación de etiquetas.
- Ejecución en múltiples backends: GPU con CUDA, CPU, WebGPU y WASM en navegador, y NPU/WebNN en el caso de int16.
- Compatibilidad con onnxruntime-web 1.30 o posterior para WebGPU y WASM; la model card advierte que la importación simple de `onnxruntime-web` mantiene el proveedor WebGPU antiguo, donde algunos grafos fp16 producen salidas incorrectas.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo, al no ser un modelo de lenguaje.

## Casos de uso

- Detección de objetos en navegador: los grafos fp16 e int16 pueden cargarse con onnxruntime-web (WebGPU o WASM) para aplicaciones web que necesitan detectar objetos en el cliente sin enviar imágenes a un servidor, con un tamaño de 13-26 MB por grafo.
- Despliegue en dispositivos con NPU: la precisión int16 (A16W8) está pensada para NPU, CPU, WebNN y WASM, lo que permite integrar el detector en dispositivos de borde con aceleración de red neuronal.
- Procesamiento por lotes en servidor con GPU: el grafo fp32 alcanza 45,5 imágenes/s en una RTX 4070 Ti según la model card, adecuado para pipelines de análisis de vídeo o moderación de contenido en tiempo casi real.
- Sistemas de visión con clases flexibles: al derivar de YOLO-World v2, el detector puede adaptarse a categorías descritas por texto, útil en inventario, vigilancia o análisis de escenas donde las clases cambian con frecuencia.
- Integración en aplicaciones de escritorio o móviles en C++/C#: al ser ONNX con pesos externos, cualquier programa con ONNX Runtime puede cargar los grafos sin dependencias de Python.
- Prototipado y comparación de precisiones: el repositorio incluye fp32, fp16 e int16 con métricas de fidelidad (similitud coseno y acuerdo con coco-val), lo que facilita elegir el compromiso entre tamaño, velocidad y calidad antes de pasar a producción.

## Benchmarks y rendimiento

Los datos publicados en la model card se midieron en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29. La calidad se expresa como f1 en coco-val para fp32 y fp16, y como acuerdo con el grafo fp32 para int16.

| Precision | Tamano | Ejecucion | Calidad | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp32 | 52 MB | GPU, CPU, WebGPU, WASM | detection coco-val: f1 64,75 % | 45,5 imagenes/s (GPU) | 403 MB |
| fp16 | 26 MB | GPU, CPU, WebGPU, WASM | detection coco-val: f1 63,07 %; acuerdo con fp32: 99,53 % | 36,8 imagenes/s (GPU) | 307 MB |
| int16 | 13 MB | NPU, CPU, WebNN, WASM | detection coco-val: f1 64,57 %; acuerdo con fp32: 96,18 % | No medida en sus condiciones | No medida en sus condiciones |

La model card aclara que la memoria corresponde al proceso en carga ligera; un lote mayor o el pool de memoria por defecto de ONNX Runtime consumen más. Las celdas vacías de velocidad y memoria para int16 indican que no se midieron en las condiciones de esa precisión.

## Requisitos de hardware

- VRAM estimada: 403 MB de memoria de proceso con fp32 en carga ligera, 307 MB con fp16; int16 no tiene medición publicada. Un lote mayor o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- GPU recomendadas: la model card reporta mediciones en una RTX 4070 Ti (12 GB); no se especifican otras GPU.
- Cabe en GPU de consumo: sí, con 307-403 MB de memoria de proceso en carga ligera, cualquier GPU de consumo moderna es suficiente; la propia medición se hizo en una RTX 4070 Ti.
- Opciones de despliegue: ONNX Runtime en Python, C++, C# y transformers.js; onnxruntime-web 1.30 o posterior para WebGPU y WASM; WebNN para int16 en NPU.
- Latencia y throughput: 45,5 imágenes/s con fp32 y 36,8 imágenes/s con fp16 en GPU (RTX 4070 Ti, ONNX Runtime 1.29); no hay datos de latencia ni de throughput para int16.

## Comparativa con modelos similares

No se han publicado en la información disponible comparativas con otros modelos; los únicos datos de referencia son las tres precisiones del propio repositorio (fp32, fp16 e int16) y sus métricas de calidad y velocidad. Como alternativas de la misma categoría podrían considerarse otras exportaciones ONNX de detectores YOLO, pero no se dispone de datos de esas alternativas en la información proporcionada, por lo que la comparativa se indica como no disponible.

## Limitaciones y advertencias

- Licencia AGPL-3.0 heredada de yolov8s-worldv2 de Ultralytics: impone obligaciones de copyleft sobre el software que incorpore el modelo, lo que puede ser restrictivo para uso comercial propietario; conviene revisar las condiciones antes de integrarlo en productos cerrados.
- La model card advierte que la importación simple de `onnxruntime-web` mantiene un proveedor WebGPU antiguo en el que algunos grafos fp16 dan salidas incorrectas; es necesario importar `onnxruntime-web/webgpu` (1.30 o posterior) para WebGPU.
- La precisión int16 tiene un acuerdo del 96,18 % con el grafo fp32, inferior al 99,53 % de fp16; puede no ser adecuada si se requiere máxima fidelidad.
- No se documentan sesgos, límites de idioma ni riesgos de alucinación, al no ser un modelo de lenguaje; no obstante, como detector open-vocabulary, la calidad de detección depende de las etiquetas de texto empleadas.
- No se publican datos de entrenamiento, composición del dataset ni parámetros totales, lo que limita la evaluación independiente del modelo base.
- Las mediciones de velocidad y memoria se hicieron con ONNX Runtime 1.29 en un hardware concreto (RTX 4070 Ti e i7-8700K); el rendimiento en otros entornos puede diferir.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Younicorn/yolo-world-s-ONNX
- Pesos originales de Ultralytics (yolov8s-worldv2): https://github.com/ultralytics/assets/releases/latest/download/yolov8s-worldv2.pt
