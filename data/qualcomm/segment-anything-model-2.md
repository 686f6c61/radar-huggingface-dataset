# qualcomm/Segment-Anything-Model-2

## Resumen

Segment-Anything-Model-2 (SAM 2) es el modelo de segmentación de imagen y vídeo desarrollado por Meta, sucesor del Segment Anything Model original. Se trata de un modelo unificado y "promptable" que permite segmentar objetos en imágenes y vídeos mediante indicaciones (puntos, cajas o máscaras), con capacidad de generalización zero-shot y procesamiento en tiempo real. La versión publicada en este repositorio por Qualcomm no es el modelo original de Meta, sino una exportación optimizada del checkpoint `sam2.1_hiera_t` (la variante "tiny") para su despliegue en dispositivos con aceleración NPU de Qualcomm (Snapdragon y Dragonwing).

El repositorio contiene artefactos pre-exportados en formatos ONNX, QNN_DLC y TFLite, con cuantización w8a8 y precisión float, listos para ejecutarse en el Qualcomm AI Hub Workbench. El modelo se divide en encoder (33,5 M de parámetros, 128 MB en float) y decoder (6,22 M de parámetros, 23,7 MB en float), con una resolución de entrada de 720p (720x1280).

Es relevante para desarrolladores que necesiten desplegar segmentación de objetos en dispositivos móviles, embebidos o de borde con hardware Qualcomm, ya que ofrece latencias de inferencia del decoder de entre 1,2 y 14 ms según el chipset, ejecutándose en NPU. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SAM 2 (encoder jerárquico + decoder de máscaras, promptable) |
| Parametros totales | 39,72 M (33,5 M encoder + 6,22 M decoder) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada 720x1280) |
| Tipos de cuantizacion | w8a8, float |
| Idiomas soportados | no disponible (modelo de segmentación visual) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX, QNN_DLC, TFLite (exportados); checkpoint original sam2.1_hiera_t |
| Checkpoint base | sam2.1_hiera_t |
| Resolucion de entrada | 720p (720x1280) |
| Tamano del repo | 2,1 GB |

## Arquitectura y entrenamiento

SAM 2 es un modelo unificado de segmentación para imagen y vídeo. La arquitectura combina un encoder de imagen (jerárquico, tipo Hiera) que extrae características multiescala, y un decoder ligero que, a partir de indicaciones (prompts) como puntos, cajas o máscaras, genera las máscaras de segmentación. El diseño "promptable" permite interactuar con el modelo en tiempo real y generalizar a objetos no vistos durante el entrenamiento (zero-shot). La variante exportada aquí corresponde al checkpoint `sam2.1_hiera_t` (tiny), que prioriza eficiencia para despliegue en dispositivos.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF/DPO (no aplicables típicamente a modelos de segmentación). La innovación principal de SAM 2 frente a SAM es su extensión a vídeo con memoria temporal, aunque esta exportación concreta está orientada a segmentación de imagen en dispositivos Qualcomm. Los artefactos han sido compilados y perfilados con Qualcomm AI Hub Workbench (QAIRT 2.51).

## Capacidades

- Segmentación de objetos en imágenes mediante indicaciones (puntos, cajas, máscaras).
- Segmentación zero-shot de objetos no vistos durante el entrenamiento.
- Modelo promptable e interactivo, apto para flujos de anotación asistida.
- Ejecución en NPU de chipsets Qualcomm (Snapdragon y Dragonwing) con latencias de milisegundos.
- Exportación a múltiples runtimes: ONNX, QNN_DLC y TFLite.
- Soporte de cuantización w8a8 para reducir huella de memoria y acelerar inferencia.
- Capacidad de reexportación con pesos personalizados (fine-tuning) y formas de entrada a medida mediante la librería Qualcomm AI Hub Models.
- No dispone de generación de texto, tool calling ni razonamiento multi-paso (no es un modelo de lenguaje).

## Casos de uso

- Segmentación interactiva en apps móviles: el usuario toca un objeto en la pantalla y el modelo genera la máscara en tiempo real; la latencia del decoder (1,2-4,4 ms en chipsets Snapdragon recientes) permite una experiencia fluida.
- Edición fotográfica en dispositivo: recorte y sustitución de fondos sin enviar imágenes a la nube, gracias a la ejecución local en NPU y a la licencia Apache 2.0.
- Visión por computador en robótica de borde: segmentación de objetos para navegación o manipulación en plataformas con Qualcomm Dragonwing (QCS6490, IQ-8275, etc.), con latencias de 3-10 ms.
- Anotación asistida de datasets: uso del modelo promptable para pregenerar máscaras que luego revisa un anotador humano, acelerando el etiquetado.
- Realidad aumentada: separación de primer plano y fondo en tiempo real para efectos de vídeo en dispositivos móviles con Snapdragon 8 Gen 1 o superior.
- Automatización industrial en cámaras inteligentes: detección y segmentación de piezas en líneas de producción sobre hardware embebido Qualcomm, con memoria pico contenida (del orden de decenas a pocos cientos de MB).
- Análisis de imágenes médicas o satelitales en el borde: segmentación local sin conexión, útil en entornos con requisitos de privacidad o conectividad limitada.

