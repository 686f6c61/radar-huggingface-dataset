# Renesas/YOLOv5-L-ONNX

## Resumen

YOLOv5-L-ONNX es la exportación a formato ONNX del detector de objetos YOLOv5-L (versión 6.1, con SyncBN y la receta de entrenamiento "fast") publicada por Renesas para su plataforma R-Car X5H. No es un modelo nuevo: es un artefacto de despliegue derivado del checkpoint de OpenMMLab/MMYOLO `yolov5_l_v61_syncbn_fast_8xb16_300e_coco`, entrenado sobre COCO, que Renesas empaqueta para ejecutarse sobre su NPU NPX6 mediante el runtime propietario MWMX.

El interés del repositorio no está en la arquitectura (un detector one-stage clásico de la familia YOLO, con 46,5 millones de parámetros) sino en el flujo de compilación: el ONNX se entrega en FP32 y la toolchain de Renesas lo convierte automáticamente a INT8 en tiempo de compilación, sin un paso de cuantización separado. El autor publica una latencia medida en hardware real de 4,722 ms por inferencia sobre un slice de 12 núcleos de la NPU a 850 MHz.

Es relevante para quien desarrolle percepción embebida sobre silicio Renesas R-Car X5H: ofrece un punto de partida ya validado en hardware-in-the-loop, aunque con caveats importantes (sin métricas de precisión publicadas, sin resultados para el slice de 1 núcleo y sin idiomas aplicables al tratarse de visión).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | YOLOv5-L v6.1 (detector one-stage, backbone CSPDarknet + PANet), SyncBN, receta "fast" |
| Parámetros totales | 46,5 M |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantización | FP32 en el artefacto ONNX; INT8 en ejecución mediante auto-cast de la toolchain MWMX |
| Idiomas soportados | no aplica (detección de objetos) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`fp32/yolov5_l-v61_syncbn_fast_8xb16-300e_coco.onnx`) |
| Resolución de entrada | 640 × 640 (inferida del nombre del checkpoint, no confirmada por el autor) |
| Dataset de entrenamiento | COCO (inferido del nombre del checkpoint) |
| Target de ejecución | NPU NPX6-48K en Renesas R-Car X5H |
| Runtime | Renesas MWMX (Middleware MX) |
| Tamaño del repo | 0,2 GB |

## Arquitectura y entrenamiento

La arquitectura es la de YOLOv5-L en su revisión 6.1: un detector de una sola etapa con backbone CSPDarknet, cuello PANet y cabezas de predicción ancladas, configurado con SyncBN y la receta de entrenamiento rápida de MMYOLO. El checkpoint de origen corresponde a la configuración `yolov5_l_v61_syncbn_fast_8xb16_300e_coco`, es decir, 8 GPUs por nodo, batch de 16 por GPU y 300 épocas sobre COCO. Renesas no detalla la composición del dataset ni si hubo fases de ajuste adicionales; toda la información sobre entrenamiento procede del nombre del checkpoint.

La innovación relevante no es algorítmica sino de despliegue. El modelo se publica únicamente como ONNX FP32 y la toolchain MWMX realiza la conversión a INT8 en tiempo de compilación, de modo que no se distribuye un fichero INT8 separado ni se documenta el esquema de calibración. La ejecución se realiza sobre la NPU NPX6-48K del SoC R-Car X5H, con un pipeline de CI de hardware-in-the-loop ("APM80") que mide latencia sobre silicio físico. No se mencionan técnicas como decodificación especulativa, atención lineal ni mecanismos equivalentes, que no aplican a este tipo de modelo.

## Capacidades

