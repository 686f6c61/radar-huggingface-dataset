# OneScience-Group/SatlasPretrain

## Resumen

SatlasPretrain es un modelo de preentrenamiento multitarea para interpretación de imágenes de teledetección a gran escala, desarrollado por el Allen Institute for AI. El modelo emplea un backbone jerárquico de doble flujo (dual-stream) que procesa de forma conjunta imágenes RGB de alta resolución y datos multiespectrales de Sentinel-2, aprendiendo simultáneamente tareas de predicción densa y de clasificación global. Su relevancia radica en que unifica en un único modelo siete tipos de tareas de etiquetado geoespacial, evitando la necesidad de entrenar modelos especializados por tarea.

El repositorio de OneScience-Group/SatlasPretrain es una implementación y adaptación del trabajo original, empaquetada para el ecosistema OneScience con soporte para GPU y DCU (aceleradores de fabricante nacional). Incluye scripts de entrenamiento distribuido, inferencia y evaluación, además de un protocolo de datos en formato NPZ que estandariza la entrada multitarea. El modelo está pensado para investigadores en ciencias de la Tierra y visión por computador aplicada a observación del planeta.

La ficha se basa en la información disponible en el repositorio de Hugging Face y en el paper asociado (arXiv:2211.15660). No se han publicado en esta información pesos entrenados ni resultados de benchmarks específicos del checkpoint, por lo que varios apartados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone jerarquico de doble flujo (dual-stream) para imagenes RGB de alta resolucion y multiespectrales Sentinel-2 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (etiquetas y documentacion) |
| Licencia | apache-2.0 |
| Formato de pesos | PyTorch (.pt); pesos entrenados aun no publicados en el repositorio |
| Framework | PyTorch |
| Entradas | 4 pasos temporales RGB (3 canales, 512x512) y 8 pasos temporales Sentinel-2 (9 canales, 512x512) |
| Tareas soportadas | Segmentacion semantica, regresion, punto, polilinea, poligono, propiedades y clasificacion |
| Datasets de entrenamiento | SatlasPretrain, NAIP, Sentinel-2 |

## Arquitectura y entrenamiento

SatlasPretrain se basa en un backbone jerárquico de doble flujo que procesa en paralelo dos modalidades de imagen: por un lado, imágenes RGB de alta resolución estilo NAIP con 4 pasos temporales y 3 canales a 512x512 píxeles; por otro, imágenes multiespectrales Sentinel-2 con 8 pasos temporales y 9 canales a la misma resolución espacial. Las características de ambos flujos se fusionan para alimentar cabezas de predicción específicas por tarea. El modelo se entrena de forma conjunta en siete tipos de tareas: segmentación semántica, regresión, detección de puntos, polilíneas y polígonos, reconocimiento de propiedades y clasificación de escenas.

El entrenamiento original, descrito en el paper, utiliza el dataset SatlasPretrain, que combina imágenes NAIP y Sentinel-2 con múltiples tipos de etiquetas de teledetección. La implementación de OneScience permite entrenamiento distribuido con `torchrun` (por ejemplo, `--nproc_per_node=8`) y proporciona un protocolo de datos NPZ que preserva la configuración temporal oficial (4 pasos NAIP, 8 pasos Sentinel-2) y las siete especificaciones de etiquetas. El repositorio incluye datos sintéticos de validación (`data/train.npz`, `data/test.npz`) para verificar el flujo de trabajo de entrenamiento, inferencia y evaluación sin necesidad de descargar los datasets completos.

No se detalla en la información disponible el número exacto de tokens o muestras de entrenamiento, la composición completa del dataset ni si se aplicaron técnicas de RLHF o ajuste fino preferencial, algo por otra parte poco habitual en modelos de visión.

## Capacidades

- Segmentación semántica densa sobre imágenes de satélite, útil para mapas de cobertura del suelo y tipos de cultivo.
- Regresión por píxel para variables continuas (por ejemplo, altura de edificios o índices espectrales).
- Predicción de objetos puntuales (puntos de interés, infraestructuras puntuales).
- Predicción de polilíneas (carreteras, ferrocarriles, tendidos eléctricos).
- Predicción de polígonos (edificios, parcelas, instalaciones).
- Reconocimiento de propiedades de objetos (atributos asociados a instancias detectadas).
- Clasificación de escenas a nivel de imagen.
- Fusión multitemporal: procesa conjuntamente 4 pasos de alta resolución y 8 pasos de Sentinel-2.
- Entrenamiento multitarea conjunto de las siete tareas en un único modelo.
- Soporte de entrenamiento distribuido multi-GPU y multi-DCU mediante `torchrun`.
- No soporta tool calling, agentes ni generación de lenguaje: es un modelo de visión por computador, no un LLM.

## Casos de uso