## Benchmarks y rendimiento

La model card proporciona tiempos de inferencia del decoder por chipset y runtime. Se muestran los valores más representativos (todos en NPU):

| Chipset | Runtime | Precision | Tiempo inferencia (ms) | Memoria pico (MB) |
|---|---|---|---|---|
| Snapdragon 8 Elite Extreme Gen 6 | ONNX | w8a8 | 1,224 | 1-145 |
| Snapdragon 8 Elite Gen 5 For Galaxy | ONNX | w8a8 | 1,512 | 1-152 |
| Snapdragon 8 Elite For Galaxy | ONNX | w8a8 | 1,646 | 0-119 |
| Snapdragon 8 Gen 3 | ONNX | w8a8 | 1,902 | 4-147 |
| Snapdragon 8 Gen 1 | ONNX | w8a8 | 3,577 | 4-144 |
| Snapdragon X Elite | ONNX | w8a8 | 3,214 | 9-9 |
| Dragonwing QCS6490 | ONNX | w8a8 | 10,223 | 6-14 |
| Dragonwing Q-6690 | ONNX | w8a8 | 13,932 | 4-234 |
| Snapdragon 8 Elite Gen 5 For Galaxy | QNN_DLC | float | 2,638 | 0-203 |
| Snapdragon 8 Gen 1 | QNN_DLC | float | 8,665 | 0-210 |

No se han publicado resultados de benchmarks de calidad de segmentación (mIoU, J&F, etc.) en la información disponible. Los datos anteriores corresponden únicamente a latencia y memoria.

## Requisitos de hardware

- VRAM/memoria: el encoder ocupa 128 MB en float y el decoder 23,7 MB; con cuantización w8a8 la huella se reduce aproximadamente a la mitad. La memoria pico reportada oscila entre pocos MB y ~236 MB según chipset y runtime.
- GPU recomendadas: el modelo está optimizado para NPU de Qualcomm (Snapdragon 8 Elite, 8 Gen 3, 8 Gen 1, X Elite, X2 Elite; Dragonwing QCS6490, IQ-8275, IQ-9075, Q-6690, Q-7790, Q-8750, entre otros). No se proporcionan requisitos para GPU NVIDIA/AMD.
- Consumer GPU: no se documenta despliegue en GPU de consumo; el objetivo es hardware Qualcomm.
- Opciones de despliegue: Qualcomm AI Hub Workbench, ONNX Runtime (1.30.0), QAIRT 2.51, QNN_DLC y TFLite. La librería Qualcomm AI Hub Models permite reexportar con configuraciones propias.
- Latencia y throughput: decoder entre 1,2 y 14 ms según chipset; el encoder no tiene tiempos reportados en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| SAM 2 (esta exportación, tiny) | 39,72 M | 720x1280 | Apache 2.0 | Hugging Face (Qualcomm) |
| SAM 2 original (Meta, variantes base/large) | no disponible en la información | imagen/vídeo | Apache 2.0 | GitHub facebookresearch/sam2 |
| SAM original (Meta) | no disponible en la información | imagen | Apache 2.0 | Repositorio Meta |

No se dispone en la información proporcionada de datos de rendimiento comparativo (calidad de segmentación) frente a otros modelos de segmentación como Mask2Former o YOLO-seg. La comparativa se limita a la disponibilidad y licencia.

## Limitaciones y advertencias

- Esta exportación está optimizada exclusivamente para hardware Qualcomm; no es un paquete genérico para GPU o CPU de propósito general.
- La variante exportada es la "tiny" (`sam2.1_hiera_t`), con menor calidad de segmentación que las variantes base o large de SAM 2.
- No se proporcionan métricas de calidad (mIoU, J&F) en la información disponible; no se puede evaluar la precisión real sin pruebas propias.
- La resolución de entrada está fijada a 720p (720x1280); otras resoluciones requieren reexportación.
- Aunque SAM 2 soporta vídeo, esta exportación se presenta bajo la etiqueta de segmentación de imagen; el soporte de vídeo no está documentado en los artefactos.
- Riesgo de segmentación imprecisa en objetos pequeños, oclusiones o dominios muy distintos al dataset de entrenamiento (no detallado).
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del checkpoint original de Meta y de los artefactos de Qualcomm.
- El modelo no procesa texto ni lenguaje natural; no debe confundirse con un modelo multimodal generativo.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/Segment-Anything-Model-2
- Qualcomm AI Hub (modelo SAM 2): https://aihub.qualcomm.com/models/sam2
- Repositorio Qualcomm AI Hub Models (SAM 2): https://github.com/qualcomm/ai-hub-models/blob/v0.68.0/src/qai_hub_models/models/sam2
- Implementación original de SAM 2 (Meta): https://github.com/facebookresearch/sam2
- Paper SAM 2 (arXiv:2408.00714): https://arxiv.org/abs/2408.00714
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Web de Qualcomm: https://www.qualcomm.com/
