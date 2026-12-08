# peter-schaefer-robotics/brickd-inspection

## Resumen

brickd-inspection es un paquete de inspección visual de calidad para ladrillos desarrollado por el equipo brickd (Bernhard Viertel, Julian Mörk, Peter Schaefer y Tomo Clement), ganador del Intel Physical AI Challenge 2026 en Zúrich. No se trata de un único modelo de lenguaje, sino de un conjunto de modelos de visión acoplados a una cadena robótica: un clasificador YOLO11n-cls que etiqueta la marca de defecto presente en cada vista del ladrillo (`good`, `circle` o `cross`) y un modelo PatchCore de Anomalib que determina si la vista se desvía de un ladrillo limpio. Ambos se ejecutan mediante OpenVINO sobre hardware Intel, con latencias declaradas de 0,24 ms (clasificador, NPU) y 3,6 ms (PatchCore, iGPU Arc en f16).

El sistema resuelve un problema clásico de control de calidad en línea de producción: un brazo robótico sostiene cada ladrillo frente a una cámara lateral y lo gira hasta en 18 vistas; si una misma marca aparece dos veces, la inspección termina antes de tiempo y el veredicto selecciona la placa. El repositorio incluye además un modelo auxiliar de segmentación (YOLO11n-seg, clase `brick`) que recorta el ladrillo del fondo antes de que los dos modelos principales lo evalúen, y una máscara por tono de color como alternativa cuando no se dispone del segmentador.

La relevancia actual del paquete radica en su enfoque de "physical AI" con presupuesto de cómputo muy ajustado: modelos pequeños, cuantización f16, inferencia en NPU/iGPU y un esquema de votación entre vistas que compensa la escasez de datos (31 ladrillos reales, 558 vistas). El repositorio ocupa 0,1 GB y está publicado bajo licencia AGPL-3.0 por la dependencia de Ultralytics.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11n-cls (clasificador de imágenes) + PatchCore (detección de anomalías, Anomalib); modelo auxiliar YOLO11n-seg |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelos de visión) |
| Tipos de cuantizacion | OpenVINO IR; PatchCore en f16; clasificador con exportación OpenVINO (`best_openvino_model/`) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | AGPL-3.0 (el clasificador se entrenó con Ultralytics YOLO11); PatchCore procede de Anomalib, Apache-2.0 |
| Formato de pesos | PyTorch (`best.pt`), OpenVINO IR (`model.xml` + `model.bin`), carpeta OpenVINO del clasificador y del segmentador |

## Arquitectura y entrenamiento

El componente de clasificación es una YOLO11n-cls, la variante nano de la familia YOLO11 de Ultralytics, adaptada a tres clases (`good`, `circle`, `cross`). El componente de anomalías es PatchCore implementado en Anomalib, que construye una memoria de parches de características de ladrillos limpios y puntúa cada vista por distancia a esa memoria; el repositorio incluye `calibration.json` con los umbrales de limpio y defecto calibrados sobre la peor de las 18 vistas. El modelo auxiliar side-seg es una YOLO11n-seg con una sola clase, `brick`, entrenada con etiquetas generadas por la máscara de tono sobre 932 recortes (861 conservados), y evaluada sobre 149 recortes reservados con mAP50 de 1,000 e IoU medio de 0,94.

Los datos de entrenamiento son deliberadamente escasos: 558 vistas de 31 ladrillos reales, con las marcas `circle` y `cross` dibujadas a mano como defectos de sustitución. La innovación principal es el preprocesado: cada recorte se reduce primero al ladrillo sostenido mediante una máscara de tono (`code/station_mask.py`) que toma el tono del centro del recorte, conserva los píxeles saturados de ese tono y los rellena hasta su envolvente convexa, de modo que las marcas y las caras oscuras permanecen y el brazo, la mesa y el fondo se ennegrecen. El paso de v1 (sin máscara) a v2 (con máscara) elevó la precisión por vista de 0,917 a 0,954 y el recall de `circle` de 0,27 a 0,73. No se documenta entrenamiento con RLHF ni ajuste por preferencias, al no tratarse de un modelo generativo.

## Capacidades

- Clasificación de imágenes en tres clases por vista: `good`, `circle` y `cross`.
- Detección de anomalías no supervisada por vista mediante PatchCore, con puntuación AUROC y umbrales calibrados.
- Segmentación de instancia de la clase `brick` para recortar el ladrillo del fondo (side-seg).
- Votación multi-vista: agregación de hasta 18 vistas por ladrillo con parada temprana cuando una marca se repite.
- Fusión de decisiones entre clasificador y detector de anomalías: el clasificador decide y PatchCore solo lo anula cuando su confianza es muy alta.
- Ejecución en hardware Intel: NPU para el clasificador y iGPU Arc para PatchCore, ambos vía OpenVINO.
- Preprocesado integrado de enmascarado por tono (`station_mask.py`) y ficheros de configuración (`preprocess.json`, `calibration.json`) con `"mask": "station"`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un pipeline de visión para control de calidad.

## Casos de uso

