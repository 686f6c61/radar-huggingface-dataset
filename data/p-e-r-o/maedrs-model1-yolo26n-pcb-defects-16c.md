# P-E-R-O/maedrs-model1-yolo26n-pcb-defects-16c

## Resumen

MAEDRS Model 1 (YOLO26n PCB Defects 16c) es un detector de objetos ligero basado en YOLO26n, la variante nano de la familia YOLO26 de Ultralytics, ajustado por el usuario P-E-R-O para localizar 16 clases de defectos en placas de circuito impreso (PCB), tanto en placa desnuda como en placas pobladas con componentes SMT. Resuelve un problema acotado de vision por computador industrial: la inspeccion optica automatizada (AOI) y el diagnostico electronico en talleres de reparacion y flujos de formacion.

El modelo se entrenó sobre el dataset `P-E-R-O/unified-pcb-defects-16c`, con deduplicacion por MD5 y pHash, particiones aisladas por placa mediante Union-Find y sobremuestreo 4x de clases raras, en una etapa de ajuste fino denominada `ft16_v2` de 15 epocas. Su relevancia practica radica en el despliegue en el borde: se distribuye en PyTorch, ONNX FP32, ONNX INT8 y NCNN FP16 para ARM, con inferencia en navegador mediante `onnxruntime-web` y sin subida de imagenes.

La arquitectura es YOLO26n con cabeza end-to-end sin NMS, con una unica resolucion de entrada de 640 px. El autor reporta en el conjunto de test holdout de 365 imagenes una precision de 0,9199, un recall de 0,8476, un mAP@0.50 de 0,8983 y un mAP@0.50:0.95 de 0,6196, con un umbral de confianza global optimo de 0,352 (F1 maximo de 0,87). La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26n (Ultralytics, cabeza end-to-end sin NMS) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de deteccion de objetos; entrada de imagen de 640 px) |
| Tipos de cuantizacion | FP32 (PyTorch y ONNX), INT8 (ONNX), FP16 (NCNN) |
| Idiomas soportados | no disponible (modelo de vision, sin componente linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`weights/best.pt`), ONNX (`best.onnx`, `best_int8.onnx`), NCNN FP16 (`ncnn_fp16_640`) |

Datos adicionales de despliegue declarados por el autor:

| Artefacto | Formato y destino | Entrada | Tamano de fichero | Latencia mediana (CPU) |
|---|---|---:|---:|---:|
| `best.onnx` | ONNX FP32 (escritorio / navegador) | 640 px | 9,41 MB | no disponible |
| `weights/best.pt` | PyTorch FP32 (GPU / ajuste fino) | 640 px | 5,21 MB | no disponible |

## Arquitectura y entrenamiento

El modelo parte de YOLO26n, un detector de una sola etapa de la familia YOLO26 de Ultralytics, con cabeza de deteccion end-to-end que elimina la supresion de no maximos (NMS) en la post-procesado. La salida cubre 16 clases: seis de placa desnuda (`open_circuit`, `short_circuit`, `spur`, `spurious_copper`, `mouse_bite`, `pinhole`, `missing_hole`) y diez de placa poblada SMT (`missing_component`, `insufficient_solder`, `excess_solder`, `solder_bridge`, `solder_void`, `shifted_component`, `burn`, `physical_damage`, `oxidation`). La resolucion de entrada es de 640 px en todos los artefactos exportados.

El conjunto de entrenamiento es `P-E-R-O/unified-pcb-defects-16c`, con deduplicacion por MD5 y pHash, particiones aisladas por placa mediante Union-Find para evitar fuga de informacion entre train y test, y sobremuestreo 4x de las clases poco representadas. El ajuste fino corresponde a la etapa `ft16_v2`, de 15 epocas. No se declara en la informacion disponible el numero total de imagenes de entrenamiento, la composicion completa del dataset, ni si se aplicaron tecnicas de RLHF o DPO (no aplicables a un detector de objetos). Tampoco se documentan innovaciones tecnicas adicionales mas alla de la cabeza sin NMS de YOLO26 y las exportaciones cuantizadas.

## Capacidades

