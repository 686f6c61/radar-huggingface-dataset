# OpenRAL/rskill-depth_pro2_s-any-metric_depth

## Resumen

rskill-depth_pro2_s-any-metric_depth es un paquete de despliegue (rSkill) publicado por OpenRAL que envuelve el modelo Apple Depth Pro 2 en su variante S (24 millones de parametros) como estimador de profundidad metrico monocular. El modelo subyacente, apple/DepthPro2-S, esta desarrollado por Apple Machine Learning Research y descrito en el paper arXiv 2611.26603. La funcion del paquete es proporcionar una alternativa intercambiable a DA3METRIC dentro del runtime de OpenRAL, de forma que un robot sin sensor de profundidad pueda obtener una nube de colision estimada a partir de una unica camara RGB calibrada.

La innovacion clave es que el modelo devuelve profundidad en metros a la resolucion nativa de la imagen de entrada, condicionada por la distancia focal calibrada de la camara (f_px). El checkpoint no incluye cabecera de campo de vision (fov: false en config.json), por lo que nunca adivina la focal: la escala de profundidad depende directamente de la longitud focal real de la lente. Cada fotograma se infiere de forma independiente, sin esperar fotogramas futuros, lo que permite su uso en bucles de control en tiempo real.

Es relevante ahora porque demuestra un patron de empaquetado reproducible (sidecar aislado, pesos fijados por commit, licencia verificada en carga) para modelos de investigacion que no pueden usarse comercialmente. Los pesos son de solo investigacion bajo licencia Apple ML Research Model, y el cargador rechaza su ejecucion sin la variable OPENRAL_ALLOW_NONCOMMERCIAL=1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DINOv3 ViT-S (backbone) + decodificador DPT |
| Parametros totales | 24 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, inferencia por fotograma) |
| Tipos de cuantizacion | bf16 (autocast); no se documentan otras |
| Idiomas soportados | en (etiqueta de idioma del paquete; el modelo no procesa texto) |
| Licencia | apple-amlr (Apple Machine Learning Research Model, solo investigacion) |
| Formato de pesos | pesos originales de Apple (repositorio apple/DepthPro2-S), no re-alojados; runtime PyTorch |
| Kind / rol | depth_estimator / s1 |
| Salida | metric (metros por pixel a resolucion nativa) |
| Resolucion de proceso | nativa (process_res sin definir) |
| Entrada requerida | un stream RGB (minimo 320x240) y su CameraInfo |
| Embodiment | any (cualquier robot con camara RGB calibrada y montaje declarado) |
| VRAM minima | 1.2 GB (a 1280x720) |
| Presupuesto de latencia | 60 ms por chunk |
| Runtime | pytorch (bf16) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de vision con backbone DINOv3 ViT-S de 24 millones de parametros y un decodificador DPT que produce un mapa de profundidad denso. No hay cabecera de campo de vision: la escala metrica se obtiene exclusivamente a partir de la focal calibrada que se le pasa como f_px, de modo que la profundidad y la nube de puntos resultante escalan con la lente real. La inferencia se realiza fotograma a fotograma mediante DepthPro2.infer, sin agregacion temporal ni clips de video.

El paquete OpenRAL no modifica los pesos: los descarga del repositorio de Apple fijados por weights_uri (commit 903a1c1ade918831d138adcc4aedbcc8f4da0078) e instala el paquete depth_pro_2 desde apple-aiml-research/ml-depth-pro-2 en un commit fijado (aa389cbb0b74341664ed663a0966c859905cd6c0) dentro de un entorno virtual aislado. La ejecucion usa autocast en bfloat16, el valor por defecto de la implementacion original en CUDA. No se documentan en la informacion disponible los detalles del dataset de entrenamiento (numero de tokens, composicion, uso de RLHF o DPO), mas alla de la referencia al paper arXiv 2611.26603.

## Capacidades

- Estimacion de profundidad metrica monocular a partir de una unica imagen RGB calibrada.
- Salida en metros por pixel a la resolucion nativa de la entrada, condicionada por la focal f_px.
- Retroproyeccion a nube de puntos de colision del mundo por parte del proveedor de profundidad de OpenRAL.
- Inferencia por fotograma independiente, apta para bucles de control sin espera de frames futuros.
- Integracion como drop-in de DA3METRIC en DeployRuntime.estimated_depth_camera mediante configuracion YAML.
- Funcionamiento en cualquier robot con camara RGB calibrada (embodiment: any).
- No emite acciones ni acciona actuadores: es exclusivamente un estimador de profundidad.
- No soporta tool calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No soporta vision de alto nivel, audio ni modo de razonamiento.

## Casos de uso

