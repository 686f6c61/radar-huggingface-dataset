# Simuletic/ppe-detector

## Resumen

Simuletic/ppe-detector es un modelo de detección de objetos basado en RF-DETR Small, afinado por Simuletic para la detección de equipos de protección individual (EPI) en imágenes de videovigilancia (CCTV). El modelo identifica cuatro clases: casco (`hardhat`), chaleco de alta visibilidad (`vest`), ausencia de casco (`no_hardhat`) y ausencia de chaleco (`no_vest`), y se acompaña de un pipeline de postprocesado que, mediante estimación de pose con el checkpoint COCO_V1 de Torchvision, asigna cada detección a un trabajador concreto y determina si el casco se lleva puesto, en la mano o ausente.

El modelo parte de los pesos de Roboflow/rf-detr-small (28.462.816 parámetros) y se ha afinado con una mezcla de datos reales y sintéticos del dataset Simuletic/cctv-ppe-compliance-detection-dataset. Su relevancia radica en que aborda un problema práctico de seguridad laboral (cumplimiento de EPI) con un modelo compacto (repositorio de 0,1 GB) y un enfoque explícito de razonamiento a nivel de trabajador, no solo de caja delimitadora. La publicación incluye un benchmark reproducible sobre escenas sintéticas y métricas separadas para casco y chaleco en escenas reales.

La licencia es restrictiva: Simuletic PPE Community 1.0, solo para investigación y pruebas no comerciales, con evaluación técnica interna aislada permitida y necesidad de licencia escrita para pilotos con clientes, integración en producto o despliegue operativo. El modelo está orientado a CCTV diurno en color y chalecos amarillos, lima o naranjas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de detección de objetos RF-DETR (variante Small), con postprocesado basado en estimación de pose (Torchvision COCO_V1) |
| Parametros totales | 28.462.816 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión, no de lenguaje; entrada de imagen con transformación letterbox de 896 píxeles) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | simuletic-ppe-community-1.0 (licencia "other"; solo investigación y pruebas no comerciales) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El detector es un RF-DETR Small afinado desde Roboflow/rf-detr-small. RF-DETR es un detector basado en transformer (family DETR) con backbone de extracción de características y cabezal de predicción de cajas y clases. El modelo produce cuatro clases: `hardhat`, `vest`, `no_hardhat` y `no_vest`. La salida cruda del detector no contiene decisiones a nivel de trabajador; estas se obtienen en una etapa posterior que utiliza un checkpoint de keypoints COCO_V1 de Torchvision para asociar detecciones a personas y clasificar la colocación del casco (`on_head`, `in_hand`, `no_helmet`, `unknown`) y del chaleco (`on`, `off`, `unknown`).

El entrenamiento combina datos reales y sintéticos del dataset Simuletic/cctv-ppe-compliance-detection-dataset. En ejecuciones comparativas con presupuesto de entrenamiento igualado, añadir un 50 % de datos sintéticos de Simuletic elevó el mAP50 de validación del 34,40 % al 49,11 %. No se detalla en la información disponible el número total de tokens o imágenes de entrenamiento, la composición exacta del dataset ni si se empleó RLHF o DPO (no aplica a un detector). La regla de detección de cascos "en la mano" se describe como experimental.

## Capacidades

- Detección de objetos en imágenes CCTV: cascos, chalecos y sus estados negativos (`no_hardhat`, `no_vest`).
- Asociación detección-trabajador mediante estimación de pose (keypoints COCO_V1) para producir decisiones a nivel de persona.
- Clasificación de colocación del casco: `on_head`, `in_hand`, `no_helmet`, `unknown`.
- Clasificación de colocación del chaleco: `on`, `off`, `unknown`.
- Detección de conflictos y casos que requieren revisión manual (`review_issues`).
- Modo de solo detección (`--boxes-only`) sin descarga de pesos de pose.
- Salida estructurada en JSON por imagen mediante la CLI `simuletic_ppe`.
- Evaluación reproducible sobre nueve escenas sintéticas incluidas y pruebas unitarias (`tests.test_worker`, `tests.test_brim`).
- Uso con `transformers` (pipeline `object-detection`) y compatible con endpoints del Hub.

## Casos de uso

- Auditoría de cumplimiento de EPI en almacenes y fábricas: el pipeline asigna cada casco y chaleco detectado al trabajador correspondiente mediante pose, lo que permite distinguir un casco puesto de uno llevado en la mano o dejado en un banco.
- Revisión de grabaciones CCTV diurnas en color: el modelo está entrenado para cámaras en color y chalecos amarillos, lima o naranjas, con transformación letterbox de 896 píxeles, lo que encaja con flujos de inspección de vídeo industrial.
- Filtrado previo en sistemas de seguridad: el campo `review_issues` marca casos no resueltos para revisión humana, reduciendo la carga de revisión manual al separar detecciones claras de ambiguas.
- Investigación académica en detección de EPI: el repositorio incluye un benchmark reproducible con métricas separadas de cajas y de decisiones por trabajador, útil para comparar metodologías de asociación.
- Evaluación interna de proveedores de visión artificial: la licencia permite una evaluación técnica interna aislada, por lo que el modelo sirve para pruebas de concepto antes de adquirir la licencia comercial.
- Generación de datos sintéticos y validación de pipelines: los datos sintéticos de Simuletic mejoraron el mAP50 de validación (34,40 % a 49,11 %), lo que convierte al modelo en referencia para estudiar el efecto del dato sintético en detección de EPI.
- Prototipado en CPU: la CLI dispone de un flujo de referencia en CPU y un notebook (`PPE-Community.ipynb`) para probar escenas individuales sin GPU.

