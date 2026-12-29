# the-ones-ai/shelfsense

## Resumen

ShelfSense es una familia de modelos de deteccion de objetos basados en la arquitectura YOLO (Ultralytics), desarrollada por the-ones-ai y publicada en Hugging Face el 16 de diciembre de 2026. Su proposito es la gestion de inventario en estanterias de comercio minorista: detecta productos densamente empaquetados (clase `object`) y huecos o espacios vacios en la estanteria (`Empty-Space` y `Reduced`).

El repositorio agrupa varios checkpoints derivados de los modelos base Ultralytics/YOLO11 y Ultralytics/YOLO26, entrenados sobre imagenes de SKU-110K y en algunos casos con pseudo-etiquetado cruzado entre conjuntos de datos. La familia incluye variantes especializadas: detectores de huecos, detectores de productos a 1024 px y el modelo de produccion actual, E20 (etiqueta `v0.2-E20`), que combina ambas capacidades en un esquema de tres clases.

Es relevante ahora porque propone un flujo completo de monitorizacion de estanterias con checkpoints versionados, metricas publicadas de recall de region, precision y falsas alarmas, y una politica de licencia AGPL-3.0 que conviene evaluar antes de un despliegue comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Deteccion de objetos YOLO (Ultralytics; YOLO11 y YOLO26 segun checkpoint) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de vision, no textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | AGPL-3.0 |
| Formato de pesos | `best.pt` (formato Ultralytics/PyTorch) |

## Arquitectura y entrenamiento

Los checkpoints se construyen sobre modelos Ultralytics/YOLO11 y Ultralytics/YOLO26, redes de deteccion de objetos de una etapa. El repositorio organiza los experimentos en carpetas versionadas: E04 (solo huecos, YOLO11n), E06 (modelo unificado de tres clases entrenado con pseudo-etiquetas cruzadas), E07 (detector de productos sobre SKU-110K, YOLO11n), E09 (candidato a detector de huecos orientado a CPU con YOLO26n), E20 (tres clases, huecos aprendidos de etiquetas humanas, en produccion), E21 (solo productos, entrenado y ejecutado a 1024 px), E22 (receta de E20 con una convencion de huecos y mas etiquetas) y E23 (solo huecos, especializado y no apto para produccion).

El entrenamiento utiliza imagenes de SKU-110K junto con pseudo-etiquetado cruzado entre conjuntos de datos; los pesos se distribuyen unicamente como `best.pt` y no se documenta el numero de tokens, epocas ni la composicion exacta del dataset en la informacion disponible. No se mencionan tecnicas de RLHF ni DPO; las innovaciones reseñables son el esquema unificado de tres clases (SKU 0: `Empty-Space`, 1: `Reduced`, 2: `object`), las reglas de umbral diferenciado por clase (`conf=0.18` para huecos y `0.25` para productos) y la version E22 con una convencion de huecos mas estricta y mejor precisión de caja.

## Capacidades

- Deteccion de productos individuales en estanterias densamente pobladas (`object`).
- Deteccion de huecos o posiciones vacias (`Empty-Space`) y de posiciones parcialmente agotadas (`Reduced`).
- Versionado de experimentos con seleccion de checkpoint segun el objetivo (productos, huecos o ambos).
- Ejecucion en GPU y CPU segun la variante (E09 con YOLO26n orientada a CPU).
- Inferencia a 640 px por defecto y a 1024 px en las variantes especializadas de productos (E21).
- Integracion directa con Ultralytics YOLO y descarga via `huggingface_hub`.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, matematicas, vision generativa ni tool calling.

## Casos de uso

- Monitorizacion continua de estanterias en tienda: desplegar E20 con `conf=0.18` para huecos y `0.25` para productos, y disparar alertas de reposicion cuando aparezcan clases `Empty-Space` o `Reduced` de forma sostenida.
- Control de planogramas y cumplimiento de exhibicion: usar E21 a 1024 px para obtener las cajas de producto mas precisas y comparar ocupacion frente al planograma esperado.
- Inventario automatico por conteo de productos: con las cajas de E21 o E07, contar instancias `object` por imagen y agregar por estanteria, reduciendo el conteo manual.
- Deteccion de huecos en vitrinas refrigeradas: usar E22, que presenta el mejor AP50 en huecos de enfriador (0.261) entre los modelos disponibles, aunque con menor rendimiento que E20 en ese nicho.
- Auditoria de disponibilidad en cabeceras y lineales: usar E23 como especialista de huecos en investigacion o en combinacion con un detector de productos independiente.
- Despliegue en dispositivos embebidos o sin GPU: emplear E09 (YOLO26n orientado a CPU) cuando la latencia no sea critica.
- Generacion de alertas de falsa rotura de stock: analizar la tasa de falsas alarmas (23.6% en E20 y 9.7% en E06) para calibrar la politica de alertas y evitar reabastecimientos innecesarios.