- Cartografía de cobertura del suelo: el modelo segmenta imágenes multitemporales para generar mapas de uso del suelo actualizados, aprovechando la fusión de NAIP y Sentinel-2 para discriminar clases con firmas espectrales similares.
- Monitorización de cultivos: la combinación de 8 pasos temporales Sentinel-2 permite seguir la evolución fenológica de parcelas y clasificar tipos de cultivo a lo largo de la campaña.
- Extracción de infraestructuras viarias: la cabeza de polilíneas detecta carreteras y ferrocarriles, y la de polígonos delimita instalaciones, aeropuertos o plantas energéticas para bases de datos geoespaciales.
- Inventario de edificaciones: la predicción de polígonos y propiedades permite generar huellas de edificios con atributos asociados, útil para catastro y planificación urbana.
- Validación de pipelines de IA4S: los datos sintéticos incluidos permiten comprobar el flujo completo de entrenamiento, inferencia y evaluación antes de escalar a datos reales, reduciendo costes de puesta en marcha.
- Entrenamiento distribuido a escala: con `torchrun` sobre 8 GPUs o DCUs, el modelo puede reentrenarse con datasets propios siguiendo el protocolo NPZ, lo que facilita el ajuste a regiones o sensores específicos.
- Investigación en aprendizaje multitarea: sirve como banco de pruebas para estudiar el equilibrio entre tareas densas (segmentación, regresión) y tareas globales (clasificación) en un mismo backbone.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio indica explícitamente que los resultados sobre datos sintéticos solo sirven para validar el flujo de trabajo de ingeniería y no representan el rendimiento del paper. Los pesos entrenados aún no están publicados en el repositorio, por lo que no es posible reproducir métricas del modelo original a partir de esta ficha.

## Requisitos de hardware

- Se recomienda GPU o DCU para entrenamiento e inferencia; la CPU solo es viable para validación de conectividad con configuraciones pequeñas.
- Usuarios de DCU deben instalar DTK 25.04.2 o superior (o la versión recomendada por OneScience para su clúster).
- Entorno GPU: Python 3.11 con `libstdcxx-ng=12`, `libgcc-ng=12`, `gcc_linux-64=12`, `gxx_linux-64=12`; instalación mediante `pip install onescience[earth-gpu]`.
- Entorno DCU: `pip install onescience[earth-dcu]` tras activar DTK y Conda.
- VRAM estimada: no disponible en la información proporcionada. Dependerá del tamaño del backbone, del lote y de la resolución de entrada (512x512 con 4 y 8 pasos temporales).
- Entrenamiento multi-GPU documentado con 8 procesos (`torchrun --nproc_per_node=8 scripts/train.py`).
- Opciones de despliegue: scripts propios del repositorio (`scripts/train.py`, `scripts/inference.py`, `scripts/result.py`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Entradas | Tareas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SatlasPretrain (OneScience) | Backbone dual-stream multitarea | RGB 4 pasos + Sentinel-2 8 pasos | 7 tareas | apache-2.0 | Repositorio HF con scripts; pesos pendientes de publicación |
| SatlasPretrain (original, AI2) | Backbone dual-stream multitarea | RGB + Sentinel-2 | 7 tareas | no disponible en esta informacion | Paper y dataset publicos |
| Otros modelos de teledeteccion multitarea | no disponible | no disponible | no disponible | no disponible | no disponible |

La información proporcionada no incluye detalles suficientes para comparar parámetros, contexto o rendimiento con alternativas concretas como Prithvi, Clay o Scale-MAE. Se indica "no disponible" en aquellos campos que no pueden verificarse.

## Limitaciones y advertencias

- Los pesos entrenados no están publicados todavía en el repositorio; solo se dispone de scripts y datos sintéticos, por lo que no es posible usar el modelo preentrenado directamente.
- Los resultados sobre datos sintéticos no reflejan el rendimiento real del paper y no deben citarse como métricas del modelo.
- El modelo está diseñado para imágenes de 512x512 con la configuración temporal oficial (4 pasos NAIP, 8 pasos Sentinel-2); desviarse de este protocolo puede degradar el rendimiento.
- Requiere preprocesar los datos reales al formato NPZ descrito, lo que añade complejidad de ingeniería frente a modelos con pipelines estándar.
- La documentación y las etiquetas están en inglés; no hay soporte multilingüe más allá de la documentación.
- Riesgo de sesgo geográfico: el entrenamiento se basa en datos NAIP (Estados Unidos) y Sentinel-2, por lo que la generalización a otras regiones o sensores no está garantizada.
- Aunque la licencia es apache-2.0, conviene verificar las condiciones de los datasets subyacentes (NAIP, Sentinel-2, SatlasPretrain) para uso comercial.
- No es un modelo generativo de lenguaje: no soporta tool calling, agentes ni razonamiento multi-paso textual.
- El soporte para DCU requiere versiones específicas de DTK y del paquete OneScience, lo que puede limitar la portabilidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OneScience-Group/SatlasPretrain
- Paper SatlasPretrain: https://arxiv.org/abs/2211.15660
- Entorno OneCode: https://web-2069360198568017922-iaaj.ksai.scnet.cn:58043/home
- Índice de paquetes OneScience: http://mirrors.onescience.ai:3141/pypi/simple/
- Allen Institute for AI: https://allenai.org/