## Benchmarks y rendimiento

| Evaluación | Resultado | Alcance |
|---|---:|---|
| Estado de casco en almacén real | 122/125 correctos (97,6 %) | Puesto vs. sin casco, 72 fotogramas; tres sin resolver |
| Cajas de casco en puerta real | 16/16 encontradas | Dos trabajadores repetidos en ocho fotogramas |
| Cajas de casco en almacén real | 51/66 encontradas | 77,3 % de recall, 75,0 % de precisión |
| Cajas de chaleco amarillo/lima y naranja (real) | 56/64 encontradas | 87,5 % de recall, dos vistas de cámara |
| Chalecos confirmados en el portador etiquetado (real) | 32/64 | 18 inciertos, 14 sin correspondencia única con un trabajador |
| Escenas sintéticas | 21/25 cascos, 23/25 chalecos | Cuatro cascos en la mano, uno reconocido; comprobación de desarrollo |

Nota del autor: son medidas separadas y las personas se repiten entre fotogramas; una colocación correcta puede coexistir con un solapamiento de cajas deficiente. En ejecuciones con presupuesto igualado, el 50 % de datos sintéticos de Simuletic subió el mAP50 de validación del 34,40 % al 49,11 %. El desglose completo (fallos, cajas extra y la cámara donde cayó el rendimiento) está en `BENCHMARKS.md`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 28,46 millones de parámetros y pesos en safetensors (repositorio de 0,1 GB), la huella es reducida y el autor incluye un flujo de referencia en CPU.
- GPU recomendadas: no disponibles en la información proporcionada.
- Cabe en GPU de consumo: no se especifica una lista de GPUs; el repositorio está diseñado para ejecutarse en CPU en el flujo de referencia y en GPU sin detallar modelos.
- Opciones de despliegue: `transformers` (pipeline `object-detection`), CLI `simuletic_ppe`, notebook `PPE-Community.ipynb`, descarga con `hf download` y compatibilidad con endpoints del Hub. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Requisito de entorno: Python 3.12; la etapa de pose descarga el checkpoint de keypoints COCO_V1 de Torchvision en el primer uso (se puede pasar `--pose /path/to/keypoints.pth` para trabajar sin conexión).

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la información disponible. El propio autor compara únicamente variantes de entrenamiento del mismo modelo (con y sin datos sintéticos de Simuletic: mAP50 de validación 34,40 % frente a 49,11 %). No hay datos de otros detectores de EPI (por ejemplo, variantes de YOLO u otros RF-DETR) en la documentación proporcionada.

## Limitaciones y advertencias

- Licencia restrictiva: Simuletic PPE Community 1.0 solo permite investigación y pruebas no comerciales; tanto el código original como los pesos afinados requieren licencia escrita para uso comercial, pilotos con clientes, integración en producto o despliegue operativo. Solo se permite una evaluación técnica interna aislada.
- Ámbito limitado: CCTV diurno en color y chalecos amarillos, lima o naranjas; otros colores, escenas nocturnas y cámaras térmicas requieren pruebas separadas.
- El modelo no puede verificar ajuste, correas, cierre ni certificación de los EPI.
- No debe usarse para decisiones automatizadas de seguridad o sobre personas.
- Una detección ausente no implica ausencia de EPI: la falta de poses puede omitir personas por completo, y la regla de casco en la mano es experimental (un indicio débil no cambia un estado confirmado).
- Los identificadores de trabajador son locales a un fotograma; no hay seguimiento entre fotogramas.
- Las cajas y las decisiones de colocación son métricas separadas; un buen resultado de colocación puede coexistir con solapamiento de cajas deficiente (por ejemplo, 32/64 chalecos confirmados en el portador etiquetado frente a 56/64 cajas encontradas).
- Los casos no resueltos deben revisarse manualmente; las diferencias de punto flotante pueden alterar detecciones límite.
- Riesgo de alucinación: los autores señalan explícitamente que el sistema puede dejar decisiones abiertas y que faltan detecciones en escenas reales; el rendimiento cayó en una de las cámaras evaluadas.
- Se advierte contra incluir material identificable en el primer contacto con el fabricante.
- No hay datos de idiomas, cuantización ni benchmarks frente a modelos de terceros en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Simuletic/ppe-detector
- Licencia comercial (contacto): https://simuletic.com/contact?topic=Model%20access&model=ppe-detection-model
- Detalles del benchmark (`BENCHMARKS.md`): incluido en el repositorio del modelo
- Notebook de ejecución (`PPE-Community.ipynb`): incluido en el repositorio del modelo
- Datos sintéticos de PPE: https://simuletic.com/datasets/cctv-ppe-compliance-detection-dataset
- Correo de licencias: mailto:contact@simuletic.com
- Correo de contacto general: mailto:contact@simuletic.com
- Modelo base: https://huggingface.co/Roboflow/rf-detr-small
