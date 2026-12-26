# Suxilan/CoVisGeo

## Resumen

CoVisGeo-L es un par de codificadores (dual-encoder) preentrenados para geo-localizacion directa de imagen a vista satelite (ground-to-satellite): dada una foto a pie de calle, recupera la tesela satelital correspondiente de entre una galeria de 951 imagenes. Lo publica el autor Suxilan (equipo encabezado por Xulei Shi) junto al repositorio de codigo CoVisGeo y el paper asociado "CoVisGeo: 3D Co-Visibility-Aware Ground-to-Satellite Geo-Localization" (2026).

El modelo se apoya en un backbone DINOv2 ViT-L/14 con entradas de 518 x 518 pixeles y se distribuye como pesos en un unico fichero `covisgeo-large.safetensors` de 2.4 GB dentro del repositorio de Hugging Face. La relevancia practica esta en que resuelve una tarea de recuperacion visual cross-view (dominios con perspectiva y escala muy distintas) que suele requerir pipelines especificos y modelos de vision grandes; aqui se ofrece un checkpoint listo para inferencia y evaluacion con licencia MIT.

No es un modelo generativo: no produce texto, codigo ni razonamiento; es un extractor de embeddings para recuperacion. El pipeline de Hugging Face no esta declarado en la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dual-encoder sobre DINOv2 ViT-L/14 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 518 x 518 px) |
| Tipos de cuantizacion | no disponible (los pesos publicados son FP32 segun la evaluacion) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors (`covisgeo-large.safetensors`) |

## Arquitectura y entrenamiento

CoVisGeo-L es un dual-encoder de imagenes para recuperacion imagen-a-imagen: dos ramas que comparten arquitectura de backbone DINOv2 ViT-L/14 procesan la consulta (foto a pie de calle) y la galeria (teselas satelitales), y cada una produce un embedding que se compara por similitud para recuperar el candidato mas cercano. El nombre del articulo indica un enfoque "3D co-visibility-aware", es decir, utilizar informacion de co-visibilidad espacial entre vistas como senal supervisada en el entrenamiento.

El entrenamiento se ha realizado sobre el dataset University-1652, orientado a geo-localizacion cross-view en entornos universitarios. El repositorio incluye instrucciones de evaluacion que desactivan xFormers (`XFORMERS_DISABLED=1`), lo que sugiere una implementacion en PyTorch con atencion de DINOv2. No se han publicado en la informacion disponible el numero de tokens/imagenes totales, la composicion del dataset de mezcla ni si hubo etapas de ajuste fino adicionales (RLHF, DPO o similares), por lo que esos datos deben considerarse no disponibles.

## Capacidades

- Recuperacion de imagenes por similitud visual: genera embeddings de consulta y de galeria comparables.
- Geo-localizacion cross-view, concretamente mapeo ground-to-satellite: dada una imagen a ras de suelo, devuelve las teselas satelitales mas cercanas.
- Representacion visual mediante DINOv2 ViT-L/14 a resolucion 518 x 518 pixeles.
- Extraccion de features para tareas de recuperacion general (image retrieval) apoyadas en el backbone DINOv2.
- Evaluacion integrada en el repositorio mediante script `python -m covisgeo.retrieve` con salida CSV y metricas (`--evaluate`).
- No dispone de generacion de texto, codigo, math, tool calling, agentes ni capacidades de audio.

## Casos de uso

- Localizacion de fotografias historicas o de campo: dadas fotos sin metadatos, el modelo recupera las teselas satelitales mas probables para asignar una zona geografica aproximada sin depender de GPS.
- Geolocalizacion de imagenes en alojamientos colaborativos o redes sociales: filtrar imagenes subidas por usuarios frente a una galeria satelital propia y marcar candidatas para revision humana.
- Validacion de cobertura cartografica: comparar imagenes a pie de calle con la galeria de satelites para detectar zonas donde el inventario satelital esta desactualizado o falta.
- Control de calidad en datasets de teledeteccion: usar el modelo para emparejar automaticamente pares ground-satellite y eliminar duplicados antes de entrenar otros modelos.
- Gestion de activos en movilidad o inspeccion de infraestructuras: asociar fotografias tomadas desde vehiculo o dron a teselas satelitales del entorno para su indexacion posterior.
- Investigacion en vision cross-view: punto de partida reproducible (checkpoint MIT + codigo) para comparar variantes de backbone DINOv2 o tecnicas de co-visibilidad sobre University-1652.
- Recuperacion visual general en aplicaciones internas: el backbone DINOv2 ViT-L/14 a 518 x 518 permite reutilizar los embeddings para busqueda de imagenes por similitud en otros dominios con ajuste fino ligero.

