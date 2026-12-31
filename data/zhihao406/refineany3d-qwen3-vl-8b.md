# zhihao406/RefineAny3D-Qwen3-VL-8B

## Resumen

RefineAny3D-Qwen3-VL-8B es un modelo de vision-lenguaje especializado en el refinamiento de la profundidad de cajas 3D predichas por detectores monoculares de objetos 3D. Lo desarrolla el autor zhihao406 a partir del modelo base Qwen/Qwen3-VL-8B-Instruct, y se publica con licencia MIT. Su funcion es concreta: dado un objeto y una caja 3D candidata, el modelo decide si la caja debe acercarse, mantenerse o alejarse, y en que magnitud.

El modelo resuelve un problema conocido en percepcion 3D monocular: los detectores predicen la posicion 3D de los objetos con errores de profundidad sistematicos. En lugar de reentrenar un detector completo, RefineAny3D actua como un refinador post-hoc que recibe dos imagenes (la escena completa con la caja 2D dibujada y un recorte cercano del objeto con la caja 3D en wireframe) y emite tokens de accion que codifican direccion y paso de desplazamiento en profundidad.

Con 8.767 millones de parametros, el modelo se apoya en la arquitectura multimodal Qwen3-VL (transformers, safetensors) y se distribuye con un script de inferencia (`refine.py`) que decodifica las probabilidades de los tokens de accion en lugar de generar texto libre. Su relevancia radica en que ofrece una mejora de profundidad sin necesidad de reentrenar el detector y con un formato de entrada reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-VL (vision-lenguaje multimodal, transformers) |
| Parametros totales | 8.767.123.696 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; repo de 17.5 GB) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de Qwen/Qwen3-VL-8B-Instruct, un modelo multimodal de tipo vision-lenguaje basado en transformer. La adaptacion convierte el modelo base en un refinador de profundidad para deteccion 3D monocular: en cada llamada recibe dos imagenes (la imagen completa con lado largo 896 y la caja 2D del detector dibujada en magenta, y un recorte de 448x448 del objeto con la caja 3D dibujada en wireframe) junto con un prompt de texto que describe el objeto y la caja candidata. Ambas imagenes se comprimen en JPEG con calidad 92, igual que en entrenamiento.

La salida no es texto generativo libre, sino dos tokens de accion: uno de direccion (`<depth_closer>`, `<depth_ok>`, `<depth_farther>`) y otro de paso (`<step_small>`, `<step_medium>`, `<step_large>`, equivalentes a 0.20, 0.55 y 1.10 veces el tamano del objeto `s = (W + H + L) / 3`). El script `refine.py` lee las probabilidades de esos tokens y aplica una actualizacion de profundidad con un factor de amortiguacion (aplica la mitad del desplazamiento) y recalcula el score. No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se uso RLHF o DPO.

## Capacidades

- Refinamiento de profundidad de cajas 3D monoculares: predice si una caja candidata debe acercarse, mantenerse o alejarse, y con que magnitud de paso.
- Procesamiento de imagen multimodal: consume dos imagenes por llamada (escena completa con caja 2D y recorte con caja 3D en wireframe) mas un prompt textual.
- Decodificacion basada en probabilidades de tokens de accion, no en generacion de texto libre.
- Integracion con detectores 3D existentes mediante un formato JSON de entrada y salida (`boxes.json` / `refined.json`).
- Actualizacion del score de confianza de cada caja ademas de la profundidad.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingues; el modelo esta especializado en la tarea de refinamiento.

## Casos de uso