- Navegacion de robots sin sensor de profundidad: el modelo genera una nube de colision estimada a partir de la camara RGB frontal, permitiendo evitar obstaculos en plataformas de bajo coste que carecen de LiDAR o camara estereo. Es adecuado por su latencia de 13,5 ms a 640x480 y su VRAM de 560 MiB.
- Sustitucion de DA3METRIC en pipelines existentes: al ser un drop-in del mismo slot (estimated_depth_rskill en el YAML de runtime), permite comparar ambas estimaciones sin reescribir el codigo del proveedor de profundidad.
- Procesamiento en tiempo real en hardware de consumo: con 1,2 GB de VRAM a 1280x720 cabe en GPU de portatil (medido en una RTX 5070 Laptop de 8 GB), lo que habilita prototipos de robotica en estaciones de trabajo modestas.
- Investigacion en percepcion monocular metrica: util para reproducir resultados del paper Depth Pro 2 y evaluar la sensibilidad de la escala de profundidad al tamano de entrada (se observo un ratio estimacion/ray-cast de 2,70 a resolucion nativa y de 3,80 / 1,30 al reescalar 2x / 4x).
- Captura de geometria de escena en entornos controlados: para reconstruccion aproximada de superficies en laboratorio con camaras calibradas, siempre que se valide la precision con verdad de referencia dentro de la distribucion.
- Docencia y experimentacion con licencias de investigacion: el gate OPENRAL_ALLOW_NONCOMMERCIAL=1 hace explicito el uso solo de investigacion, lo que resulta adecuado para cursos y trabajos academicos que no derivan en producto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, al no tratarse de un modelo de lenguaje. Los unicos datos medidos son de latencia, memoria y precision frente a simulador:

| Medicion | Entrada 640x480 | Entrada 1280x720 |
|---|---|---|
| Latencia mediana en caliente | 13,5 ms | 33,0 ms |
| p90 | 18,7 ms | 35,1 ms |
| Primera llamada | 698 ms | 51 ms |
| VRAM (proceso completo) | 560 MiB | 1140 MiB |

Precision frente a verdad de referencia en simulador (MuJoCo OpenArm head_zed, f_px 240, 24-11-2026): ratio mediano estimacion/ray-cast de 2,70 a 480x270 nativo, 3,80 al reescalar 2x y 1,30 al reescalar 4x. La escena es una mesa sin textura a 0,4-0,6 m, fuera de la distribucion del modelo. No existe medicion con verdad de referencia dentro de la distribucion.

## Requisitos de hardware

- VRAM estimada: 560 MiB a 640x480 y 1140 MiB a 1280x720 (bf16); el minimo declarado es 1,2 GB.
- GPU recomendadas: cualquier GPU CUDA con al menos 2 GB de VRAM; medido en RTX 5070 Laptop (8 GB). A100 y H100 son sobredimensionadas para este modelo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna con 2 GB o mas.
- Opciones de despliegue: sidecar propio de OpenRAL (tools/depth_estimator_sidecar.py y tools/depth_pro2_sidecar.py) con runtime PyTorch; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de vision).
- Latencia y throughput: mediana de 13,5 ms a 640x480 y 33,0 ms a 1280x720; la primera llamada incluye arranque del sidecar (698 ms a 640x480).
- La memoria crece con la resolucion porque el modelo opera a la resolucion nativa de la entrada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Salida | Licencia | Uso comercial |
|---|---|---|---|---|---|
| rskill-depth_pro2_s-any-metric_depth (este) | 24 M | no aplica (por fotograma) | profundidad metrica | apple-amlr | no |
| rskill-da3metric_large-any-metric_depth-bf16 | no disponible | no aplica | profundidad metrica | no disponible (comercial segun la model card) | si |
| apple/DepthPro2-S (upstream) | 24 M | no aplica | profundidad metrica | apple-amlr | no |

La alternativa directa citada por el autor es rskill-da3metric_large-any-metric_depth-bf16, descrita como el modelo por defecto y de uso comercial para el mismo slot. No se dispone de datos de parametros ni de rendimiento de DA3METRIC en la informacion proporcionada.

## Limitaciones y advertencias

- Pesos de solo investigacion: el cargador rechaza su ejecucion sin OPENRAL_ALLOW_NONCOMMERCIAL=1; la licencia apple-amlr prohibe productos comerciales, es revocable y exige conservar la licencia y su aviso en cualquier redistribucion.
- Precision no validada: no existe medicion con verdad de referencia dentro de la distribucion; el ratio de 2,70 en simulador indica un sesgo de escala notable en escenas fuera de distribucion. No debe usarse para comprobacion de colisiones hasta disponer de esa validacion.
- Sensibilidad al reescalado: la escala de profundidad cambia con el tamano de entrada (2,70 / 3,80 / 1,30 segun factor), en linea con la advertencia del modelo original.
- Cielo y superficies lejanas devuelven profundidades no finitas o de escala kilometrica; el proveedor las pone a cero o las recorta en max_range_m.
- Dependencia de la calibracion: sin CameraInfo correcta y focal real, la nube de puntos queda mal escalada, ya que el modelo no estima el campo de vision.
- Se rechaza junto a cualquier sensor de profundidad medido, segun las reglas del slot DA3METRIC.
- Requiere al menos 320x240 de resolucion de entrada.
- Alucinacion en el sentido de geometria plausible pero incorrecta: al ser un estimador, la salida es una estimacion, no una medicion.
- No procesa texto ni soporta tool calling, agentes o razonamiento multi-paso.

## Enlaces

- Hugging Face: https://huggingface.co/OpenRAL/rskill-depth_pro2_s-any-metric_depth
- Modelo upstream: https://huggingface.co/apple/DepthPro2-S
- Paper: https://arxiv.org/abs/2611.26603
- Repositorio de codigo: https://github.com/apple-aiml-research/ml-depth-pro-2
- Skill alternativa comercial: https://huggingface.co/OpenRAL/rskill-da3metric_large-any-metric_depth-bf16