- Control de calidad en línea de producción de ladrillos: el brazo gira cada pieza hasta 18 vistas y el sistema emite un veredicto por ladrillo; la votación entre vistas absorbe falsos positivos aislados (2 vistas limpias mal clasificadas como `cross` sobre 6 ladrillos reservados).
- Clasificación de defectos con etiquetas escasas: el par YOLO11n-cls + PatchCore permite arrancar con 31 ladrillos y 558 vistas, útil en plantas donde no hay un dataset etiquetado de defectos reales.
- Inspección con latencia estricta: 0,24 ms por vista en NPU y 3,6 ms en iGPU permiten procesar las 18 vistas de una pieza en decenas de milisegundos, compatible con cadencias de línea industrial.
- Despliegue en hardware de borde Intel: al usar OpenVINO IR y cuantización f16, el paquete encaja en equipos con NPU o iGPU Arc sin GPU dedicada.
- Segmentación previa en celdas robotizadas: side-seg recorta el ladrillo sostenido por la pinza (mAP50 1,000, IoU 0,94 en 149 recortes) para alimentar cualquier modelo de inspección posterior.
- Detección de anomalías sin ejemplos de defecto: PatchCore marca el 79 % de los ladrillos con marca y el 0 % de los limpios en la peor vista, lo que sirve como red de seguridad ante defectos no contemplados en el clasificador.
- Integración en una cadena robótica existente: los ficheros `calibration.json` y `preprocess.json` y la máscara automática permiten enchufar el paquete al pipeline brickd sin reentrenar.

## Benchmarks y rendimiento

Resultados declarados en la model card sobre 6 ladrillos reservados no vistos en entrenamiento:

| Metrica | v1 (sin mascara) | v2 (con mascara, este repo) |
|---|---|---|
| Precision del clasificador por vista | 0,917 | 0,954 |
| Recall `good` | 1,00 | 0,98 |
| Recall `circle` | 0,27 | 0,73 |
| Recall `cross` | 0,89 | 1,00 |
| Ladrillos correctos (mayoria de vistas) | 5 de 6 | 6 de 6 |
| AUROC de PatchCore por ladrillo (peor vista) | 0,86 | 0,92 |
| Ladrillos con marca detectados por PatchCore (peor vista) | 57 % | 79 % |
| Ladrillos limpios marcados por PatchCore (peor vista) | no disponible | 0 % |

Modelo auxiliar side-seg, sobre 149 recortes reservados: mAP50 de 1,000, IoU medio de 0,94 y un ladrillo encontrado en los 149 recortes. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, al no ser un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0,1 GB y los modelos son variantes nano, por lo que la huella es muy reducida.
- GPU recomendadas: NPU Intel para el clasificador (0,24 ms por vista) e iGPU Intel Arc para PatchCore en f16 (3,6 ms por vista), según la model card.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con soporte OpenVINO; no se especifican modelos concretos.
- Opciones de despliegue: OpenVINO (formato principal del repo), Ultralytics para los pesos PyTorch y Anomalib para PatchCore.
- Latencia y throughput: 0,24 ms por vista (clasificador) y 3,6 ms por vista (PatchCore); con 18 vistas por ladrillo, el coste de inferencia por pieza ronda las decenas de milisegundos, sin contar captura y movimiento del brazo.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| brickd-inspection (este repo) | Clasificador YOLO11n-cls + PatchCore | no disponible (variantes nano) | no aplica | AGPL-3.0 | Hugging Face |
| YOLO11n-cls (Ultralytics, base) | Clasificador de imágenes | variante nano | no aplica | AGPL-3.0 | Ultralytics |
| PatchCore (Anomalib) | Detección de anomalías | no disponible | no aplica | Apache-2.0 | Intel/OpenVINO, Anomalib |
| YOLO11n-seg (Ultralytics, base) | Segmentación de instancia | variante nano | no aplica | AGPL-3.0 | Ultralytics |

No se dispone de datos de benchmarks comparativos con otros pipelines de inspección de ladrillos en la información proporcionada.

## Limitaciones y advertencias

- Dataset muy pequeño y de una sola sesión: 31 ladrillos reales, con marcas `circle` y `cross` dibujadas a mano como defectos de sustitución, no defectos reales de fábrica.
- En ladrillos reservados, 2 vistas limpias se clasificaron como `cross`; la votación entre vistas lo absorbe, pero el error existe a nivel de vista.
- PatchCore es sensible al recorte: con un cutout distinto sus puntuaciones se desplazan, por lo que en la cadena decide el clasificador y PatchCore solo lo anula cuando está muy seguro.
- side-seg siempre devuelve lo más parecido a un ladrillo, incluso cuando la pinza está vacía; no detecta la ausencia de pieza.
- La licencia AGPL-3.0, derivada del uso de Ultralytics YOLO11, impone obligaciones de copyleft para uso comercial y distribución; conviene revisarla antes de integrar en producto propietario.
- No es un modelo de lenguaje: no admite tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No hay información sobre sesgos demográficos ni de otro tipo, al no procesar texto ni personas.
- Riesgo de alucinación no aplicable; el riesgo equivalente es la clasificación errónea de vistas y la dependencia de umbrales calibrados sobre un conjunto reducido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/peter-schaefer-robotics/brickd-inspection
- Código en GitHub: https://github.com/peter-schaefer-robotics/brickd
- Pitch deck: https://peter-schaefer-robotics.github.io/brickd/
- Informe del proyecto (PDF): https://github.com/peter-schaefer-robotics/brickd/blob/main/docs/brickd_report.pdf
- GRAB+: https://huggingface.co/peter-schaefer-robotics/brickd-grabplus
- brickd s4: https://huggingface.co/peter-schaefer-robotics/brickd-s4-sim2real
- Detector de ladrillos: https://huggingface.co/peter-schaefer-robotics/brickd-brick-detector
- Organización del equipo: https://huggingface.co/IntelHack
