# Younicorn/yolo-world-x-ONNX

## Resumen

YOLO-World-X ONNX es una exportación a formato ONNX del modelo de detección de objetos de código abierto YOLO-World v2 en su variante extra-large (yolov8x-worldv2), publicada por el usuario Younicorn. El modelo original, desarrollado por Ultralytics y el equipo de YOLO-World, combina un detector YOLOv8 con capacidades de vocabulario abierto (open-vocabulary), lo que permite detectar objetos descritos mediante texto y no solo las clases fijas de COCO. Esta ficha cubre la conversión a ONNX, que reempaqueta los pesos en tres precisiones (fp32, fp16 e int16) para su despliegue en entornos de inferencia diversos.

La relevancia de esta publicación radica en que ofrece todos los grafos en un único repositorio con pesos externos, listos para cargarse desde cualquier runtime compatible con ONNX (Python, C++, C#, transformers.js, onnxruntime-web). Incluye métricas de fidelidad y rendimiento medidas en una RTX 4070 Ti con ONNX Runtime 1.29, lo que facilita la evaluación previa al despliegue. El repositorio ocupa 0,5 GB y la licencia es AGPL-3.0, heredada del modelo original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | YOLOv8x con extensión open-vocabulary (YOLO-World v2) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantización | fp32, fp16, int16 (activaciones int16, pesos int8, A16W8) |
| Idiomas soportados | no disponible (el vocabulario abierto depende del encoder de texto usado, no especificado) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (*.onnx_data) |

## Arquitectura y entrenamiento

El modelo subyacente es YOLOv8x-worldv2, un detector de objetos de una etapa basado en la arquitectura YOLOv8 en su escala extra-large, extendido con mecanismos de vocabulario abierto que permiten condicionar la detección a descripciones textuales. La conversión a ONNX mantiene la topología del grafo original y separa los pesos en ficheros externos. Se publican tres precisiones: fp32 (292 MB), fp16 (146 MB) e int16 (74 MB, con activaciones int16 y pesos int8). Según la model card, las variantes que perdían calidad o no aportaban ganancias fueron eliminadas.

No se dispone de información sobre el número de parámetros, el dataset de entrenamiento, el número de tokens ni si se aplicaron técnicas de RLHF o DPO, ya que la model card se centra exclusivamente en la exportación ONNX y sus métricas de fidelidad y rendimiento.

## Capacidades

- Detección de objetos en imágenes con vocabulario abierto: permite especificar clases mediante texto en lugar de limitarse a las clases fijas de COCO.
- Inferencia en múltiples precisiones (fp32, fp16, int16) con distintos compromisos de tamaño, velocidad y fidelidad.
- Ejecución en GPU (CUDA), CPU, NPU, WebGPU y WASM mediante ONNX Runtime.
- Compatibilidad con onnxruntime-web 1.30 o superior para despliegue en navegador.
- Carga directa desde Python, C++, C#, transformers.js y otros lenguajes con bindings de ONNX Runtime.
- No se documentan capacidades de generación de texto, razonamiento, tool calling, agentes ni multilingüismo, al tratarse de un modelo de visión.

## Casos de uso

- Detección de objetos en aplicaciones de navegador: los grafos fp16 e int16 pueden ejecutarse con WebGPU o WASM mediante onnxruntime-web 1.30+, permitiendo detección en cliente sin backend.
- Sistemas de videovigilancia y análisis de imágenes en producción: la variante fp16 ofrece 33,5 imágenes/s en GPU con una fidelidad del 99,51 % respecto al grafo fp32, adecuada para pipelines de tiempo real.
- Despliegue en dispositivos con NPU: la variante int16 (A16W8) está pensada para NPU, CPU, WebNN y WASM, con 74 MB de tamaño y fidelidad del 97,41 %.
- Integración en aplicaciones de escritorio en C# o C++: los grafos ONNX con pesos externos se cargan directamente desde cualquier runtime compatible, sin dependencias de Python.
- Detección con vocabulario abierto en flujos personalizados: al ser YOLO-World, permite adaptar las clases detectadas a dominios específicos mediante descripciones textuales.
- Prototipado y benchmarking en investigación: la publicación de las tres precisiones con métricas de fidelidad y rendimiento facilita comparar el impacto de la cuantización en un caso real.

## Benchmarks y rendimiento

Datos medidos en una NVIDIA RTX 4070 Ti (12 GB) e Intel i7-8700K con ONNX Runtime 1.29, según la model card:

| Precisión | Tamaño | Ejecución | Calidad | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp32 | 292 MB | GPU, CPU, WebGPU, WASM | COCO-val F1 67,87 % | 31,8 img/s (GPU) | 791 MB |
| fp16 | 146 MB | GPU, CPU, WebGPU, WASM | COCO-val F1 67,85 %; acuerdo con fp32 99,51 % | 33,5 img/s (GPU) | 505 MB |
| int16 | 74 MB | NPU, CPU, WebNN, WASM | COCO-val F1 68,20 %; acuerdo con fp32 97,41 % | no medido | no medido |

La fidelidad se define como la similitud coseno de las salidas respecto al grafo fp32 sobre entradas reales. La memoria indicada corresponde al proceso en carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen más.

## Requisitos de hardware

- VRAM estimada: 791 MB en fp32, 505 MB en fp16 en carga ligera (RTX 4070 Ti, 12 GB); int16 no medido.
- GPU recomendadas: cualquier GPU con soporte CUDA para fp32/fp16; NPU para int16; WebGPU o WASM para navegador.
- Cabe en GPU de consumo: sí, con menos de 1 GB de memoria en carga ligera, por lo que funciona en tarjetas de gama media y baja.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), onnxruntime-web 1.30+ (WebGPU/WASM), transformers.js, WebNN.
- Latencia y throughput: 31,8 img/s en fp32 y 33,5 img/s en fp16 sobre RTX 4070 Ti con ONNX Runtime 1.29; int16 sin medir.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLO-World-X ONNX (este) | no disponible | no aplica | COCO-val F1 67,87 % (fp32) | AGPL-3.0 | Hugging Face, ONNX |
| YOLOv8x-worldv2 (original) | no disponible | no aplica | no disponible en esta ficha | AGPL-3.0 | Ultralytics assets (.pt) |
| Otros detectores ONNX de vocabulario cerrado | no disponible | no aplica | no disponible | variable | Hugging Face |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas; la model card solo referencia el modelo original del que deriva la conversión.

