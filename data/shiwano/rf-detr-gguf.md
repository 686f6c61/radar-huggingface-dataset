# shiwano/rf-detr-gguf

## Resumen

`shiwano/rf-detr-gguf` es una conversión al formato GGUF del detector de objetos RF-DETR Nano de Roboflow, publicada por el usuario shiwano. El artefacto principal, `rf-detr-nano-f16.gguf` (52,0 MiB), empaqueta el modelo original de 26.863.278 parámetros entrenado sobre COCO a resolución de entrada de 384 × 384 píxeles, listo para ejecutarse con el runtime `imaging.cpp` (derivado de ggml/GGUF) mediante una única línea de comandos.

La relevancia de esta ficha radica en que permite ejecutar un detector DETR moderno (transformer end-to-end con 300 queries de detección) en entornos ligeros sin dependencias de PyTorch, gracias a la cuantización en F16 de las proyecciones de atención y de las capas lineales y convolucionales. No se ha realizado entrenamiento adicional: es una cuantización pura del checkpoint `Roboflow/rf-detr-nano` (revisión `9f201577d9415f0378084748d27e68586e6b3600`).

El modelo está pensado para desarrolladores que necesitan detección de objetos en CPU o GPU de gama baja con un footprint de disco de unos 52 MiB y salida estructurada en JSON.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR (transformer detector end-to-end, 300 queries) |
| Parametros totales | 26.863.278 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 384 × 384 px) |
| Tipos de cuantizacion | F16 (pesos lineales y convolucionales en F16; biases, normalizaciones y embeddings en F32) |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (generado con `scripts/convert/rf_detr.py` de imaging.cpp) |

## Arquitectura y entrenamiento

RF-DETR Nano es un detector de objetos basado en transformer (familia DETR) que predice cajas y clases de forma end-to-end mediante 300 queries aprendidas, sin necesidad de post-procesado NMS. El modelo original de Roboflow fue entrenado sobre el dataset COCO a una resolución de entrada de 384 × 384 píxeles. Esta conversión conserva el grupo de inferencia y las 300 queries, reempaqueta las proyecciones de atención y convierte a F16 las capas lineales y convolucionales, manteniendo en F32 los sesgos, los parámetros de normalización y los embeddings.

No se realizó ningún entrenamiento adicional durante la conversión. La implementación de referencia es Hugging Face Transformers 5.9.0 (módulo `rf_detr`), y el código fuente original de RF-DETR está disponible en el repositorio de Roboflow bajo licencia Apache-2.0. El convertidor usado es `scripts/convert/rf_detr.py` del repositorio `shiwano/imaging.cpp`.

## Capacidades

- Detección de objetos sobre imágenes con las 80 clases de COCO.
- Salida estructurada en `detections.json`: lista de cajas delimitadoras, identificadores de clase COCO y puntuaciones de confianza.
- Coordenadas en píxeles de la imagen original, con bordes derecho e inferior exclusivos.
- Umbral de confianza configurable por línea de comandos (`--score-threshold`).
- Ejecución mediante `imaging-cli` con el runtime `imaging.cpp`, sin dependencias de PyTorch.
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, capacidades de agente ni soporte multilingüe, al ser un modelo exclusivamente de visión.

## Casos de uso

