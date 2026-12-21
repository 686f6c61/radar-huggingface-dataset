# SawantTej/road-damage-yolo

## Resumen

`SawantTej/road-damage-yolo` es un conjunto de checkpoints de deteccion de objetos basados en la familia Ultralytics YOLO (YOLO11n y YOLO26n) entrenados para detectar cuatro clases de dano en la calzada a partir de imagenes tipo dashcam: grieta longitudinal (D00), grieta transversal (D10), grieta de cocodrilo o piel de cocodrilo (D20) y bache (D40). Lo publica Tejas Sawant (SawantTej) en Hugging Face, con codigo y protocolo completo en un repositorio de GitHub.

El modelo se entrena sobre la version oficial de RDD2022 (CRDDC2022) excluyendo China_Drone: 35.984 imagenes y 51.938 cajas de seis paises, con una particion agrupada 70/15/15 (25.355 / 5.163 / 5.018 imagenes) verificada mediante MD5 y comprobaciones de fuga por hash perceptual. El checkpoint seleccionado, `yolo11n_800.pt`, obtiene un mAP@0.5 de validacion de 0,534 y de test de 0,530, con unos 2,6 millones de parametros y 9,9 ms por imagen en una Tesla T4.

Su relevancia practica es que ofrece pesos muy ligeros (nano) listos para inferencia en tiempo real sobre imagenes de carretera, con un protocolo de evaluacion documentado y sin fuga de datos, lo que facilita reproducir o auditar los resultados. Se distribuye bajo licencia AGPL-3.0, heredada del framework Ultralytics con el que se entrenaron los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11n / YOLO26n (Ultralytics, deteccion de objetos en una etapa) |
| Parametros totales | Aproximadamente 2,6 M |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision para deteccion de objetos) |
| Tipos de cuantizacion | No disponible (los checkpoints publicados son `.pt` en precision de entrenamiento) |
| Idiomas soportados | No disponible (modelo de vision sin componente de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch `.pt` (Ultralytics) |

## Arquitectura y entrenamiento

Los checkpoints pertenecen a la familia YOLO de Ultralytics en su variante nano. El modelo principal es YOLO11n con entrada de 800 px; tambien se publican variantes YOLO26n (entrada 800 y 640) y dos ablaciones de YOLO11n con atencion en el cuello (C2PSA) y con cabeza P2. Todos parten de pesos preentrenados en COCO y se entrenan durante 50 epocas con semilla 0, la misma aumentacion de datos y una unica Tesla T4 de Kaggle. El checkpoint publicado por run es el de mejor mAP@0.5 en validacion.

El conjunto de datos es la version oficial de RDD2022 (CRDDC2022) sin el subconjunto China_Drone, con 35.984 imagenes y 51.938 cajas distribuidas en seis paises. La particion 70/15/15 se hizo de forma agrupada y se audito con comprobaciones de fuga mediante MD5 y hash perceptual. La seleccion del modelo y del umbral de confianza se realizo solo con validacion; el split de test se uso una unica vez. No se menciona RLHF/DPO ni tecnicas de decodificacion especulativa, al no tratarse de un modelo generativo de lenguaje.

## Capacidades

- Deteccion de objetos en imagenes de carretera en cuatro clases: D00 (grieta longitudinal), D10 (grieta transversal), D20 (grieta de cocodrilo) y D40 (bache).
- Inferencia rapida: 9,9 ms por imagen en una GPU Tesla T4 para el checkpoint seleccionado.
- Funciona con imagenes de entrada configurables (640 u 800 px segun el checkpoint) y umbral de confianza ajustable (`conf`).
- Integracion directa con la libreria `ultralytics` y descarga desde Hugging Face mediante `huggingface_hub`.
- No dispone de tool calling, agentes, razonamiento multi-paso, capacidades multilingues ni modo thinking: es un detector de vision puro.
- Incluye una demo en vivo en Hugging Face Spaces.

## Casos de uso

- Inspeccion automatizada de carreteras con vehiculos equipados con dashcam: el modelo procesa fotogramas a 9,9 ms por imagen en T4 y detecta grietas y baches para priorizar mantenimiento.
- Analisis de flotas de mantenimiento vial: integracion en pipelines que procesan lotes de imagenes georreferenciadas y generan inventarios de dano por tramo.
- Sistemas de alerta temprana en tiempo real embebidos en vehiculos o unidades moviles: el tamano nano (~2,6 M de parametros) permite ejecucion en GPUs de consumo o dispositivos con aceleracion.
- Control de calidad de obras y recepcion de firmes: uso del detector para verificar la aparicion de grietas en superficies recien pavimentadas a partir de imagenes capturadas periodicamente.
- Investigacion academica en deteccion de dano vial: los checkpoints y el protocolo reproducible (particion agrupada, comprobaciones de fuga) sirven como linea base para comparar arquitecturas YOLO.
- Demo interactiva y prototipado: el Space asociado permite subir imagenes y visualizar detecciones sin infraestructura propia.
- Etiquetado asistido: el modelo puede preanotar imagenes de carretera para acelerar la creacion de nuevos datasets de dano vial.

## Benchmarks y rendimiento

| Checkpoint | Modelo | Entrada | Val mAP@0.5 | Test mAP@0.5 | Notas |
|---|---|---:|---:|---:|---|
| `yolo11n_800.pt` | YOLO11n | 800 | 0,534 | 0,530 | Seleccionado en validacion y evaluado una vez en test (conf 0,05) |
| `yolo26n_800.pt` | YOLO26n | 800 | 0,562 | – | Seguimiento posterior a la seleccion, solo validacion |
| `yolo26n_640.pt` | YOLO26n | 640 | 0,536 | – | Seguimiento posterior a la seleccion, solo validacion |
| `yolo11n_attention_640.pt` | YOLO11n + atencion C2PSA en cuello | 640 | 0,501 | – | Ablacion |
| `yolo11n_p2_attention_800.pt` | YOLO11n + cabeza P2 + atencion | 800 | 0,479 | – | Ablacion, solo validacion |

El autor indica que la clase mas debil es D40 (baches), con un AP@0.5 de 0,415 en test. No se publican resultados de benchmarks adicionales (por ejemplo, comparativas contra otros detectores) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con ~2,6 M de parametros y entradas de 640-800 px, el consumo es muy bajo y cabe holgadamente en GPUs de consumo.
- GPU recomendadas: el autor entrena y evalua en una Tesla T4; el modelo es adecuado para GPUs de consumo como RTX 30/40 series y para GPUs de datacenter (A100, H100) sin problema.
- Cabe en GPU de consumo: si, con margen amplio, al tratarse de una variante nano.
- Opciones de despliegue: libreria `ultralytics` (PyTorch), exportacion a otros formatos soportados por Ultralytics (no se enumeran en la informacion disponible); despliegue via Hugging Face Spaces.
- Latencia y throughput: 9,9 ms por imagen en Tesla T4 para el checkpoint seleccionado (`yolo11n_800.pt`); no se proporcionan cifras de throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `SawantTej/road-damage-yolo` (YOLO11n, 800) | ~2,6 M | Entrada 800 px | Test mAP@0.5 0,530; val 0,534 | AGPL-3.0 | Hugging Face + GitHub |
| `tahadhiab/velopath-road-damage-yolo11` | No disponible | No disponible (TFLite on-device) | No disponible | No disponible | Hugging Face |
| `7zumax/road-damage-yolo` | No disponible | No disponible | No disponible | No disponible | GitHub |
| MSF_YOLO (paper 2026, YOLOv11s) | No disponible | No disponible | No disponible | No disponible | Publicacion |

La comparativa se limita a alternativas de la misma tarea (deteccion de dano vial con YOLO) encontradas en la busqueda web; no se dispone de cifras comparables de parametros, contexto ni rendimiento para las alternativas.

## Limitaciones y advertencias

- Entrenamiento con una unica semilla (seed 0), lo que reduce la robustez estadistica de los resultados.
- No se realizo evaluacion con paises excluidos (country-held-out), por lo que la generalizacion geografica no esta validada.
- Los baches (D40) son la clase mas debil, con AP@0.5 de 0,415 en test.
- El modelo no esta validado para despliegue en produccion; se espera menor precision en imagenes distintas a las vistas de dashcam.
- Licencia AGPL-3.0: impone obligaciones de copyleft para uso comercial y distribucion de derivados; conviene revisar su compatibilidad antes de integrarlo en productos propietarios.
- Riesgo de alucinacion: como detector de objetos, puede producir falsos positivos y falsos negativos en condiciones de iluminacion, clima o angulos no representados en RDD2022.
- No se proporcionan datos sobre sesgos por pais, tipo de via o camara.
- El checkpoint `yolo26n_800.pt` tiene mejor mAP de validacion (0,562) que el seleccionado, pero no se evaluo en test; su uso en produccion requeriria validacion adicional.

## Enlaces

- Hugging Face: https://huggingface.co/SawantTej/road-damage-yolo
- Demo en vivo: https://huggingface.co/spaces/SawantTej/road-damage-detection
- Codigo y resultados: https://github.com/SawantTej2912/road_damage_detection
- Dataset RDD2022 (Figshare): https://doi.org/10.6084/m9.figshare.21431547
- Ultralytics: https://github.com/ultralytics/ultralytics
- Alternativa relacionada: https://huggingface.co/tahadhiab/velopath-road-damage-yolo11
- Repositorio relacionado: https://github.com/7zumax/road-damage-yolo
- Paper relacionado: https://arxiv.org/html/2410.08409v1
- Paper relacionado: https://www.nature.com/articles/s41598-025-14461-7
- Paper relacionado: https://oadoi.org/10.3233/ATDE250767
