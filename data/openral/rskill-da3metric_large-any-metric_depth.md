# OpenRAL/rskill-da3metric_large-any-metric_depth

## Resumen

rskill-da3metric_large-any-metric_depth es un paquete de despliegue (rSkill) publicado por OpenRAL que envuelve el modelo Depth Anything 3 metric large (`depth-anything/DA3METRIC-LARGE`) como estimador de profundidad monocular para robots. No se trata de un modelo nuevo ni reentrenado: OpenRAL no modifica los pesos, solo los empaqueta con un manifiesto, un sidecar de inferencia sobre PyTorch y un contrato de salida (profundidad canónica a distancia focal de 300 px) que el proveedor de percepción convierte a metros usando la focal calibrada de la cámara.

El objetivo es dar a robots sin sensor de profundidad una nube de colisión en el mundo a partir de una única imagen RGB. El modelo estima profundidad métrica desde una sola vista y el pipeline la retroproyecta con la matriz K calibrada de la cámara, de modo que la escala procede de la lente real y no de una predicción del modelo. Es relevante porque permite habilitar percepción 3D en plataformas de bajo coste con solo una cámara RGB calibrada, con un consumo de VRAM medido de unos 2 GB y latencias en torno a 60-80 ms por fotograma.

La arquitectura subyacente es la de Depth Anything 3 (paper arXiv 2511.10647), en su variante métrica large, que predice profundidad canónica a partir de una imagen. El paquete se distribuye con licencia Apache-2.0, en bf16 con autocast sobre pesos fp32, y está pensado para ejecutarse en el runtime PyTorch de OpenRAL mediante ZMQ.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Depth Anything 3 metric (large), estimador de profundidad monocular; detalles internos de la arquitectura no disponibles en la informacion proporcionada |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de una sola imagen RGB) |
| Tipos de cuantizacion | bf16 con autocast sobre pesos fp32 (unico formato documentado) |
| Idiomas soportados | en (etiqueta de idioma del repo; la tarea es de vision, no linguistica) |
| Licencia | Apache-2.0 (pesos y codigo `depth-anything-3`; empaquetado OpenRAL tambien Apache-2.0) |
| Formato de pesos | pesos PyTorch servidos por el paquete `depth-anything-3` (no transformers-native); revision fijada `4010e39f3634a45bc60553321fb49fb760bd594e` |

## Arquitectura y entrenamiento

El modelo subyacente es Depth Anything 3 en su serie métrica (variante large), que predice profundidad canónica desde una sola vista. La salida es profundidad a una distancia focal canónica de 300 px (`canonical_focal_px: 300`); el proveedor de OpenRAL la convierte a metros con la fórmula `metres = mean(fx, fy) * raw / 300`, usando la focal calibrada de la cámara escalada al ráster de procesamiento del modelo. La resolución de procesamiento configurada es `process_res: 504`.

OpenRAL no ha reentrenado ni modificado los pesos: el paquete fija la revisión upstream y añade un sidecar (`tools/da3_depth_sidecar.py`) que crea un entorno Python 3.12 aislado con el paquete `depth-anything-3` y sirve el modelo por ZMQ REQ/REP con msgpack en el puerto 5772. El runtime es PyTorch con dtype bf16. No se dispone de informacion sobre el numero de tokens, la composicion del dataset de entrenamiento ni las tecnicas de alineacion (RLHF/DPO) empleadas en el modelo original.

## Capacidades

- Estimacion de profundidad monocular metrica a partir de un unico fotograma RGB.
- Salida en profundidad canonica (focal fija de 300 px) convertible a metros con la focal calibrada de la camara.
- Integracion con el pipeline de percepcion de OpenRAL: retroproyeccion a nube de puntos en `/openral/cameras/<camera>/points`, mapeada por `octomap_server`.
- Funcionamiento en robots sin sensor de profundidad, siempre que dispongan de una camara RGB calibrada (intrinsecos y montaje declarados) y de al menos 320x240 de resolucion.
- Rectificacion previa del fotograma a una camara pinhole exacta usando el modelo de lente de `CameraInfo`.
- Filtro de autoexclusion del robot sobre la nube generada (el modelo ve el propio brazo).
- No emite acciones ni acciona actuadores: es exclusivamente un proveedor de percepcion.

## Casos de uso

- Robot movil de bajo coste sin LiDAR ni camara de profundidad: el modelo genera una nube de colision a partir de la camara RGB frontal, que `octomap_server` integra en el mapa de vóxeles del kernel de seguridad para evitar obstaculos.
- Manipulacion con brazo robotico en simulacion o en banco: la profundidad estimada permite situar objetos en el espacio 3D cuando no hay sensor de profundidad, aplicando el filtro de autoexclusion para descartar el propio brazo.
- Prototipado rapido en simuladores (Isaac Sim, MuJoCo): el paquete incluye pruebas contra verdad de referencia simulada, lo que permite validar el pipeline de percepcion antes de desplegar hardware.
- Navegacion en interiores con textura suficiente: con latencias de 60-80 ms por fotograma y 2 GB de VRAM, puede ejecutarse en el ordenador de a bordo junto con el resto del stack de control.
- Sustitucion temporal de un sensor de profundidad averiado: al requerir solo una camara RGB calibrada, sirve como respaldo mientras se repara el sensor primario, con la advertencia de que es una estimacion y no una medicion.
- Captura de nubes de puntos para mapeado ligero en plataformas embebidas: la retroproyeccion con la K calibrada y el recorte a `max_range_m` permiten generar mapas de ocupacion en tiempo real con hardware modesto.
- Investigacion en percepcion monocular: el paquete expone el modelo con un contrato claro (profundidad canonica, focal fija) que facilita comparar estimadores y medir error absoluto relativo frente a verdad de referencia.

