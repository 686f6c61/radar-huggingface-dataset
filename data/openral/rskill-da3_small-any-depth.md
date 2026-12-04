# OpenRAL/rskill-da3_small-any-depth

## Resumen

rskill-da3_small-any-depth es un paquete de despliegue (un "rSkill" del ecosistema OpenRAL) que envuelve el modelo Depth Anything 3 en su variante small, desarrollado por Depth Anything y empaquetado por OpenRAL. Su funcion es actuar como estimador de profundidad monocular para sistemas de SLAM visual en robots que no disponen de lidar. Recibe un unico fotograma RGB y devuelve un mapa de profundidad junto con una estimacion propia de los parametros intrinsecos de la camara, que despues se fusionan en cuVSLAM y nvblox para obtener odometria y una rejilla de ocupacion navegable.

El modelo subyacente es DA3-SMALL, un transformer de estimacion de profundidad monocular de la familia Depth Anything 3 (arXiv 2511.10647). Los pesos se distribuyen sin modificar respecto al modelo original, con empaquetado adicional de OpenRAL. La relevancia practica reside en que permite a robots con una sola camara RGB, sin sensor de distancia, construir un mapa de navegacion aproximado, a cambio de asumir que la salida es relativa y no metrica.

El paquete esta pensado para ejecucion en tiempo real en hardware modesto: segun mediciones del autor, ocupa unos 558 MiB de VRAM y ofrece latencias de 75 a 94 ms por fotograma en una GPU de portatil RTX 5070, lo que lo hace viable en robots de bajo coste. La licencia es Apache-2.0 tanto en pesos como en codigo y empaquetado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Depth Anything 3 (DA3-SMALL), estimador de profundidad monocular basado en transformer |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa un unico fotograma RGB por inferencia) |
| Tipos de cuantizacion | bf16 (pesos en fp32 con autocast bf16); no se documentan otras |
| Idiomas soportados | en (la model card declara ingles; la tarea es de vision, no linguistica) |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible (runtime PyTorch; pesos del modelo upstream DA3-SMALL) |

## Arquitectura y entrenamiento

El modelo subyacente es Depth Anything 3 en su variante small, un estimador de profundidad monocular descrito en el articulo arXiv 2511.10647. La informacion proporcionada no detalla la arquitectura interna concreta (tipo de backbone, numero de capas o mecanismos de atencion), por lo que no es posible describirla con mayor precision. El paquete de OpenRAL no modifica los pesos: se limita a envolver el modelo upstream fijado en el commit e08cab65ca0ec38e7826075418411ab90cab4da3.

El empaquetado se ejecuta mediante un sidecar en PyTorch (familia da3) que carga el modelo y expone un servidor en el puerto 5771. La inferencia usa pesos en fp32 con autocast bf16 y un `process_res` de 504 pixeles. No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, dado que se trata de un modelo de vision y no de lenguaje. Tampoco se documentan innovaciones tecnicas especificas mas alla de la propia familia Depth Anything 3.

## Capacidades

- Estimacion de profundidad monocular a partir de un unico fotograma RGB, con salida de mapa de profundidad relativo.
- Estimacion propia de los parametros intrinsecos de la camara (`predicts_intrinsics: true`), sin necesidad de mensaje CameraInfo.
- Integracion con SLAM visual monocular: la salida se fusiona con cuVSLAM (odometria RGBD para escala) y nvblox (rejilla de ocupacion y voxeles).
- Funcionamiento en robots sin lidar, usando solo una camara RGB de al menos 320x240.
- Compatibilidad con cualquier robot (`embodiment_tags: ["any"]`) que use el backend PyCuVSLAM.
- No emite acciones ni acciona actuadores: es exclusivamente un proveedor de profundidad.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente perceptivo.

## Casos de uso

- Navegacion de robots sin lidar: una sola camara RGB alimenta el estimador, cuya profundidad se fusiona en cuVSLAM y nvblox para generar un `/map` navegable y odometria, permitiendo a robots de bajo coste desplazarse sin sensor de distancia.
- Robotica de investigacion con hardware minimo: laboratorios que trabajan con plataformas tipo OpenArm o similares pueden anadir percepcion de profundidad sin adquirir camaras estereo ni lidars.
- Prototipado rapido de SLAM monocular: el sidecar se arranca con un unico comando y un manifiesto, lo que facilita experimentar con odometria visual en entornos controlados.
- Fusion multisensorial en tiempo real: gracias a su latencia de 75-94 ms por fotograma, puede integrarse en bucles de control que requieran actualizaciones de mapa a decenas de hercios.
- Despliegue en GPUs de consumo: con 558 MiB de VRAM cabe en portatiles con RTX 4070 o RTX 5070, habilitando pruebas en equipos de sobremesa o portatiles sin servidores dedicados.
- Generacion de mapas de ocupacion aproximados en simulacion: util para validar pipelines de navegacion en MuJoCo u otros simuladores antes de pasar a hardware real.
- Preprocesado para vision por computador: el mapa de profundidad relativo puede servir como entrada a otros modulos (deteccion, segmentacion) que no requieran escala metrica exacta.