- Detección de objetos en lotes de imágenes desde línea de comandos: el comando `imaging-cli -m rf-detr-nano-f16.gguf -i input.png -o output/detect --score-threshold 0.5` procesa una imagen y genera `detections.json`, adecuado para pipelines de análisis offline con salida estructurada.
- Integración en aplicaciones de escritorio o edge: con 52 MiB de pesos y runtime C/C++ (imaging.cpp), puede embeberse en herramientas nativas sin arrastrar un stack de PyTorch.
- Preprocesado para sistemas de visión: usar las cajas y puntuaciones generadas como entrada para etapas posteriores de recorte, clasificación o conteo de objetos.
- Prototipado rápido de detección en CPU: la cuantización F16 reduce el coste de memoria y permite validar detecciones sobre COCO en máquinas sin GPU dedicada.
- Automatización de inventario o conteo visual: el modelo detecta las clases COCO (persona, vehículo, animales, objetos cotidianos) y devuelve cajas con puntuaciones filtrables por umbral.
- Análisis de imágenes en entornos de CI o servidores sin GPU: al no requerir PyTorch ni CUDA, puede ejecutarse en contenedores ligeros para tareas de verificación visual automatizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas COCO (AP, AP50, AP75) ni comparativas de latencia o throughput para esta conversión GGUF.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el fichero GGUF ocupa 52,0 MiB y los pesos totales son 26,86 M de parámetros, por lo que la huella en memoria es muy reducida (del orden de decenas de MiB más las activaciones de la imagen de 384 × 384).
- GPU recomendadas: no disponible (la model card no especifica requisitos de GPU; el runtime imaging.cpp está orientado a ejecución ligera, incluida CPU).
- Cabe en GPU de consumo: sí, por tamaño (52 MiB de pesos) es compatible con cualquier GPU de consumo; no se han publicado requisitos mínimos específicos.
- Opciones de despliegue: `imaging.cpp` (CLI `imaging-cli`) con soporte de la arquitectura `rf-detr-nano`; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| shiwano/rf-detr-gguf (este) | 26,86 M | 384 × 384 px | GGUF (F16) | Apache-2.0 | Hugging Face, runtime imaging.cpp |
| Roboflow/rf-detr-nano (original) | 26,86 M | 384 × 384 px | safetensors | Apache-2.0 | Hugging Face, Transformers 5.9.0 |
| Otros detectores COCO (p. ej. YOLO, DETR) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento (AP COCO) para establecer una comparativa cuantitativa con alternativas; la única comparación directa posible es con el checkpoint original `Roboflow/rf-detr-nano`, del que esta ficha es una cuantización F16 sin reentrenamiento.

## Limitaciones y advertencias

- Modelo exclusivamente de visión: no procesa texto ni tiene capacidades lingüísticas, de razonamiento o de tool calling.
- Restringido a las 80 clases del dataset COCO; no detecta categorías fuera de ese vocabulario.
- Resolución de entrada fija de 384 × 384 píxeles en el modelo original; objetos muy pequeños o escenas de alta resolución pueden degradar la detección.
- Riesgo de falsos positivos y negativos inherente a un detector de 26,86 M de parámetros; se recomienda ajustar `--score-threshold` según el caso de uso.
- La cuantización F16 de capas lineales y convolucionales puede introducir pequeñas diferencias numéricas respecto al checkpoint original en safetensors; no se han publicado métricas que cuantifiquen esa degradación.
- Requiere una build de `imaging.cpp` que soporte explícitamente la arquitectura `rf-detr-nano`; no es compatible con runtimes GGUF genéricos como llama.cpp.
- Licencia Apache-2.0: permite uso comercial con atribución y conservación del aviso de licencia; el copyright original es de Roboflow (2025).
- No se han publicado datos de sesgo, robustez frente a dominios fuera de COCO ni evaluación multilingüe (no aplica).

## Enlaces

- Hugging Face (este artefacto): https://huggingface.co/shiwano/rf-detr-gguf
- Modelo base: https://huggingface.co/Roboflow/rf-detr-nano
- Configuración del modelo base: https://huggingface.co/Roboflow/rf-detr-nano/blob/9f201577d9415f0378084748d27e68586e6b3600/config.json
- Pesos originales (safetensors): https://huggingface.co/Roboflow/rf-detr-nano/resolve/9f201577d9415f0378084748d27e68586e6b3600/model.safetensors
- Runtime imaging.cpp: https://github.com/shiwano/imaging.cpp
- Guía del modelo en imaging.cpp: https://github.com/shiwano/imaging.cpp/blob/main/docs/models/rf_detr.md
- Código fuente RF-DETR (Roboflow): https://github.com/roboflow/rf-detr/tree/5869d021c392e6beb1717fa2b1b7b38e8fe67d06
- Implementación de referencia en Transformers 5.9.0: https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/rf_detr
