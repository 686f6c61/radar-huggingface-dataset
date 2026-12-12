# Younicorn/yolo-world-x-ONNX

## Resumen

YOLO-World-X ONNX es una conversión a formato ONNX del modelo YOLO-World v2 en su variante extra-large (`yolov8x-worldv2.pt`), publicada por el usuario Younicorn en Hugging Face. Se trata de un detector de objetos de código abierto con capacidad de vocabulario abierto (open-vocabulary detection): el modelo puede detectar categorías descritas mediante texto en lugar de limitarse a un conjunto fijo de clases predefinidas. Esta conversión no entrena un modelo nuevo, sino que exporta los pesos originales de Ultralytics a grafos ONNX en varias precisiones para facilitar su despliegue en distintos entornos de ejecución.

El repositorio empaqueta tres precisiones en un único lugar (`fp32`, `fp16` e `int16`), con los pesos externos adjuntos en ficheros `*.onnx_data`. Esto permite cargar los grafos directamente desde cualquier programa compatible con ONNX Runtime (Python, C++, C#, transformers.js, WebGPU, etc.) sin necesidad de reconvertir el modelo original. Es relevante para desarrolladores que necesitan integrar detección de objetos en pipelines heterogéneos, desde servidores con GPU hasta navegadores o NPUs.

La ficha se basa exclusivamente en la información disponible en la model card y los metadatos del repositorio. No hay información sobre el proceso de entrenamiento original, el dataset de preentrenamiento ni benchmarks estándar de detección más allá de las métricas de fidelidad y F1 reportadas por el autor para las precisiones cuantizadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de objetos YOLO-World v2 (variante extra-large, `yolov8x-worldv2`), exportado a ONNX |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | `fp32` (referencia), `fp16`, `int16` (activaciones int16, pesos int8, A16W8) |
| Idiomas soportados | No disponible (modelo de visión; el vocabulario abierto depende del texto de las clases) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo subyacente es YOLO-World v2 en su variante extra-large (`yolov8x-worldv2.pt`), un detector de objetos de una etapa basado en la familia YOLOv8 con capacidad de vocabulario abierto. La arquitectura combina un backbone de extracción de características con un módulo de alineación texto-visión que permite detectar categorías especificadas mediante prompts de texto en tiempo de inferencia, en lugar de estar limitado a un conjunto cerrado de clases. Esta conversión concreta no aporta información sobre el proceso de entrenamiento original: no se detallan el número de tokens, la composición del dataset, ni si hubo etapas de alineación con texto o ajuste fino adicional.

La innovación de esta publicación es puramente de despliegue: el autor exporta el grafo a ONNX en tres precisiones y elimina las variantes que perdían calidad respecto a `fp32`, publicando únicamente las que mantienen fidelidad aceptable. El grafo `fp32` se publica como referencia y los demás se construyen a partir de él. Las métricas de calidad se miden como similitud coseno de las salidas frente al grafo `fp32` sobre entradas reales, además de F1 en `coco-val` y acuerdo en `coco-val-agreement` para las precisiones cuantizadas.

## Capacidades

- Detección de objetos con vocabulario abierto: permite especificar las clases a detectar mediante texto, sin reentrenamiento.
- Detección de objetos genérica sobre imágenes, con métricas reportadas en `coco-val`.
- Ejecución multiplataforma vía ONNX Runtime: Python, C++, C#, transformers.js y WebGPU.
- Soporte de precisión `fp16` para GPU y WebGPU, con VRAM reducida (557 MB medidos).
- Soporte de precisión `int16` (A16W8) orientada a NPUs.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni multilingüismo, al tratarse de un modelo de visión.

## Casos de uso

- Detección de objetos en aplicaciones de escritorio o web: los grafos ONNX se cargan directamente desde programas C#, C++ o transformers.js, lo que permite integrar detección en frontends o aplicaciones nativas sin depender del ecosistema Python de Ultralytics.
- Despliegue en navegador con WebGPU: la precisión `fp16` está pensada para ejecutarse en WebGPU, lo que habilita detección de objetos en el cliente sin enviar imágenes a un servidor.
- Procesamiento en NPUs: la precisión `int16` (A16W8) está orientada a NPUs, adecuada para dispositivos de borde con aceleradores de inferencia dedicados.
- Sistemas de vigilancia o análisis de imágenes con clases personalizadas: al ser un modelo de vocabulario abierto, se pueden definir las categorías de interés por texto según el caso de uso (por ejemplo, tipos concretos de vehículos o equipamiento) sin reentrenar.
- Pipelines de visión en producción con requisitos de latencia: la precisión `fp16` reporta 39,3 items/s en una RTX 4070 Ti con 557 MB de VRAM, lo que permite procesar flujos de vídeo o lotes de imágenes en GPUs de gama media.
- Integración en aplicaciones de análisis de imágenes por lotes: el tamaño reducido de los grafos (146 MB en `fp16`, 74 MB en `int16`) facilita el empaquetado y la distribución junto con la aplicación.
- Prototipado rápido en entornos sin GPU: el grafo `fp32` (292 MB) puede ejecutarse en CPU, lo que sirve para validar la integración antes de pasar a precisiones aceleradas.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card, medidos en una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29 y CUDA, salvo las precisiones solo para CPU:

| Precision | Tamano | Ejecuta en | Calidad | Velocidad | VRAM |
|---|---|---|---|---|---|
| `fp32` | 292 MB | CPU, GPU, WebGPU | referencia | No disponible | No disponible |
| `fp16` | 146 MB | GPU, WebGPU | detection coco-val: F1 67,85 % · detection coco-val-agreement: acuerdo 99,51 % | 39,3 items/s | 557 MB |
| `int16` | 74 MB | NPU | detection coco-val: F1 68,20 % · detection coco-val-agreement: acuerdo 97,41 % | No disponible | No disponible |

No se han publicado resultados de benchmarks estándar adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, dado que se trata de un modelo de visión y no de lenguaje.

## Requisitos de hardware

- VRAM estimada: 557 MB medidos para `fp16` en una RTX 4070 Ti; el resto de precisiones no reportan VRAM medida.
- GPU recomendadas: el autor reporta mediciones en una NVIDIA RTX 4070 Ti (12 GB); `fp16` es compatible con GPU y WebGPU en general.
- Cabe en GPU de consumo: sí, `fp16` ocupa 557 MB de VRAM, por lo que cabe holgadamente en cualquier GPU de consumo moderna.
- Opciones de despliegue: ONNX Runtime en Python, C++, C#, transformers.js y WebGPU; el grafo `fp32` puede ejecutarse en CPU.
- Latencia y throughput: 39,3 items/s para `fp16` en RTX 4070 Ti; no se reportan cifras para `fp32` ni `int16`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLO-World-X ONNX (este) | No disponible | No aplica | F1 67,85 % en coco-val (`fp16`) | AGPL-3.0 | Hugging Face, ONNX |
| `yolov8x-worldv2.pt` (original Ultralytics) | No disponible | No aplica | No disponible en esta ficha | AGPL-3.0 | Repositorio de assets de Ultralytics |
| Otras conversiones ONNX de YOLO-World | No disponible | No aplica | No disponible | Depende del autor | No disponible |

No se dispone de datos de benchmarks de modelos alternativos en la información proporcionada para establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Licencia AGPL-3.0: el uso comercial requiere cumplir las obligaciones de copyleft de la AGPL, lo que puede condicionar el despliegue en productos propietarios o servicios en red.
- Modelo de visión: no soporta generación de texto, razonamiento ni tool calling; cualquier expectativa en ese sentido es incorrecta.
- Riesgo de alucinación en detección: como todo detector, puede producir falsos positivos y falsos negativos; las métricas reportadas (F1 67,85 % en `fp16`) indican un margen de error significativo en `coco-val`.
- La precisión `int16` reporta un acuerdo del 97,41 % con `fp32`, inferior al 99,51 % de `fp16`; puede degradar la calidad en casos límite.
- No se documentan sesgos conocidos, composición del dataset de entrenamiento ni limitaciones idiomáticas del vocabulario abierto.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo día; no hay evidencia de uso en producción ni validación comunitaria.
- No se especifican los parámetros totales del modelo ni el número de clases del vocabulario abierto.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/yolo-world-x-ONNX
- Pesos originales: https://github.com/ultralytics/assets/releases/latest/download/yolov8x-worldv2.pt
- Repositorio de assets de Ultralytics: https://github.com/ultralytics/assets/releases
