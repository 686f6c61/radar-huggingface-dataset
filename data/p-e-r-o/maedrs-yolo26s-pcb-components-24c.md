# P-E-R-O/maedrs-yolo26s-pcb-components-24c

## Resumen

MAEDRS Model 2 es un detector de objetos basado en la arquitectura YOLO26s (familia Ultralytics) con 9.966.440 parámetros, entrenado específicamente para localizar y clasificar 24 categorías de componentes electrónicos en placas PCB de montaje superficial (SMD) densamente pobladas y módulos de sobremesa. Lo desarrolla el autor P-E-R-O como parte de una suite de visión dual denominada MAEDRS, junto a un modelo hermano orientado a detección de defectos.

El problema que resuelve es la inspección automática de componentes (AOI) en placas, una tarea donde los modelos genéricos de detección rinden mal por la alta densidad de objetos pequeños, el solapamiento y la similitud visual entre clases. El modelo se distribuye con exports en ONNX (FP32 e INT8) y NCNN FP16, lo que permite ejecución en GPU y en dispositivos ARM de borde, además de una demo cliente-side en el navegador con ONNX local.

Es relevante ahora porque cubre un nicho industrial muy concreto con licencia Apache 2.0, pesos abiertos, umbrales por clase calibrados y métricas publicadas sobre un holdout de 645 imágenes no vistas. El checkpoint seleccionado es `stage1_musgd_40ep`, elegido frente al de la etapa 2 (AdamW, 12 épocas) mediante comparación directa sin ponderación sobre el conjunto de validación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | YOLO26s (Ultralytics), detector de una etapa |
| Parámetros totales | 9.966.440 (~9,97 M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantización | FP32, FP16 (NCNN ARM), INT8 (ONNX) |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | Apache 2.0 |
| Formato de pesos | `best.pt` (19,43 MB), `best_640.onnx` (36,42 MB), `best_800.onnx` (36,51 MB), NCNN FP16 640 |
| Clases | 24 categorías de componentes PCB |
| Resolución de entrada | 640x640 y 800x800 |
| Tamaño del repositorio | 0,1 GB |
| Librería | Ultralytics |
| Pipeline | object-detection |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura YOLO26s de Ultralytics, un detector de una etapa con backbone y cuello convolucionales y cabeza de predicción densa, con 9.966.440 parámetros. No es un transformer ni un modelo híbrido: es una CNN de detección optimizada para latencia en borde, y se exporta a ONNX y NCNN para despliegue fuera de PyTorch.

El entrenamiento se realizó sobre el dataset `P-E-R-O/unified-pcb-components-24c`, con 9.497 entradas de manifiesto equilibradas y un sobremuestreo 3x de las clases raras. El checkpoint final proviene de una etapa 1 con optimizador MuSGD durante 40 épocas, seleccionado frente a una etapa 2 con AdamW de 12 épocas mediante comparación directa sin ponderar en validación. Se incluye un archivo `thresholds.json` con umbrales por clase óptimos en F1, limitados al rango [0,15, 0,60]. No se indica en la información disponible el número total de tokens, la composición detallada del dataset ni si hubo etapas de RLHF o DPO, que además no aplican a este tipo de modelo.

## Capacidades

- Detección de objetos en imágenes de PCB con 24 clases: `resistor`, `capacitor`, `electrolytic_capacitor`, `ic`, `diode`, `transistor`, `inductor`, `led`, `connector`, `switch_button`, `oscillator`, `potentiometer`, `fuse`, `relay`, `buzzer`, `display`, `battery`, `heatsink`, `mcu_dev_board`, `power_driver_module`, `comm_rf_module`, `sensor_module`, `actuator_motor` y `prototyping_input`.
- Localización con cajas delimitadoras a dos resoluciones de entrada (640 y 800 píxeles).
- Umbrales de confianza por clase calibrados para F1, lo que permite ajustar precisión y recall por categoría.
- Exportación a ONNX FP32 e INT8 y a NCNN FP16 para ejecución en CPU, GPU y dispositivos ARM de borde.
- Inferencia cliente-side en navegador mediante ONNX, sin subida de imágenes.
- No dispone de generación de texto, razonamiento, tool calling, soporte de agentes ni capacidades multilingües: es exclusivamente un modelo de visión por computador.

## Casos de uso

- Inspección automática de ensamblaje (AOI) en línea de producción: el modelo localiza y clasifica componentes SMD en imágenes de placas a 640 u 800 píxeles, con 0,8363 de mAP@0,50 a 800 píxeles, suficiente para verificar presencia y posición de componentes en la cadena de montaje.
- Control de calidad en laboratorio de prototipos: sobre módulos de sobremesa y placas de desarrollo, detecta clases como `mcu_dev_board`, `sensor_module` o `comm_rf_module` con F1 superior a 0,95 en el holdout, útil para inventariar y validar prototipos.
- Gestión de inventario de componentes electrónicos: a partir de fotografías de bandejas o placas, el detector cuenta resistencias, condensadores, conectores y LEDs, apoyándose en los umbrales por clase para reducir falsos positivos en clases abundantes.
- Asistente de documentación técnica: integrado en una herramienta que fotografíe una placa y genere un listado de componentes detectados, el modelo sirve para producir borradores de BOM o diagramas de localización.
- Detección en dispositivos de borde sin conexión: los exports NCNN FP16 e INT8 ONNX permiten ejecutar la inferencia en placas ARM o equipos industriales sin GPU, con latencias compatibles con inspección en tiempo casi real.
- Demo interactivo en navegador para formación y validación: la demo cliente-side con ONNX local permite probar el modelo con webcam o imagen subida sin enviar datos a un servidor, adecuada para formación de operarios o pruebas de concepto.
- Monitorización de líneas de reciclaje o desmontaje: el modelo puede clasificar componentes en placas recuperadas para separar módulos reutilizables (`power_driver_module`, `mcu_dev_board`) del resto.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el holdout de 645 imágenes no vistas del dataset `P-E-R-O/unified-pcb-components-24c`, evaluados en NVIDIA L4 (`verified: false` en el model-index):

| Resolución | Precision | Recall | F1 armónica | mAP@0,50 | mAP@0,50:0,95 | Velocidad |
|---|---:|---:|---:|---:|---:|---:|
| 800x800 (`best_800.onnx`) | 0,8115 | 0,8179 | 0,8147 | 0,8363 | 0,5704 | 48,65 ms/img |
| 640x640 (`best_640.onnx`) | 0,8331 | 0,7977 | 0,8150 | 0,8460 | 0,5729 | 43,17 ms/img |

Desglose por clase a 800 píxeles (selección de las clases con más cajas en test):

| Clase | Cajas test | Precision | Recall | F1 | mAP@0,50 | mAP@0,50:0,95 | Conf. óptima |
|---|---:|---:|---:|---:|---:|---:|---:|
| `resistor` | 4.381 | 0,812 | 0,653 | 0,724 | 0,769 | 0,399 | 0,418 |
| `capacitor` | 4.172 | 0,796 | 0,648 | 0,715 | 0,760 | 0,418 | 0,402 |
| `electrolytic_capacitor` | 780 | 0,876 | 0,832 | 0,854 | 0,910 | 0,623 | 0,401 |
| `ic` | 2.091 | 0,925 | 0,901 | 0,913 | 0,946 | 0,693 | 0,444 |
| `diode` | 531 | 0,751 | 0,493 | 0,595 | 0,603 | 0,331 | 0,418 |
| `transistor` | 408 | 0,641 | 0,670 | 0,655 | 0,642 | 0,354 | 0,465 |
| `inductor` | 235 | 0,653 | 0,570 | 0,609 | 0,621 | 0,422 | 0,567 |
| `connector` | 463 | 0,764 | 0,732 | 0,748 | 0,774 | 0,548 | 0,501 |
| `sensor_module` | 115 | 0,953 | 0,957 | 0,955 | 0,963 | 0,660 | 0,539 |
| `mcu_dev_board` | 36 | 0,988 | 1,000 | 0,994 | 1,000 | 0,793 | 0,600 |

Las clases `relay`, `buzzer` y `heatsink` no tienen cajas en el conjunto de test (marcadas como `train-only` en la model card), y clases como `oscillator` (3 cajas), `fuse` (1 caja) o `actuator_motor` (5 cajas) tienen soporte estadístico muy bajo.

## Requisitos de hardware

- El checkpoint `best.pt` ocupa 19,43 MB y los ONNX 36,4-36,5 MB; la VRAM necesaria para inferencia es reducida y no se especifica cifra exacta en la información disponible.
- En GPU, el autor midió 48,65 ms/img a 800 píxeles y 43,17 ms/img a 640 píxeles sobre una NVIDIA L4, lo que equivale a unos 20-23 imágenes por segundo por unidad.
- Cabe en GPU de consumo como RTX 4090 o RTX 3090 con holgura; también en GPUs de datacenter (A100, H100, L4) y en iGPU o CPU mediante los exports ONNX.
- Para borde, los exports NCNN FP16 están pensados para ARM, y el ONNX INT8 reduce aún más el coste de inferencia en CPU.
- Opciones de despliegue: Ultralytics (PyTorch), ONNX Runtime (FP32/INT8), NCNN y navegador mediante ONNX; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de este tipo.
- La latencia y el throughput exactos en hardware distinto de L4 no están disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Resolución | mAP@0,50 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MAEDRS Model 2 (YOLO26s, 24 clases) | 9,97 M | 640 / 800 | 0,8460 / 0,8363 | Apache 2.0 | Hugging Face, ONNX y NCNN |
| MAEDRS Model 1 (YOLO26n, defectos, 16 clases) | no disponible | no disponible | no disponible | no disponible | Hugging Face (`P-E-R-O/maedrs-model1-yolo26n-pcb-defects-16c`) |
| Detector YOLO26s genérico (COCO) | ~9,97 M | 640 | no disponible para PCB | AGPL/Ultralytics | Ultralytics |
| Modelos de detección de componentes PCB de terceros | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa con YOLO26s genérico no es significativa en mAP porque las clases y el dataset son distintos; el valor diferencial del modelo es su entrenamiento específico sobre 24 clases de PCB. No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Los resultados de benchmark están declarados por el autor y figuran como no verificados (`verified: false`) en el model-index.
- Las clases `resistor` y `capacitor` concentran la mayoría de las cajas de test y presentan recall moderado (0,653 y 0,648), con mAP@0,50:0,95 de 0,399 y 0,418; en placas muy densas pueden aparecer omisiones.
- Clases como `diode` (recall 0,493), `inductor` (0,570) o `transistor` (0,670) tienen rendimiento inferior y conviene revisar sus umbrales antes de producción.
- Las clases `relay`, `buzzer` y `heatsink` no tienen ejemplos en el conjunto de test, y `oscillator`, `fuse`, `potentiometer` y `actuator_motor` tienen entre 1 y 12 cajas, por lo que sus métricas no son robustas.
- La detección se ha evaluado a 640 y 800 píxeles; el rendimiento en otras resoluciones no está documentado.
- Riesgo de alucinación en el sentido de falsos positivos en texturas complejas o componentes parcialmente ocluidos; los umbrales por clase están limitados a [0,15, 0,60], lo que acota el margen de ajuste.
- La licencia Apache 2.0 permite uso comercial, pero la Librería Ultralytics puede tener sus propias condiciones; conviene revisar los términos de Ultralytics antes de desplegar en producto.
- El modelo no es multilingüe ni genera texto: no debe usarse como asistente conversacional ni para tareas fuera de la detección de componentes.
- No se indica si el modelo se ha entrenado con datos con sesgos geográficos o de fabricante concretos; la generalización a placas de fabricantes no presentes en el dataset es una incógnita.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/P-E-R-O/maedrs-yolo26s-pcb-components-24c
- Dataset: https://huggingface.co/datasets/P-E-R-O/unified-pcb-components-24c
- Modelo hermano (defectos): https://huggingface.co/P-E-R-O/maedrs-model1-yolo26n-pcb-defects-16c
- Demo interactiva (MAEDRS Vision Workbench): https://huggingface.co/spaces/P-E-R-O/maedrs-pcb-inspector
- Archivos del repositorio (ONNX INT8/FP32): https://huggingface.co/P-E-R-O/maedrs-yolo26s-pcb-components-24c/tree/main
- NCNN FP16 para ARM: https://huggingface.co/P-E-R-O/maedrs-yolo26s-pcb-components-24c/tree/main/ncnn_fp16_640
- Ultralytics: https://github.com/ultralytics/ultralytics