- Detección de objetos en imágenes: salida de cajas delimitadoras con clase y puntuación de confianza sobre las 80 categorías de COCO.
- Inferencia en resolución 640 × 640, resolución típica de entrenamiento de YOLOv5 sobre COCO.
- Ejecución acelerada en NPU: el modelo está compilado para el NPX6-48K de R-Car X5H mediante MWMX, con precisión de ejecución INT8.
- Despliegue en sistemas embebidos y automoción: el target es un SoC Renesas R-Car, familia orientada a aplicaciones de vehículo.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente perceptivo.
- No tiene capacidades multilingües ni de generación de texto.
- No se documentan capacidades de segmentación, pose, seguimiento (tracking) ni detección abierta de vocabulario.

## Casos de uso

- Percepción en ADAS y automoción embebida: el modelo se ejecuta sobre la NPU del R-Car X5H con 4,722 ms de latencia en el slice de 12 núcleos, lo que permite integrarlo en bucles de percepción de baja latencia dentro de la propia ECU sin GPU dedicada.
- Detección de peatones y vehículos en cámaras de vigilancia urbana: las 80 clases de COCO cubren personas, vehículos, señales y semáforos, suficientes para un primer despliegue de analítica de vídeo en dispositivos de borde con SoC Renesas.
- Inspección visual en línea de fabricación: al ejecutarse en NPU de bajo consumo, puede montarse en cámaras industriales conectadas a un R-Car X5H para detectar defectos o presencia de piezas con clases personalizadas tras un ajuste fino del checkpoint base.
- Robótica móvil y AGVs: detección de obstáculos y personas a bordo del robot, aprovechando la latencia de milisegundos y la integración con el runtime MWMX del propio SoC.
- Prototipado rápido sobre hardware Renesas: sirve como referencia validada para medir el rendimiento de la NPX6 antes de invertir en el entrenamiento de un detector propio, ya que el flujo ONNX → MWMX → INT8 está documentado y probado en CI.
- Análisis de vídeo en el borde con restricciones térmicas: la ejecución INT8 en NPU reduce el consumo frente a una GPU, lo que encaja en despliegues sin ventilación activa o alimentados por batería.
- Base para ajuste fino con clases propias: al derivar de un checkpoint MMYOLO estándar y publicarse en ONNX, puede reentrenarse con la toolchain de Ultralytics/MMYOLO y reexportarse al mismo pipeline de compilación.

## Benchmarks y rendimiento

El autor publica únicamente latencia medida en hardware real. No hay métricas de precisión (mAP) disponibles.

| Runtime | Precisión | Dispositivo | Latencia (ms) | Tipo |
|---|---|---|---|---|
| MWMX Runtime | INT8 (auto) | X5H · 1× NPU · 12 núcleos · 850 MHz | 4,722 | Medido (HIL) |

Configuración del benchmark: una NPU, batch size 1, entrada 3 × 640 × 640 (inferida). El slice de 1 núcleo de IA no compiló en el pipeline de CI de origen, por lo que solo existe el resultado de 12 núcleos; el autor confirma que el fallo de compilación del slice de 1 núcleo persistía en la ejecución del 16 de septiembre de 2026. La precisión (accuracy) figura como TBD, no medida ni publicada.

