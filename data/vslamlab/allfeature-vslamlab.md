# vslamlab/allfeature-vslamlab

## Resumen

`vslamlab/allfeature-vslamlab` es un repositorio de modelos ONNX empaquetados para el sistema AllFeature-VSLAM, un pipeline de SLAM visual (localizacion y mapeo simultaneos) desarrollado por el proyecto VSLAM-LAB. No se trata de un modelo de lenguaje, sino de una coleccion de extractores de caracteristicas visuales (SuperPoint, ALIKED-n16, RaCo) y emparejadores de caracteristicas basados en LightGlue, junto con un modelo de segmentacion semantica EfficientViT-Seg L1, todos exportados a ONNX para su consumo directo desde el paquete `allfeature`.

El repositorio resuelve un problema especifico de ingenieria: proporcionar artefactos ONNX versionados (etiquetados por release, no por `main`) con sus ficheros `.yaml` asociados que documentan commit de origen, URL de pesos, hash SHA-256, exportador, entradas, salidas y ajustes fijados en el grafo. Cada modelo se ofrece en fp32 y fp16 (pesos y tensores internos; entradas y salidas siempre float32), lo que permite reducir el tamano del despliegue en sistemas embebidos o GPUs con poca memoria.

Es relevante ahora porque los pipelines de SLAM visual basados en aprendizaje profundo estan desplazando a los clasicos (ORB-SLAM) y necesitan artefactos reproducibles y de licencia clara. El repositorio ocupa 1,1 GB y no registra descargas ni likes en el momento de la consulta, lo que indica un proyecto de investigacion en fase temprana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto de redes ONNX: detectores/descriptores de caracteristicas (SuperPoint v1, ALIKED-n16, RaCo+ALIKED), emparejadores LightGlue y segmentador EfficientViT-Seg L1 |
| Parametros totales | No disponible (repositorio con multiples modelos; no se publica el conteo por modelo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelos de vision; resolucion de entrada variable, 512x512 en EfficientViT-Seg) |
| Tipos de cuantizacion | fp32 y fp16 (pesos y tensores internos; entradas y salidas en float32) |
| Idiomas soportados | No aplica (modelos de vision) |
| Licencia | Mixta: SuperPoint v1 bajo Magic Leap Software License Agreement (solo investigacion no comercial); ALIKED-n16 bajo BSD-3-Clause; RaCo y todos los LightGlue bajo Apache-2.0; EfficientViT-Seg segun mit-han-lab/efficientvit |
| Formato de pesos | ONNX (con ficheros sidecar `.yaml` por modelo) |

## Arquitectura y entrenamiento

El repositorio agrupa modelos preentrenados de terceros, no un modelo unico. SuperPoint v1 es un detector y descriptor de puntos clave entrenado con auto-supervision sobre imagenes sinteticas y reales; ALIKED-n16 es un extractor de caracteristicas basado en convoluciones deformables con 16 canales de descriptor; RaCo sustituye la deteccion por keypoints con covarianzas para emparejamiento robusto. LightGlue es un emparejador de caracteristicas basado en transformers que opera sobre los descriptores producidos por los extractores anteriores, y se incluye en variantes para ALIKED, RaCo+ALIKED, SIFT y SuperPoint, ademas de cuatro variantes `L1024` con formas estaticas para 1024 keypoints por lado (`features_static_shapes: true`).

Todos los modelos de caracteristicas se exportaron con `tools/export_features.py` del repositorio AllFeature-VSLAM. No se detallan en la model card el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF/DPO (no aplica a modelos de vision). La innovacion tecnica destacable es el empaquetado reproducible: cada `.onnx` va acompanado de un `.yaml` con commit de origen, URL de pesos, SHA-256, exportador y ajustes fijados en el grafo, y las etiquetas del repositorio coinciden con la version del paquete `allfeature` que los consume (`v1.1.0`, etc.).

## Capacidades

- Deteccion y descripcion de caracteristicas visuales con SuperPoint v1, ALIKED-n16 y RaCo+ALIKED.
- Emparejamiento de caracteristicas entre imagenes con LightGlue para ALIKED, RaCo+ALIKED, SIFT y SuperPoint.
- Variantes `L1024` con formas estaticas para 1024 keypoints por lado, utiles en despliegues con formas fijas.
- Segmentacion semantica online con EfficientViT-Seg L1 (ADE20K, 512x512).
- Ejecucion en fp32 y fp16 con entradas/salidas siempre en float32.
- Integracion directa con el baseline `allfeature` de VSLAM-LAB.
- No soporta generacion de texto, tool calling, agentes ni capacidades multilingues (no es un modelo de lenguaje).

## Casos de uso