- Deteccion y localizacion de 16 clases de defectos de PCB en imagen, con cajas delimitadoras por instancia.
- Cobertura combinada de placa desnuda (circuitos abiertos y cortocircuitos, rebabas, cobre espurio, mordeduras de raton, pinholes, agujeros ausentes) y placa poblada SMT (componentes ausentes o desplazados, soldadura insuficiente o excesiva, puentes de soldadura, vacios, quemaduras, dano fisico, oxidacion).
- Inferencia en navegador del lado del cliente con `onnxruntime-web`, sin subida de imagenes, segun la model card.
- Despliegue en CPU de escritorio (ONNX INT8) y en hardware ARM de borde tipo Raspberry Pi (NCNN FP16).
- Umbral de confianza global recomendado de 0,352, correspondiente al pico de F1 (0,87).
- Integracion con el ecosistema Ultralytics mediante la API `YOLO(..., task="detect")`.
- Emparejamiento con un segundo modelo del mismo autor para analisis espacial dual (componentes), segun la model card.
- No soporta tool calling, generacion de texto, razonamiento multilingue, agentes ni modalidades distintas de imagen.

## Casos de uso

- Inspeccion optica automatizada (AOI) en linea de montaje: el modelo detecta sobre imagenes de camara industrial defectos de soldadura y de componente en placas pobladas, con umbral de 0,352 para maximizar F1; su tamano (5,21 MB en PyTorch, 9,41 MB en ONNX FP32) permite ejecutarlo en la propia estacion de inspeccion sin GPU dedicada.
- Precribado en taller de reparacion electronica: un tecnico fotografia la placa y obtiene cajas de defectos candidatas (puentes, soldadura insuficiente, componentes ausentes) antes de la revision manual, usando la version ONNX INT8 en un portatil.
- Formacion tecnica en electronica: la demo en navegador del espacio `maedrs-pcb-inspector` permite al alumnado subir imagenes y ver detecciones localmente, sin subida de datos, con la funcion de comparacion por deslizamiento.
- Control de calidad en fabricacion de placas desnudas: las clases de placa desnuda alcanzan mAP@0.50 entre 0,971 y 1,000 (`missing_hole` 1,000, `pinhole` 0,971, `open_circuit` 0,990), lo que hace al modelo adecuado para cribado de defectos de cobre y taladrado antes del montaje.
- Despliegue en dispositivo ARM de borde: la exportacion NCNN FP16 en `ncnn_fp16_640` esta pensada para Raspberry Pi u otro hardware ARM, permitiendo inspeccion junto a la linea sin enviar imagenes a la nube.
- Triaje documental de reparaciones: combinado con el modelo de componentes del mismo autor, el detector de defectos permite etiquetar automaticamente fotografias de placas devueltas para clasificar el tipo de fallo y priorizar la cola de reparacion.
- Analisis retrospectivo de lotes: procesamiento por lotes en CPU con ONNX INT8 sobre archivos de imagenes de AOI para calcular tasas de defecto por clase y detectar derivas de proceso.

## Benchmarks y rendimiento

Resultados declarados por el autor en el conjunto de test holdout de `P-E-R-O/unified-pcb-defects-16c` (365 imagenes). Ninguno de los valores esta verificado de forma independiente (`verified: false` en el model-index).

| Metrica | Valor |
|---|---:|
| Precision | 0,9199 |
| Recall | 0,8476 |
| F1 pico | 0,8700 |
| mAP@0.50 | 0,8983 |
| mAP@0.50:0.95 | 0,6196 |
| Umbral de confianza optimo | 0,352 |

Desglose por clase (mAP@0.50 en test holdout):

| ID | Clase | Dominio | mAP@0.50 |
|---:|---|---|---:|
| 0 | `open_circuit` | Placa desnuda | 0,990 |
| 1 | `short_circuit` | Placa desnuda | 0,988 |
| 2 | `missing_component` | Poblada | 0,997 |
| 3 | `spur` | Placa desnuda | 0,973 |
| 4 | `spurious_copper` | Placa desnuda | 0,993 |
| 5 | `mouse_bite` | Placa desnuda | 0,991 |
| 6 | `insufficient_solder` | Poblada | 0,999 |
| 7 | `excess_solder` | Poblada | 0,689 |
| 8 | `solder_bridge` | Poblada | 0,897 |
| 9 | `solder_void` | Poblada | 0,575 |
| 10 | `shifted_component` | Poblada | 0,835 |
| 11 | `burn` | Poblada | 0,929 |
| 12 | `physical_damage` | Poblada | 0,842 |
| 13 | `pinhole` | Placa desnuda | 0,971 |
| 14 | `oxidation` | Poblada | 0,702 |
| 15 | `missing_hole` | Placa desnuda | 1,000 |