## Limitaciones y advertencias

- Licencia AGPL-3.0: impone obligaciones de copyleft fuerte; el uso comercial en productos distribuidos o servicios en red requiere evaluar el cumplimiento legal.
- La model card no documenta sesgos, tasas de alucinación ni limitaciones de idioma del vocabulario abierto.
- Las métricas de velocidad y memoria se midieron en un único hardware (RTX 4070 Ti, i7-8700K); el rendimiento en otras plataformas puede diferir.
- La variante int16 no tiene mediciones de velocidad ni memoria publicadas.
- En navegador, el proveedor WebGPU antiguo de onnxruntime-web puede producir salidas incorrectas con algunos grafos fp16; se requiere onnxruntime-web 1.30 o superior importando `onnxruntime-web/webgpu`.
- El repositorio tiene pocas descargas (80) y ningún like, por lo que no hay validación comunitaria extensa.
- No se especifica el encoder de texto ni el vocabulario soportado para la detección open-vocabulary.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/yolo-world-x-ONNX
- Modelo original (Ultralytics assets): https://github.com/ultralytics/assets/releases/latest/download/yolov8x-worldv2.pt
- ONNX Runtime: https://onnxruntime.ai/
- onnxruntime-web: https://www.npmjs.com/package/onnxruntime-web