No se han publicado resultados de benchmarks estándar (COCO mAP, MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware obligatorio: placa Renesas R-Car X5H con NPU NPX6-48K. El modelo no está pensado para ejecutarse en GPU de propósito general.
- Runtime obligatorio: Renesas MWMX (Middleware MX); el ONNX FP32 se compila con la toolchain MWMX y se ejecuta en INT8 sobre la NPU.
- VRAM: no aplica; el modelo consume memoria del SoC y de la NPU, no memoria de GPU. El repositorio ocupa 0,2 GB.
- GPU recomendadas: no aplica para el flujo documentado. Para inferencia ONNX convencional fuera de Renesas sería necesario validar el grafo con otro runtime, algo que el autor no documenta.
- ¿Cabe en GPU de consumo? No es el caso de uso; no hay datos publicados de ejecución en RTX 4090 u otras GPU de consumo.
- Opciones de despliegue: exclusivamente MWMX sobre NPX6. No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de objetos.
- Latencia: 4,722 ms por inferencia con batch 1 en el slice de 12 núcleos a 850 MHz. No se publica throughput agregado ni latencia del slice de 1 núcleo.
- Descarga: `hf download Renesas/YOLOv5-L-ONNX --repo-type=model --include "fp32/*"`.

## Comparativa con modelos similares

| Modelo | Parámetros | Entrada | Target | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Renesas/YOLOv5-L-ONNX | 46,5 M | 640 × 640 | NPU NPX6 en R-Car X5H | Apache 2.0 | Hugging Face, solo ONNX FP32 |
| Ultralytics/YOLOv5 (L) | ~46,5 M | 640 × 640 | GPU/CPU genéricas | GPL-3.0 / licencia comercial Ultralytics | Repo Ultralytics, pesos PyTorch |
| YOLOv8-L (Ultralytics) | ~43,7 M | 640 × 640 | GPU/CPU/NPU genéricas | AGPL-3.0 / licencia comercial | Repo Ultralytics, múltiples formatos |
| YOLOv11-L (Ultralytics) | ~25,3 M | 640 × 640 | GPU/CPU/NPU genéricas | AGPL-3.0 / licencia comercial | Repo Ultralytics, múltiples formatos |

La comparación es estructural: el artefacto de Renesas es el mismo YOLOv5-L que el de Ultralytics, pero empaquetado para un runtime y un silicio concretos y con licencia Apache 2.0, más permisiva que las licencias AGPL/GPL de las versiones recientes de Ultralytics. No hay datos de mAP publicados para el artefacto de Renesas, por lo que no es posible comparar precisión con las alternativas.

## Limitaciones y advertencias

- No se han publicado métricas de precisión (mAP) para este artefacto; no puede asumirse que el rendimiento sea idéntico al del checkpoint original tras la conversión automática a INT8.
- El resultado de latencia solo existe para el slice de 12 núcleos; el slice de 1 núcleo no compila, lo que limita el uso en configuraciones de bajo consumo o particionado fino.
- La resolución de entrada (640 × 640) y el dataset (COCO) se infieren del nombre del checkpoint, no están confirmados explícitamente por el autor.
- Dependencia total del ecosistema Renesas: requiere placa R-Car X5H y runtime MWMX; no hay ruta documentada para ejecutarlo en GPU, CPU o NPU de otros fabricantes.
- El esquema de calibración INT8 no se documenta; la pérdida de precisión por cuantización es desconocida y debe validarse en el dominio de aplicación.
- Riesgo de sesgo heredado de COCO: las 80 clases y su distribución reflejan el dataset original, con cobertura limitada de contextos no occidentales y de categorías fuera de esas 80 clases.
- Riesgo de falsos positivos y negativos en condiciones de baja iluminación, oclusión u objetos pequeños, típico de detectores one-stage sin etapas de refinamiento.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Ultralytics/YOLOv5 tiene su propia licencia (GPL-3.0 o comercial); conviene revisar la cadena de licencias antes de un despliegue en producto.
- Sin garantías de soporte: el repositorio tiene cero descargas y cero likes en el momento de la consulta, y la model card está incompleta en la sección de precisión.
- No aplica a tareas de texto, razonamiento, código ni agentes; no debe evaluarse con benchmarks de LLM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Renesas/YOLOv5-L-ONNX
- Modelo base: https://huggingface.co/Ultralytics/YOLOv5
- Configuración MMYOLO de referencia: https://github.com/open-mmlab/mmyolo/blob/main/configs/yolov5/metafile.yml
- Renesas Electronics (sitio corporativo): https://www.renesas.com/en
- Renesas Electronics (Wikipedia): https://en.wikipedia.org/wiki/Renesas_Electronics
- Renesas Electronics (Wikipedia en francés): https://fr.wikipedia.org/wiki/Renesas_Electronics
- Productos Renesas: https://www.renesas.com/en/products
- Empleo en Renesas: https://jobs.renesas.com/