No se han publicado en la informacion disponible comparaciones con otros modelos en estos benchmarks. La model card menciona curvas de matriz de confusion normalizada, curva precision-recall y curvas de entrenamiento, pero no cifras adicionales.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 5,21 MB de pesos en FP32 y entrada de 640 px, el modelo esta disenado para ejecutarse en CPU; el consumo de memoria en GPU no se documenta.
- GPU recomendadas: no disponible. El autor no publica requisitos de GPU; el artefacto PyTorch (`weights/best.pt`) se presenta como opcion para GPU y ajuste fino, mientras que ONNX INT8 y NCNN FP16 se orientan a CPU y ARM.
- Cabe en GPU de consumo: no disponible como dato declarado; por tamano de pesos (5,21 MB) es compatible con cualquier GPU con soporte de PyTorch, aunque no se indican latencias.
- Opciones de despliegue: Ultralytics (PyTorch), ONNX Runtime (FP32 e INT8, incluido `onnxruntime-web` en navegador), NCNN (FP16 para ARM). No se documenta soporte explicito de vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un detector de objetos.
- Latencia y throughput: la model card incluye una tabla de benchmarks de CPU con columnas de latencia mediana, pero los valores de latencia no aparecen en la informacion disponible; solo se ofrecen los tamanos de fichero (9,41 MB ONNX FP32, 5,21 MB PyTorch FP32).

## Comparativa con modelos similares

No se han publicado comparativas con modelos de deteccion de defectos de PCB en la informacion disponible. Como referencia estructural, se comparan solo datos declarados del propio autor:

| Modelo | Arquitectura | Clases | Resolucion de entrada | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| MAEDRS Model 1 (este modelo) | YOLO26n, cabeza sin NMS | 16 defectos de PCB | 640 px | Apache 2.0 | Hugging Face, ONNX, NCNN |
| MAEDRS Model 2 (componentes) | YOLO26s | 24 componentes de PCB | no disponible | no disponible | Hugging Face |
| Otros modelos de deteccion de defectos de PCB | no disponible | no disponible | no disponible | no disponible | no disponible |

El Model 2 pertenece al mismo autor y forma parte de la suite dual de vision MAEDRS. No hay datos de rendimiento comparativos entre ambos en la informacion disponible.

## Limitaciones y advertencias

- Los resultados de benchmark (precision, recall, F1, mAP) estan declarados por el autor y marcados como no verificados en el model-index; conviene reproducirlos en el dominio de despliegue antes de confiar en ellos en produccion.
- Rendimiento desigual por clase: `solder_void` (mAP@0.50 de 0,575), `excess_solder` (0,689) y `oxidation` (0,702) quedan muy por debajo del resto; estas clases pueden generar falsos negativos o detecciones inestables.
- El autor recomienda un umbral de confianza de 0,352 para el pico de F1; usar umbrales por defecto mas altos puede reducir severamente el recall.
- No se documentan sesgos conocidos, composicion detallada del dataset ni dominios de imagen de entrenamiento (iluminacion, tipo de camara, encuadre), lo que limita la estimacion de generalizacion a otras condiciones de captura.
- No se dispone de informacion sobre el numero de imagenes de entrenamiento ni sobre el reparto de clases antes y despues del sobremuestreo 4x.
- La licencia Apache 2.0 permite uso comercial con atribucion y sin restricciones copyleft; no obstante, la model card no detalla la procedencia de las imagenes del dataset, dato relevante para una revision legal de uso industrial.
- Es un modelo de vision puro: no procesa texto, no admite tool calling ni razonamiento multi-paso, y no debe emplearse fuera de tareas de deteccion de objetos.
- La salida depende de la resolucion fija de 640 px usada en la exportacion; entradas de otra escala pueden requerir redimensionado y afectar a la precision en defectos de muy pequeno tamano.
- El repositorio tiene un tamano declarado de 0,0 GB y solo 1 like y 209 descargas en el momento de la consulta: es un proyecto reciente (creado el 2026-12-21) sin validacion independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/P-E-R-O/maedrs-model1-yolo26n-pcb-defects-16c
- Dataset de entrenamiento: https://huggingface.co/datasets/P-E-R-O/unified-pcb-defects-16c
- Modelo 2 de la suite (componentes): https://huggingface.co/P-E-R-O/maedrs-yolo26s-pcb-components-24c
- Demo en navegador (Space): https://huggingface.co/spaces/P-E-R-O/maedrs-pcb-inspector
- Exportaciones ONNX e INT8: https://huggingface.co/P-E-R-O/maedrs-model1-yolo26n-pcb-defects-16c/tree/main
- Exportacion NCNN FP16 para ARM: https://huggingface.co/P-E-R-O/maedrs-model1-yolo26n-pcb-defects-16c/tree/main/ncnn_fp16_640