## Benchmarks y rendimiento

Resultados publicados en la model card: recuperacion ground-to-satellite en University-1652 (2.579 consultas frente a 951 teselas satelitales de galeria, evaluacion en una sola GPU en FP32).

| Modelo | Backbone | Entrada | R@1 (%) | R@5 (%) | R@10 (%) | AP (%) |
|---|---|---|---:|---:|---:|---:|
| CoVisGeo-L | DINOv2 ViT-L/14 | 518 x 518 | 31,68 | 58,08 | 68,98 | 37,83 |

No se han publicado en la informacion disponible resultados de benchmarks frente a modelos comparables (solo se recoge la tabla propia del modelo).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repositorio pesa 2.4 GB, consistente con un ViT-L/14 en precision FP32; la evaluacion oficial se ejecuto en una sola GPU en FP32, sin detallar modelo de GPU.
- GPU recomendadas: no disponible en la informacion; por tamano del backbone, tarjetas con al menos 16 GB de VRAM (RTX 4090, A100, H100) son compatibles, aunque no hay cifras publicadas que lo confirmen.
- Cabe en GPU de consumo: previsiblemente en RTX 4090 o superiores; no disponible para modelos de gama baja sin cuantizar.
- Opciones de despliegue: ejecucion directa con el repositorio CoVisGeo (`covisgeo.retrieve`), con `XFORMERS_DISABLED=1`; no se documentan recetas para vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a LLM).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Entrada | University-1652 R@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CoVisGeo-L | Dual-encoder DINOv2 ViT-L/14 | 518 x 518 | 31,68 (%) | MIT | Pesos en Hugging Face + codigo en GitHub |
| Alternativas cross-view publicas | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han encontrado en la informacion proporcionada modelos comparables con cifras verificadas bajo la misma configuracion de evaluacion (2.579 consultas vs. 951 teselas, FP32), por lo que la comparativa queda limitada al resultado propio.

## Limitaciones y advertencias

- Tarea: es un modelo de recuperacion, no genera texto; no debe usarse como LLM ni para tareas fuera de vision.
- Evaluacion muy acotada: los resultados se presentan solo sobre University-1652, un dataset de campus universitarios; el comportamiento en entornos urbanos densos, rurales o con imagenes nocturnas no esta documentado.
- R@1 de 31,68 % y AP de 37,83 %: el rendimiento es modesto, por lo que en produccion conviene usar R@5/R@10 o combinarlo con heuristicas adicionales y revision humana.
- Sesgo de dominio: el backbone DINOv2 y el dataset de entrenamiento condicionan la respuesta a condiciones de iluminacion, estacion, angulo y resolucion distintas de las del dataset original.
- No se especifican sesgos geograficos ni demograficos en la informacion disponible; dado que el entrenamiento se limita a University-1652, es esperable un sesgo hacia arquitectura y vistas similares.
- Riesgo de falsos positivos en recuperacion visual: la galvanizacion de teselas visualmente parecidas (entornos homogeneos) puede producir emparejamientos incorrectos.
- Licencia MIT: permite uso comercial y modificacion, pero debe conservarse el aviso de copyright y la atribucion; el codigo del repositorio debe verificarse para confirmar que comparte licencia.
- Estado del repositorio: creado el 23 de diciembre de 2026, sin descargas ni likes en la informacion disponible; no hay evidencia de mantenimiento ni soporte comunitario.
- Dependencia del codigo externo: la inferencia requiere el repositorio CoVisGeo (`covisgeo.retrieve`) y la variable `XFORMERS_DISABLED=1`; no hay pipeline nativo de Hugging Face declarado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suxilan/CoVisGeo
- Codigo: https://github.com/Suxilan/CoVisGeo
- Pagina del proyecto: https://suxilan.github.io/CoVisGeo/
- Runtime/entorno de metricas: https://github.com/Suxilan/GeoMetricLab
- Dataset University-1652: no disponible (referenciado en la model card sin URL directa)