## Benchmarks y rendimiento

Huecos (`Empty-Space`), confianza 0.25, sobre 401 fotos de SKU-110K con etiquetas humanas no usadas en entrenamiento:

| Checkpoint | Recall de region | Falsa alarma | Precision de region | Box AP50 | Huecos en enfriador AP50 |
|---|---:|---:|---:|---:|---:|
| E06 | 0.141 | 9.7% | 0.881 | 0.196 | 0.055 |
| E20 | 0.343 | 23.6% | 0.787 | 0.370 | 0.311 |
| E22 | 0.406 | 33.3% | 0.725 | 0.426 | 0.261 |
| E23 (solo huecos) | 0.433 | 45.8% | 0.737 | 0.445 | no medido |

Productos (`object`):

| Checkpoint | Fotos de test | AP50 | AP50-95 |
|---|---|---:|---:|
| E06 | SKU-110K val, copias a 640 px | 0.892 | 0.540 |
| E20 | SKU-110K val, copias a 640 px | 0.879 | 0.511 |
| E22 | SKU-110K val, copias a 640 px | 0.880 | 0.511 |
| E07 a 640 | SKU-110K val, fotos originales | 0.899 | 0.549 |
| E21 a 1024 | SKU-110K val, fotos originales | 0.930 | 0.589 |

Nota del autor: las filas solo deben compararse cuando comparten las mismas fotos de test. Las variantes E21 y E07 se evaluan sobre las fotos originales y no son directamente comparables con las copias a 640 px.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; los checkpoints son YOLO11n y YOLO26n (variantes "n", las mas ligeras), orientados a ejecucion en GPU de consumo y CPU.
- GPU recomendadas: no especificadas. Por el tipo de red y el tamano "n", son razonables tarjetas de consumo (RTX 3060 o superiores) y, para los modelos E21 a 1024 px, GPUs con al menos 8 GB de VRAM; no hay datos oficiales que lo confirmen.
- Cabe en GPU de consumo: si, segun el tipo de modelo (familia YOLO "n").
- Opciones de despliegue: libreria Ultralytics (`YOLO(weights).predict(...)`), con `imgsz=640` por defecto y `max_det=1000` recomendado para estanterias densas; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplica a deteccion de objetos).
- Latencia y throughput estimados: no disponibles. El autor menciona que E21 a 1024 px consume aproximadamente el doble de tiempo de GPU que los modelos a 640 px.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Mejor AP50 productos | Licencia |
|---|---|---|---|---|---|
| ShelfSense E20 (produccion) | YOLO multitarea | no disponible | no aplica | 0.879 | AGPL-3.0 |
| ShelfSense E21 | YOLO solo productos a 1024 px | no disponible | no aplica | 0.930 | AGPL-3.0 |
| ShelfSense E23 | YOLO solo huecos | no disponible | no aplica | no aplica (no detecta productos) | AGPL-3.0 |
| Ultralytics/YOLO11 | Modelo base | no disponible en la informacion | no aplica | no disponible | AGPL-3.0 |

No se han proporcionado datos de otros modelos comparables de deteccion de estanterias en la informacion disponible.

## Limitaciones y advertencias

- Los pesos se entrenaron con imagenes de SKU-110K, cuyo uso esta restringido a fines academicos y no comerciales; hay que revisar los terminos del conjunto de datos antes de cualquier uso comercial.
- La licencia del repositorio es AGPL-3.0, con las obligaciones de copyleft que implica para productos derivados.
- E20, el modelo en produccion, tiene una tasa de falsas alarmas del 23.6%, considerablemente superior al 9.7% de E06; el autor recomienda umbrales diferenciados por clase.
- E23 no detecta productos y no debe usarse como sustituto de E06 o E20.
- E21 requiere `imgsz=1024` y duplica el coste computacional respecto a los modelos a 640 px.
- E22 es mas debil en huecos de enfriador que E20.
- No se documentan sesgos, limites de idioma (no aplica) ni riesgos de alucinacion en deteccion; el riesgo principal es el de falsos positivos y falsos negativos en condiciones de iluminacion y densidad no representadas en SKU-110K.
- La fecha de creacion del repositorio (16 de diciembre de 2026) y la escasez de likes (1) indican un proyecto joven con poca validacion externa.
- No hay datos sobre cuantizacion, latencia ni tamaños de archivo concretos, por lo que las decisiones de despliegue deben verificarse empiricamente.

## Enlaces

- Hugging Face: https://huggingface.co/the-ones-ai/shelfsense
- Modelo base Ultralytics/YOLO11: https://huggingface.co/Ultralytics/YOLO11
- Dataset SKU-110K: no disponible en la informacion proporcionada
- Repositorio Ultralytics: no disponible en la informacion proporcionada
- Papers, blogs o demos adicionales: no disponibles en la informacion proporcionada
