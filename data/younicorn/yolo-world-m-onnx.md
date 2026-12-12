# Younicorn/yolo-world-m-ONNX

## Resumen

YOLO-World M ONNX es una exportación a formato ONNX del modelo YOLO-World v2 en su variante mediana (yolov8m-worldv2), publicada por el usuario Younicorn. YOLO-World es un modelo de detección de objetos de vocabulario abierto desarrollado originalmente por el equipo de Ultralytics y Tencent AI Lab, que permite detectar objetos descritos mediante texto libre sin necesidad de reentrenamiento. Este repositorio no contiene pesos entrenados nuevos, sino grafos ONNX optimizados en varias precisiones del modelo original.

El interés de esta publicación radica en la disponibilidad de cuatro precisiones (fp16, int16, q4f16 y q8f16) con pesos externos, listas para cargarse directamente desde cualquier runtime de ONNX Runtime (Python, C++, C#, transformers.js). El autor proporciona métricas de fidelidad respecto al grafo float32 de referencia y mediciones de velocidad y consumo de VRAM sobre una RTX 4070 Ti, lo que facilita la selección de la precisión adecuada según el hardware de destino.

El repositorio ocupa 0,2 GB y está bajo licencia AGPL-3.0, heredada del modelo original de Ultralytics. No se trata de un modelo de lenguaje ni de un transformer generativo, sino de un detector de objetos con capacidad de condicionamiento por texto, por lo que sus casos de uso y benchmarks difieren de los de los LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO-World v2 (detector de objetos de vocabulario abierto basado en YOLOv8m) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | fp16, int16 (A16W8), q4f16, q8f16 |
| Idiomas soportados | no disponible (el condicionamiento por texto depende del vocabulario introducido) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo subyacente es YOLO-World v2 en variante mediana, un detector de objetos de una etapa derivado de la familia YOLOv8. Su particularidad es el vocabulario abierto: en lugar de una cabeza de clasificación fija, el modelo alinea las regiones propuestas con embeddings de texto, de modo que el usuario puede especificar las clases a detectar mediante prompts textuales en tiempo de inferencia. Los grafos publicados en este repositorio son exportaciones ONNX del checkpoint oficial `yolov8m-worldv2.pt`, sin reentrenamiento adicional por parte del autor de la publicación.

El autor no documenta el proceso de entrenamiento original ni la composición del dataset. La información disponible se limita a las precisiones exportadas y a sus métricas de fidelidad y rendimiento. Las variantes que perdieron calidad respecto a la referencia float32 fueron descartadas y no se listan; los grafos float32 de referencia no se publican. Las métricas de calidad se expresan como F1 en coco-val y como acuerdo (agreement) con la salida float32 sobre entradas reales.

## Capacidades

- Detección de objetos de vocabulario abierto: permite definir las clases a detectar mediante texto libre, sin reentrenamiento.
- Detección sobre imágenes en formato estándar de visión por computador, con salida de cajas y puntuaciones.
- Ejecución multiplataforma mediante ONNX Runtime: Python, C++, C#, transformers.js y otros entornos compatibles.
- Despliegue en GPU, WebGPU, NPU y wasm según la precisión elegida.
- Cuantización con pesos externos, lo que reduce el tamaño del grafo principal.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto; no es un modelo de lenguaje.

## Casos de uso

- Detección de objetos con clases personalizadas en pipelines de visión: el modelo permite especificar clases por texto en tiempo de inferencia, útil cuando el catálogo de objetos cambia con frecuencia sin querer reentrenar.
- Despliegue en navegador con WebGPU o wasm: las variantes fp16, q4f16 y q8f16 están pensadas para ejecutarse en entornos web mediante ONNX Runtime, lo que habilita detección en cliente sin backend dedicado.
- Inferencia en dispositivos de borde con NPU: la variante int16 (A16W8) está orientada a NPUs, con un consumo de VRAM medido de 677 MB.
- Procesamiento por lotes en servidores con GPU modesta: las variantes q4f16 y q8f16 alcanzan 42,2 y 42,6 items/s respectivamente en una RTX 4070 Ti, adecuadas para tareas de moderación de contenido o etiquetado automático.
- Integración en aplicaciones .NET o C++: al ser ONNX, se carga directamente desde ONNX Runtime en estos entornos sin dependencias de Python.
- Prototipado rápido de sistemas de vigilancia o análisis de imágenes: la variedad de precisiones permite ajustar el equilibrio entre velocidad y fidelidad según el hardware disponible.

## Benchmarks y rendimiento

Datos publicados por el autor, medidos en una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29 sobre CUDA, salvo las variantes solo CPU:

| Precisión | Tamaño | Ejecuta en | Calidad | Velocidad | VRAM |
|---|---|---|---|---|---|
| fp16 | 57 MB | GPU, WebGPU | detección coco-val: F1 67,48 % · acuerdo con float32: 99,57 % | 38,3 items/s | 457 MB |
| int16 | 29 MB | NPU | detección coco-val: F1 68,10 % · acuerdo con float32: 97,21 % | 3,5 items/s | 677 MB |
| q4f16 | 57 MB | GPU, WebGPU | detección coco-val: F1 67,38 % · acuerdo con float32: 99,41 % | 42,2 items/s | 455 MB |
| q8f16 | 57 MB | GPU, wasm | detección coco-val: F1 67,49 % · acuerdo con float32: 99,63 % | 42,6 items/s | 455 MB |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 455 MB y 677 MB según la precisión, según las mediciones del autor en RTX 4070 Ti.
- GPU recomendadas: cualquier GPU compatible con ONNX Runtime CUDA; el autor midió sobre RTX 4070 Ti (12 GB). No se especifican requisitos para A100 o H100.
- Cabe en GPU de consumo: sí, con un consumo de VRAM inferior a 1 GB en todas las variantes medidas.
- Opciones de despliegue: ONNX Runtime en Python, C++, C#, transformers.js; WebGPU para navegador; wasm; NPU para la variante int16.
- Latencia y throughput: 38,3 items/s (fp16), 42,2 items/s (q4f16), 42,6 items/s (q8f16) y 3,5 items/s (int16) en la RTX 4070 Ti.

## Comparativa con modelos similares

| Modelo | Tipo | Vocabulario | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| YOLO-World M ONNX (este) | Detector de vocabulario abierto | Abierto por texto | AGPL-3.0 | ONNX (fp16, int16, q4f16, q8f16) | Hugging Face |
| YOLOv8m (Ultralytics) | Detector de vocabulario cerrado | Fijo (COCO) | AGPL-3.0 | PyTorch, ONNX, otros | GitHub / Ultralytics |
| Grounding DINO | Detector de vocabulario abierto | Abierto por texto | Apache-2.0 (según variante) | PyTorch | Hugging Face / GitHub |

No se dispone de datos de rendimiento comparativos entre estos modelos en la información proporcionada. La comparativa se limita a características estructurales y de licencia.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no soporta razonamiento ni tool calling; su uso está restringido a detección de objetos en imágenes.
- La licencia AGPL-3.0 impone obligaciones de copyleft fuerte; el uso comercial en servicios en red requiere revisión legal y, en su caso, liberar el código derivado.
- El autor no documenta sesgos del modelo original; al ser un derivado de YOLO-World v2, hereda los sesgos del dataset de entrenamiento de Ultralytics, no detallado aquí.
- Riesgo de falsos positivos y negativos en clases poco representadas o prompts ambiguos, inherente a los detectores de vocabulario abierto.
- Las métricas de calidad se limitan a coco-val y a la fidelidad respecto a float32; no hay evaluación en dominios específicos.
- La variante int16 presenta una fidelidad menor (97,21 %) y una velocidad muy inferior (3,5 items/s), por lo que no es adecuada para tiempo real.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria independiente.
- No se publican los grafos float32 de referencia, lo que limita la reproducibilidad de las métricas de fidelidad.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/yolo-world-m-ONNX
- Checkpoint original: https://github.com/ultralytics/assets/releases/latest/download/yolov8m-worldv2.pt
- Repositorio de Ultralytics: https://github.com/ultralytics/ultralytics
- ONNX Runtime: https://onnxruntime.ai/
