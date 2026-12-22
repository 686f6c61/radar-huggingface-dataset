# P-E-R-O/maedrs-model1-yolo26n-pcb-defects-16c

## Resumen

MAEDRS Model 1 es un detector de objetos YOLO26n (Ultralytics) afinado para localizar 16 clases de defectos en placas de circuito impreso (PCB), cubriendo tanto defectos de placa desnuda como de ensamblaje SMT con soldadura. Lo publica el usuario P-E-R-O (Peter Fayez) como parte de la suite de visión dual MAEDRS, orientada a inspección óptica automatizada (AOI), diagnóstico electrónico y formación en reparación.

El modelo emplea la arquitectura YOLO26n con cabeza end-to-end sin NMS y se entrenó sobre el dataset `P-E-R-O/unified-pcb-defects-16c`, con deduplicación MD5/pHash, particiones aisladas por placa mediante Union-Find y sobremuestreo 4x de clases raras. Se distribuye en PyTorch (`weights/best.pt`) y ONNX (`best.onnx`) bajo licencia Apache 2.0, lo que facilita su integración en pipelines de inspección y su despliegue en CPU o dispositivos edge.

Su relevancia radica en que ofrece un detector ligero y de código abierto con métricas publicadas sobre un holdout no visto de 365 imágenes (mAP@0.50 de 0.8983 y mAP@0.50:0.95 de 0.6196), una alternativa práctica frente a soluciones propietarias de AOI para prototipado y triaje asistido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26n (Ultralytics, cabeza end-to-end sin NMS) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no aplica ventana de texto) |
| Tipos de cuantizacion | no disponible (exportación a ONNX; no se documentan cuantizaciones específicas) |
| Idiomas soportados | no disponible (modelo de detección de objetos, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`weights/best.pt`) y ONNX (`best.onnx`) |
| Clases | 16 (6 de placa desnuda + 10 de SMT/soldadura) |
| Librería | Ultralytics |
| Pipeline | object-detection |
| Confianza global óptima | 0.352 (pico de F1 = 0.87) |

## Arquitectura y entrenamiento

El modelo se basa en YOLO26n de Ultralytics, un detector de objetos de tipo CNN de una sola etapa con cabeza end-to-end que elimina la necesidad de supresión de no-máximos (NMS) en inferencia. La variante "n" (nano) es la más ligera de la familia YOLO26, pensada para despliegue en CPU y dispositivos edge. La salida son cajas delimitadoras con clase y confianza para 16 categorías de defecto.

El afinado se realizó en la etapa `ft16_v2` con 15 épocas sobre el dataset `P-E-R-O/unified-pcb-defects-16c`. El dataset se construyó con deduplicación por MD5 y pHash, particiones aisladas por placa mediante Union-Find (para evitar fuga de datos entre train y test) y sobremuestreo 4x de las clases raras. No se documenta el número total de tokens ni de imágenes de entrenamiento, ni el uso de técnicas como RLHF o DPO (no aplicables a un detector). La innovación técnica destacable es la cabeza end-to-end sin NMS de YOLO26 y el diseño de particiones aisladas por placa para una evaluación más honesta.

## Capacidades

- Detección de objetos en imágenes RGB de PCB con 16 clases de defecto: `open_circuit`, `short_circuit`, `missing_component`, `spur`, `spurious_copper`, `mouse_bite`, `insufficient_solder`, `excess_solder`, `solder_bridge`, `solder_void`, `shifted_component`, `burn`, `physical_damage`, `pinhole`, `oxidation` y `missing_hole`.
- Localización de defectos tanto en placa desnuda (bare-board) como en ensamblaje SMT con soldadura.
- Inferencia end-to-end sin NMS (cabeza YOLO26), lo que simplifica el postprocesado.
- Exportación a ONNX para inferencia en CPU y edge.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un detector de visión, no un modelo de lenguaje).
- No incluye modo de visión generativo, audio ni etiquetas think.

## Casos de uso

- Inspección óptica automatizada (AOI) en línea de producción: el modelo detecta y localiza defectos de soldadura y componentes en imágenes cenitales de PCB, permitiendo clasificar y rechazar placas defectuosas en un pipeline de fabricación.
- Triaje asistido en taller de reparación electrónica: un técnico fotografía la placa y el modelo señala visualmente defectos como `solder_bridge`, `missing_component` o `burn` para priorizar la revisión manual.
- Formación educativa en electrónica: el modelo sirve para enseñar a identificar defectos típicos de PCB con detecciones etiquetadas sobre imágenes reales.
- Prototipado de sistemas de control de calidad: al estar en ONNX y Apache 2.0, se integra en prototipos de inspección con Raspberry Pi o mini-PC sin coste de licencia.
- Diagnóstico de placas desnudas en fabricación: las clases bare-board (`open_circuit`, `short_circuit`, `spur`, `spurious_copper`, `mouse_bite`, `pinhole`, `missing_hole`) permiten revisar la calidad del cobre y taladros antes del montaje.
- Análisis de imágenes en lote para auditoría: procesar carpetas de fotos de PCB para generar informes de defectos y tendencias por clase, aprovechando el umbral de confianza óptimo de 0.352.
- Integración en pipelines de visión con Ultralytics: usar la API de Ultralytics para encadenar detección y reglas de negocio (por ejemplo, rechazar si aparece `short_circuit` con confianza alta).

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el holdout no visto de 365 imágenes del dataset `unified-pcb-defects-16c` (métricas no verificadas):