- Refinamiento post-hoc de detectores 3D monoculares: se ejecuta sobre las cajas de un detector existente (Omni3D u otro) para corregir errores de profundidad sin reentrenar el detector. Es adecuado porque solo modifica `center` y `score`, dejando tamano y rotacion intactos.
- Pipelines de conduccion autonoma en prototipado: mejora la estimacion de distancia de vehiculos y peatones detectados en imagen monocular antes de fusionar con otros sensores. La ventana de contexto no es critica porque cada llamada procesa un objeto.
- Robotica de manipulacion con camara monocular: corrige la posicion 3D de objetos candidatos a agarre antes de planificar la trayectoria, usando la camara intrinsica `K` y el recorte del objeto.
- Realidad aumentada y reconstruccion de escenas: ajusta la profundidad de cajas 3D para alinear objetos virtuales con la escena real, aprovechando que el modelo mantiene tamano y rotacion.
- Analisis de inventario y logistica en almacenes: refina la posicion 3D de cajas y palets detectados con una sola camara para estimar distancias de picking.
- Evaluacion comparativa de detectores 3D: usar el refinador como paso de post-procesado comun para medir la mejora media de profundidad entre distintos detectores.
- Datos de entrenamiento sinteticos: generar cajas 3D con profundidad corregida a partir de detecciones ruidosas para aumentar la calidad de datasets de percepcion 3D.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Con 8.767 millones de parametros en safetensors (repo de 17.5 GB, probablemente con pesos en precision alta), la inferencia en bf16 requeriria del orden de 17-18 GB de VRAM; en cuantizacion de 8 bits, aproximadamente 9-10 GB; en 4 bits, unos 5-6 GB. Estas cifras son estimaciones por tamano y no estan confirmadas por el autor.
- GPU recomendadas: no especificadas por el autor. Por tamano, encaja en GPUs de 24 GB o mas (RTX 3090, RTX 4090, A10G, L4) en bf16, y en GPUs consumer de 8-12 GB si se cuantiza.
- Cabe en GPU consumer: previsiblemente si, en cuantizacion de 4-8 bits; no confirmado.
- Opciones de despliegue: el autor proporciona `refine.py` (PyTorch 2.9.1 y Transformers 5.2.0) y una API Python `RefineAny3D`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Cada objeto requiere dos pasadas (una para `closer` y otra para `farther`) segun el procedimiento de decodificacion descrito.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la informacion proporcionada. Como referencia estructural, el modelo se apoya en Qwen/Qwen3-VL-8B-Instruct (mismo tamano, licencia Apache-2.0, modelo base) y su tarea se relaciona con detectores 3D monoculares como los evaluados en Omni3D, pero no hay cifras comparativas disponibles.

| Modelo | Parametros | Contexto | Tarea | Licencia |
|---|---|---|---|---|
| RefineAny3D-Qwen3-VL-8B | 8.767 M | no disponible | Refinamiento de profundidad 3D | MIT |
| Qwen3-VL-8B-Instruct (base) | ~8.8 M | no disponible | Vision-lenguaje general | Apache-2.0 |
| Detectores 3D monoculares (Omni3D) | no disponible | no aplica | Deteccion 3D | no disponible |

## Limitaciones y advertencias

- Solo se corrigen la profundidad (`center`) y el score; el tamano, la rotacion y el centro proyectado no se modifican.
- La mejora es un promedio: cajas individuales pueden empeorar tras el refinamiento.
- El modelo depende de un formato exacto de dibujo y prompt (imagen completa a 896 px con caja 2D en magenta, recorte de 448x448 con wireframe 3D, JPEG calidad 92). Un prompt de chat generico no produce resultados significativos.
- La salida se decodifica a partir de probabilidades de tokens de accion con un procedimiento especifico (`refine.py`); no debe usarse como generador de texto libre.
- No hay informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion especificos.
- La licencia MIT del modelo refinado convive con la licencia Apache-2.0 del modelo base Qwen3-VL-8B-Instruct; conviene revisar ambas para uso comercial.
- El modelo se publica con 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/zhihao406/RefineAny3D-Qwen3-VL-8B
- Paper: https://arxiv.org/abs/2608.09147
- Repositorio del proyecto: https://github.com/alanzhangcs/RefineAny3D
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