- SLAM visual monocular o estereo: el pipeline AllFeature-VSLAM usa los detectores y LightGlue para estimar trayectorias de camara en tiempo real; la disponibilidad de variantes fp16 reduce el consumo de memoria en robots con GPUs integradas.
- Localizacion y mapeo en robotica movil: ALIKED-n16 con LightGlue ofrece emparejamiento robusto entre fotogramas consecutivos y frente a mapas previos, adecuado para navegacion autonoma en interiores.
- Reconocimiento de lugares en vehiculos: los modelos de caracteristicas alimentan el pipeline junto con MegaLoc (repositorio separado `vslamlab/megaloc-models`) para cierre de bucle y relocalizacion.
- Segmentacion semantica en el bucle de SLAM: EfficientViT-Seg L1 a 512x512 permite enmascarar regiones dinamicas o no navegables y mejorar la robustez del seguimiento.
- Despliegue en sistemas embebidos con ONNX Runtime: las variantes fp16 y las formas estaticas `L1024` facilitan la ejecucion en dispositivos con presupuesto de memoria limitado.
- Investigacion reproducible en SLAM: los sidecar `.yaml` con SHA-256 y commit de origen permiten auditar exactamente que pesos se usaron en cada experimento, algo critico para publicaciones comparativas.
- Evaluacion de baselines: el paquete `allfeature` de VSLAM-LAB permite comparar configuraciones de extractores y emparejadores de forma estandarizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio completo ocupa 1,1 GB, pero cada modelo individual (SuperPoint, ALIKED-n16, LightGlue, EfficientViT-Seg L1) es de tamano reducido y cabe holgadamente en GPUs de consumo.
- GPU recomendadas: no se especifican; por el tipo de modelos (redes de vision ligeras en ONNX) son adecuadas GPUs de consumo como RTX 3060/4070/4090, asi como GPUs de datacenter (A100, H100) para procesamiento por lotes.
- Cabe en consumer GPU: si, previsiblemente en cualquier GPU con soporte ONNX Runtime; no se publican requisitos minimos.
- Opciones de despliegue: ONNX Runtime (formato nativo del repositorio); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a modelos de vision).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vslamlab/allfeature-vslamlab | Conjunto ONNX de detectores, emparejadores y segmentador | No disponible | No aplica | Mixta (Apache-2.0, BSD-3-Clause, Magic Leap no comercial) | Hugging Face, 1,1 GB |
| vslamlab/megaloc-models | Reconocimiento de lugares | No disponible | No aplica | No disponible | Hugging Face (repositorio hermano) |
| SuperPoint (magicleap/SuperPointPretrainedNetwork) | Detector y descriptor | No disponible | No aplica | Magic Leap, solo investigacion no comercial | GitHub |
| ALIKED (original) | Detector y descriptor | No disponible | No aplica | BSD-3-Clause | Repositorio original |
| LightGlue (original) | Emparejador de caracteristicas | No disponible | No aplica | Apache-2.0 | Repositorio original |

## Limitaciones y advertencias

- La licencia de SuperPoint v1 (Magic Leap Software License Agreement) restringe su uso a investigacion no comercial; no puede emplearse en productos comerciales sin licencia adicional.
- El repositorio mezcla licencias por fichero; es obligatorio revisar la licencia de cada `.onnx` antes de usarlo en produccion.
- La model card advierte de descargar por etiqueta (tag) y no desde `main`, ya que cada tag corresponde a la version del paquete `allfeature` que lo consume; usar `main` puede provocar incompatibilidades.
- No se publican datos de precision, latencia ni benchmarks, por lo que el rendimiento real en un pipeline SLAM debe medirse en el entorno objetivo.
- Los modelos estan orientados a vision por computador; no sirven para tareas de lenguaje, razonamiento simbolico ni generacion de texto.
- El repositorio no registra descargas ni likes, lo que sugiere un proyecto en fase temprana sin validacion externa amplia.
- No se detalla el sesgo ni el dominio de entrenamiento de los modelos de terceros incluidos; pueden degradarse en condiciones de iluminacion, textura o dominio muy distintas a las de su entrenamiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/vslamlab/allfeature-vslamlab
- AllFeature-VSLAM (GitHub): https://github.com/alejandrofontan/AllFeature-VSLAM
- VSLAM-LAB (GitHub): https://github.com/VSLAM-LAB/VSLAM-LAB
- SuperPointPretrainedNetwork (Magic Leap): https://github.com/magicleap/SuperPointPretrainedNetwork
- EfficientViT (mit-han-lab): https://github.com/mit-han-lab/efficientvit
- MegaLoc models: https://huggingface.co/vslamlab/megaloc-models