## Benchmarks y rendimiento

Datos medidos por OpenRAL el 2026-11-24 en una RTX 5070 Laptop (8 GB), 12 fotogramas por tamano, `process_res` 504. La VRAM corresponde al proceso sidecar completo (incluido el contexto CUDA); la latencia es el tiempo de inferencia del servidor.

| Entrada | Raster del modelo | Mediana en caliente | p90 | Primera llamada | VRAM |
|---|---|---|---|---|---|
| 640x480 | 504x378 | 75,9 ms | 107,5 ms | 927 ms | 1988 MiB |
| 1280x720 | 504x280 | 63,6 ms | 72,3 ms | 125 ms | 1988 MiB |

Precision frente a verdad de referencia simulada:

| Entorno | Metrica | Resultado |
|---|---|---|
| Isaac Sim `head_zed` (2026-10-14) | Razon mediana estimacion/verdad, `process_res` 252-1008 | 0,94-1,16 |
| Isaac Sim `head_zed` (2026-10-14) | Error absoluto relativo, `process_res` 504 | 0,13-0,16 |
| Isaac Sim `head_zed` (2026-10-14) | Brazo propio a 0,2-0,45 m | ~0,1 m demasiado lejos |
| MuJoCo OpenArm `head_zed` (2026-11-24) | Razon mediana | 1,95 (frame sin textura, fuera de distribucion; mantenido como xfail estricto) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, etc.) en la informacion disponible; se trata de un modelo de vision y las cifras anteriores son las unicas reportadas por el autor del empaquetado.

## Requisitos de hardware

- VRAM minima declarada: 2,0 GB en bf16 (`min_vram_gb.bf16: 2.0`); medidos 1988 MiB para el proceso sidecar completo en una RTX 5070 Laptop de 8 GB.
- Cabe en GPU de consumo: cualquier GPU con al menos 2-3 GB de VRAM libre (por ejemplo, RTX 3050, RTX 4060, RTX 5070 Laptop) es suficiente.
- GPU de datacenter (A100, H100) no son necesarias para este modelo; el cuello de botella no es el computo sino la integracion con el pipeline de percepcion.
- Despliegue: sidecar propio de OpenRAL (`tools/depth_estimator_sidecar.py` con manifiesto `rskill.yaml`), que crea un entorno Python 3.12 aislado con el paquete `depth-anything-3` y sirve por ZMQ REQ/REP + msgpack en el puerto 5772. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de vision de este tipo).
- Latencia: mediana de 63,6-75,9 ms por fotograma en caliente y p90 de 72,3-107,5 ms; la primera llamada tarda entre 125 y 927 ms por el calentamiento de CUDA. Presupuesto declarado de 150 ms por chunk (`latency_budget.per_chunk_ms`).
- Throughput estimado: aproximadamente 13-16 fotogramas por segundo en la RTX 5070 Laptop segun las medianas medidas.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto/entrada | Licencia | Notas |
|---|---|---|---|---|---|
| rskill-da3metric_large-any-metric_depth (este) | Estimador de profundidad monocular metrico empaquetado | no disponible | 1 imagen RGB, `process_res` 504 | Apache-2.0 | Paquete OpenRAL con sidecar ZMQ; ~2 GB VRAM; 64-76 ms mediana |
| depth-anything/DA3METRIC-LARGE | Modelo upstream de profundidad metrica | no disponible | 1 imagen RGB | Apache-2.0 | Es el mismo modelo sin el empaquetado de OpenRAL; requiere integracion propia |
| Otros estimadores monoculares metricos (por ejemplo, familias Metric3D o ZoeDepth) | Estimadores de profundidad metrica | no disponible | 1 imagen RGB | variable | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de benchmarks comparativos con alternativas en la informacion proporcionada, por lo que la comparacion se limita a la naturaleza del empaquetado y la licencia.

## Limitaciones y advertencias

- Es una estimacion, no una medicion: cristales, superficies sin textura y rangos lejanos pueden situarse mal o no detectarse, y la nube resultante llega a los voxeles del kernel de seguridad (el lanzamiento lo registra como WARN).
- La precision depende de la calibracion de la camara: se usa siempre la K calibrada, nunca una K estimada por el modelo; una calibracion incorrecta desplaza la escala de toda la nube.
- El lanzamiento rechaza el paquete en robots o escenas que ya dispongan de sensor de profundidad o nube de puntos medidos: una estimacion nunca sustituye a una medicion.
- La primera llamada tarda hasta ~1 s por el calentamiento de CUDA; mientras el sidecar no responde, el proveedor no publica nada y el plazo de voxeles del kernel detiene el movimiento.
- En el frame de MuJoCo OpenArm sin textura y a corta distancia la razon mediana estimacion/verdad fue de 1,95 (aproximadamente el doble de lejos), fuera de la distribucion de entrenamiento; el caso se mantiene como xfail estricto.
- El brazo del propio robot a 0,2-0,45 m se lee unos 0,1 m demasiado lejos en Isaac Sim, lo que motiva el filtro de autoexclusion siempre activo.
- El modelo no emite acciones ni acciona actuadores; cualquier uso que dependa de la nube para seguridad debe asumir el error de la estimacion.
- Idioma: la etiqueta del repo es `en`, aunque la tarea es de vision y no linguistica; no se documentan capacidades multilingues.
- Licencia Apache-2.0: permite uso comercial, pero el empaquetado OpenRAL y el codigo `depth-anything-3` deben conservar los avisos de licencia correspondientes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OpenRAL/rskill-da3metric_large-any-metric_depth
- Modelo upstream: https://huggingface.co/depth-anything/DA3METRIC-LARGE
- Paper Depth Anything 3: https://arxiv.org/abs/2511.10647