| Metrica | Valor |
|---|---:|
| Precision | 0.9199 |
| Recall | 0.8476 |
| F1 pico | 0.8700 |
| mAP@0.50 | 0.8983 |
| mAP@0.50:0.95 | 0.6196 |

mAP@0.50 por clase en el holdout:

| ID | Clase | Dominio | mAP@0.50 |
|---:|---|---|---:|
| 0 | `open_circuit` | Bare-Board | 0.990 |
| 1 | `short_circuit` | Bare-Board | 0.988 |
| 2 | `missing_component` | Populated | 0.997 |
| 3 | `spur` | Bare-Board | 0.973 |
| 4 | `spurious_copper` | Bare-Board | 0.993 |
| 5 | `mouse_bite` | Bare-Board | 0.991 |
| 6 | `insufficient_solder` | Populated | 0.999 |
| 7 | `excess_solder` | Populated | 0.689 |
| 8 | `solder_bridge` | Populated | 0.897 |
| 9 | `solder_void` | Populated | 0.575 |
| 10 | `shifted_component` | Populated | 0.835 |
| 11 | `burn` | Populated | 0.929 |
| 12 | `physical_damage` | Populated | 0.842 |
| 13 | `pinhole` | Bare-Board | 0.971 |
| 14 | `oxidation` | Populated | 0.702 |
| 15 | `missing_hole` | Bare-Board | 1.000 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de una variante nano de YOLO26, el consumo es bajo y cabe en GPU consumer y en CPU.
- GPU recomendadas: no se especifican; por el tamaño nano, cualquier GPU consumer (por ejemplo, RTX 4090 o inferiores) es suficiente, y también es viable en CPU.
- Cabe en GPU consumer: sí, al ser un modelo nano; no se detallan modelos concretos.
- Opciones de despliegue: Ultralytics (PyTorch `best.pt`), ONNX Runtime (`best.onnx`) para CPU/edge. No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector de visión).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. Como referencia de categoría, el propio autor publica un modelo complementario de la suite MAEDRS:

| Modelo | Tarea | Clases | Licencia | Disponibilidad |
|---|---|---|---|---|
| MAEDRS Model 1 (YOLO26n PCB Defects 16c) | Detección de defectos PCB | 16 | Apache 2.0 | Hugging Face |
| MAEDRS Model 2 (YOLO26s PCB Components 24c) | Detección de componentes PCB | 24 | no disponible en esta ficha | Hugging Face |

No se han encontrado en la información disponible otros detectores de defectos PCB comparables con métricas publicadas.

## Limitaciones y advertencias

- Clases de soldadura más difíciles: `solder_void` (0.575 mAP@50), `excess_solder` (0.689) y `oxidation` (0.702) presentan mayores tasas de fallo frente al fondo con brillo especular o baja magnificación. El autor recomienda bajar `conf` a 0.25 cuando se priorice el recall.
- Dominio de imagen: entrenado con fotos RGB cenitales de PCB y escaneos de placa desnuda. Ángulos muy oblicuos, desenfoque de movimiento intenso o inspección por rayos X de BGA quedan fuera de alcance.
- No certificado para seguridad: destinado a diagnóstico educativo, prototipado y triaje asistido; no está certificado para QA de seguridad crítica en aeronáutica, automoción o medicina.
- Riesgo de alucinación/falsos positivos: como todo detector, puede producir detecciones espurias; las métricas son declaradas por el autor y no están verificadas (`verified: false`).
- Sesgos conocidos: no se documentan sesgos específicos más allá del dominio de imagen y las clases con peor rendimiento.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo no está certificado para aplicaciones de seguridad crítica.
- Caveats para producción: el umbral de confianza óptimo (0.352) está calibrado para el holdout del autor; conviene recalibrarlo en el dominio de producción. No se documentan cuantizaciones ni latencias, por lo que el rendimiento real en edge debe medirse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/P-E-R-O/maedrs-model1-yolo26n-pcb-defects-16c
- Dataset: https://huggingface.co/datasets/P-E-R-O/unified-pcb-defects-16c
- Modelo complementario (componentes): https://huggingface.co/P-E-R-O/maedrs-yolo26s-pcb-components-24c
- Repositorio de Ultralytics (librería): https://github.com/ultralytics/ultralytics