## Benchmarks y rendimiento

El autor publica mediciones de latencia y VRAM (no de calidad de profundidad) realizadas el 2026-11-24 en una RTX 5070 Laptop de 8 GB, con 12 fotogramas por tamano y `process_res` 504:

| Entrada | Raster del modelo | Mediana en caliente | p90 | Primera llamada | VRAM |
|---|---|---|---|---|---|
| 640x480 | 504x378 | 74.7 ms | 145.2 ms | 1325 ms | 558 MiB |
| 1280x720 | 504x280 | 93.7 ms | 131.5 ms | 169 ms | 558 MiB |

Una medicion anterior en una RTX 4070 Laptop situaba el modelo en 0.27 GB y aproximadamente 27 Hz. No se han publicado resultados de benchmarks de calidad (como metricas de error de profundidad) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 558 MiB en bf16 segun medicion del autor; el manifiesto declara `min_vram_gb` de 0.6 GB.
- GPU recomendadas: cabe en GPUs de consumo como RTX 4070 Laptop y RTX 5070 Laptop; no requiere A100 ni H100.
- Cabe en GPU de consumo: si, con amplio margen en cualquier GPU con 1 GB o mas de VRAM.
- Opciones de despliegue: runtime PyTorch con sidecar propio de OpenRAL (`tools/depth_estimator_sidecar.py` y `tools/da3_depth_sidecar.py`) en un entorno virtual aislado `depth-anything-3`, puerto 5771. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: mediana de 74.7 ms (640x480) y 93.7 ms (1280x720); primera llamada de 1325 ms por carga del modelo. Presupuesto declarado de 200 ms por chunk.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| rskill-da3_small-any-depth | Estimador de profundidad monocular (DA3-SMALL empaquetado) | no disponible | no aplica (un fotograma) | Profundidad relativa + intrinsecos | Apache-2.0 | Hugging Face (OpenRAL) |
| rskill-da3metric_large-any-metric_depth-bf16 | Estimador de profundidad metrico (DA3 metric large) | no disponible | no aplica | Profundidad metrica | Apache-2.0 | Hugging Face (OpenRAL) |
| depth-anything/DA3-SMALL | Modelo upstream sin empaquetar | no disponible | no aplica | Profundidad relativa | Apache-2.0 | Hugging Face (depth-anything) |

La alternativa mas directa dentro del propio ecosistema es la variante metrica de OpenRAL, pensada para el mapa de colision del kernel de seguridad, frente a esta version small que solo alimenta el mapa aproximado de SLAM. El modelo upstream DA3-SMALL es la referencia sin el empaquetado de despliegue. No se dispone de datos de rendimiento comparativo entre ellos en la informacion proporcionada.

## Limitaciones y advertencias

- No es metrico: la salida es profundidad relativa (`output: relative`). El pipeline de SLAM la trata como metros aproximados, por lo que el `/map` y la escala de la odometria heredan el error de escala de DA3, y ninguna conversion lo corrige.
- El proveedor rechaza este skill en modo metrico: nunca alimenta el mapa de colision del kernel de seguridad, por lo que no debe usarse para comprobacion de colisiones.
- Los intrinsecos son una estimacion del modelo; nvblox coloca la profundidad a traves del TF de camara del HAL, lo que anade una fuente de error.
- Requiere el backend PyCuVSLAM y una camara RGB de al menos 320x240; no es un modelo de proposito general.
- No emite acciones ni controla actuadores: su uso esta limitado a percepcion.
- Riesgo de alucinacion de profundidad en escenas fuera de distribucion o con iluminacion atipica, no cuantificado en la informacion disponible.
- La model card solo declara ingles como idioma, aunque al ser un modelo de vision el impacto linguistico es irrelevante.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar las condiciones del modelo upstream DA3-SMALL y del codigo `depth-anything-3`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenRAL/rskill-da3_small-any-depth
- Modelo upstream DA3-SMALL: https://huggingface.co/depth-anything/DA3-SMALL
- Articulo Depth Anything 3: https://arxiv.org/abs/2511.10647
- Variante metrica de OpenRAL: https://huggingface.co/OpenRAL/rskill-da3metric_large-any-metric_depth-bf16
