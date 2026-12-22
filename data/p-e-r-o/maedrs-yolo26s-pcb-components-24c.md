# P-E-R-O/maedrs-yolo26s-pcb-components-24c

## Resumen

MAEDRS Model 2 es un detector de objetos basado en YOLO26s (Ultralytics) especializado en la localizacion y clasificacion de 24 categorias de componentes electronicos en placas PCB de montaje superficial (SMD) y modulos de sobremesa. Lo desarrolla el usuario P-E-R-O como parte de la suite de vision dual MAEDRS, que incluye un modelo hermano para deteccion de defectos en PCB. El modelo resuelve la necesidad de inventariar automaticamente componentes electronicos en imagenes de placas, una tarea habitual en inspeccion visual automatizada (AOI), control de calidad y digitalizacion de inventarios de electronica.

Con 9.966.440 parametros, el modelo se distribuye en formato PyTorch (`best.pt`) y ONNX exportado a dos resoluciones (640 y 800 px), lo que facilita su despliegue en entornos de produccion con ONNX Runtime. La relevancia actual radica en que combina un backbone YOLO de ultima generacion con un dataset equilibrado de 9.497 entradas y sobremuestreo 3x de clases raras, y publica umbrales de confianza optimos por clase (`thresholds.json`) para maximizar el F1 en inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26s (Ultralytics), detector de objetos de una etapa |
| Parametros totales | 9.966.440 (aproximadamente 9,97 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | No disponible (se distribuyen pesos PyTorch y ONNX en precision original) |
| Idiomas soportados | No aplica (deteccion de objetos; etiquetas de clase en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | `best.pt` (PyTorch, 19,43 MB), `best_640.onnx` (36,42 MB), `best_800.onnx` (36,51 MB) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO26s de Ultralytics, un detector de objetos de una etapa con backbone convolucional y cabeza de deteccion multi-escala. Se entreno sobre el dataset `P-E-R-O/unified-pcb-components-24c`, que contiene 9.497 entradas de manifiesto equilibradas con sobremuestreo 3x de las clases raras. El checkpoint final seleccionado es `stage1_musgd_40ep`, elegido frente al checkpoint de la etapa 2 (AdamW, 12 epocas) mediante una comparacion directa no ponderada sobre el conjunto de validacion. El modelo predice 24 clases que cubren pasivos SMD, circuitos integrados, conectores, modulos de potencia, RF y sensores, y placas de desarrollo con MCU.

Como innovacion practica, el repositorio incluye `thresholds.json` con umbrales de confianza optimos por clase (calculados para maximizar F1 y acotados al rango [0,15, 0,60]), lo que permite filtrar las detecciones por clase en lugar de aplicar un umbral global. El modelo se exporta a ONNX a 640 y 800 px para inferencia acelerada sin dependencia de PyTorch.

## Capacidades

- Deteccion de objetos en imagenes de PCB con 24 clases de componentes electronicos (resistencias, condensadores, electroliticos, ICs, diodos, transistores, inductores, LEDs, conectores, pulsadores, osciladores, potenciometros, fusibles, reles, zumbadores, displays, baterias, disipadores, placas de desarrollo MCU, modulos de potencia, modulos de comunicacion/RF, modulos de sensores, actuadores/motores y entradas de prototipado).
- Localizacion con cajas delimitadoras y puntuacion de confianza por deteccion.
- Inferencia a dos resoluciones (640x640 y 800x800) con pesos ONNX dedicados.
- Umbrales de confianza optimos por clase para maximizar F1.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente de vision por computador.
- No dispone de modo thinking, vision generativa, audio ni generacion de texto.

## Casos de uso

- Inspeccion visual automatizada (AOI) en linea de produccion: el modelo detecta y clasifica componentes en imagenes de PCB capturadas por camaras industriales, con 48,65 ms/imagen a 800 px en una NVIDIA L4, lo que permite integrarlo en pipelines de inspeccion en tiempo casi real.
- Inventario y digitalizacion de placas: a partir de fotografias de placas densamente pobladas, el modelo genera un listado de componentes con sus cajas delimitadoras, util para documentar hardware legacy o auditar BOMs.
- Control de calidad y verificacion de montaje: comparando las detecciones del modelo con la BOM esperada se pueden detectar componentes ausentes o mal colocados, apoyandose en las clases de mayor precision como `ic` (precision 0,925) y `sensor_module` (0,953).
- Clasificacion de modulos de sobremesa: las clases de modulos (`mcu_dev_board`, `power_driver_module`, `comm_rf_module`, `sensor_module`) alcanzan F1 superiores a 0,95, lo que permite catalogar automaticamente kits de prototipado y modulos de desarrollo.
- Analisis de imagenes en entornos con recursos limitados: la exportacion ONNX a 640 px (43,17 ms/imagen en L4) y el tamano reducido del modelo (9,97 M de parametros) permiten desplegarlo en GPUs de consumo o en edge devices con ONNX Runtime.
- Asistencia a tecnicos de reparacion: el modelo puede prelocalizar componentes en una placa fotografiada para guiar la identificacion manual, usando los umbrales por clase para reducir falsos positivos en clases frecuentes como `resistor` y `capacitor`.
- Investigacion en vision industrial: sirve como linea base reproducible (licencia Apache 2.0, dataset publico) para experimentos de deteccion de componentes electronicos y comparacion de arquitecturas YOLO.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el conjunto de test holdout de 645 imagenes de `unified-pcb-components-24c`, medidos en una NVIDIA L4:

| Resolucion | Precision | Recall | F1 armonico | mAP@0.50 | mAP@0.50:0.95 | Velocidad de inferencia |
|---|---:|---:|---:|---:|---:|---:|
| 800x800 (`best_800.onnx`) | 0,8115 | 0,8179 | 0,8147 | 0,8363 | 0,5704 | 48,65 ms/imagen |
| 640x640 (`best_640.onnx`) | 0,8331 | 0,7977 | 0,8150 | 0,8460 | 0,5729 | 43,17 ms/imagen |

Desglose por clase a 800 px (extracto de las clases con mas cajas de test):

| Clase | Cajas de test | Precision | Recall | F1 | mAP@0.50 | mAP@0.50:0.95 | Conf. optima |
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
| `display` | 25 | 0,970 | 1,000 | 0,985 | 1,000 | 0,707 | 0,600 |
| `battery` | 20 | 0,936 | 1,000 | 0,967 | 1,000 | 0,705 | 0,600 |
| `power_driver_module` | 14 | 0,971 | 1,000 | 0,985 | 1,000 | 0,838 | 0,600 |
| `comm_rf_module` | 14 | 0,980 | 1,000 | 0,990 | 1,000 | 0,755 | 0,600 |

Las clases `relay` (13), `buzzer` (14) y `heatsink` (17) tuvieron 0 cajas en el holdout de test (solo presentes en entrenamiento) y usan un umbral por defecto de 0,25. No se han publicado resultados de benchmarks en la informacion disponible para comparar con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 9,97 M de parametros y pesos ONNX de aproximadamente 36,5 MB, el modelo cabe holgadamente en GPUs de consumo (menos de 1 GB de VRAM en inferencia en precision FP32, estimacion orientativa).
- GPU recomendadas: el autor reporta mediciones en NVIDIA L4 (48,65 ms/imagen a 800 px, 43,17 ms/imagen a 640 px). Al ser un modelo pequeno, es adecuado para GPUs como RTX 3060, RTX 4090, T4, L4, A100 o H100, aunque no se han publicado cifras para estas.
- Cabe en GPU de consumo: si, por el tamano reducido del modelo y los pesos ONNX (36,5 MB).
- Opciones de despliegue: Ultralytics (PyTorch `best.pt`), ONNX Runtime (`best_640.onnx`, `best_800.onnx`), y cualquier runtime compatible con ONNX. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de vision.
- Latencia y throughput estimados: 48,65 ms/imagen (800 px) y 43,17 ms/imagen (640 px) en NVIDIA L4, segun el autor.

## Comparativa con modelos similares

No se han publicado comparativas con modelos similares en la informacion disponible. Como referencia interna de la misma suite MAEDRS, el modelo hermano `P-E-R-O/maedrs-model1-yolo26n-pcb-defects-16c` (YOLO26n, 16 clases) se orienta a deteccion de defectos en PCB en lugar de identificacion de componentes, por lo que no es directamente comparable en tarea.

## Limitaciones y advertencias

- Clases sin cajas en el holdout de test: `relay`, `buzzer` y `heatsink` no tienen ejemplos en el conjunto de test (solo en entrenamiento), por lo que su rendimiento real no esta validado y deben probarse en imagenes propias antes de confiar en ellas en produccion.
- Clases con recall bajo: `diode` (0,493) y `inductor` (0,570) presentan recalls bajos, y `oscillator` tiene solo 3 cajas de test con precision 0,161; estos resultados deben interpretarse con cautela.
- Riesgo de falsos positivos y negativos en clases frecuentes: `resistor` y `capacitor` tienen F1 de 0,724 y 0,715 respectivamente, con mAP@0.50:0.95 por debajo de 0,42, lo que indica dificultad para localizaciones precisas en placas densas.
- Dependencia de umbrales por clase: el rendimiento optimo requiere aplicar `thresholds.json`; usar un umbral global puede degradar el F1.
- Sesgos conocidos: no se documentan sesgos especificos, pero el dataset esta limitado a las 24 clases y a las condiciones de captura del dataset `unified-pcb-components-24c`, por lo que la generalizacion a otras placas, iluminaciones o camaras no esta garantizada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo depende de Ultralytics YOLO26, cuya licencia y condiciones de uso deben verificarse por separado.
- Caveat para produccion: el autor no ha verificado los resultados de benchmarks (`verified: false` en el model-index) y el modelo tiene 0 descargas y 1 like en Hugging Face, lo que sugiere una validacion comunitaria muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/P-E-R-O/maedrs-yolo26s-pcb-components-24c
- Dataset: https://huggingface.co/datasets/P-E-R-O/unified-pcb-components-24c
- Modelo hermano (defectos PCB): https://huggingface.co/P-E-R-O/maedrs-model1-yolo26n-pcb-defects-16c
- Repositorio de Ultralytics (framework): https://github.com/ultralytics/ultralytics
