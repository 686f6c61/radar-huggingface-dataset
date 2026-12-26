# t8star/GNM-Comfy

## Resumen

GNM-Comfy es un espejo de modelos de terceros distribuido por T8star (usuario t8star) para su uso conjunto con GNM Studio 1.5+ y el nodo ComfyUI_GNM 1.5+. No es un modelo de lenguaje generativo, sino un paquete de activos de reconstruccion facial y de cabeza en 3D: mallas parametricas de cabeza y cuerpo (GNM v4), localizacion facial (GLR v4), prediccion 3D de cabeza (GMR v4), mapeo de expresiones (Expression Mapper v4), deteccion de rostros YuNet y deteccion de cuerpo y pose de OpenCV Zoo. El repositorio ocupa 3,7 GB y contiene 14 archivos repartidos en directorios `v4_0/` y `opencv/`.

Los pesos y configuraciones son copias byte a byte de los originales de Google LLC y del equipo GNM, reorganizadas en la estructura de directorios que esperan las dos aplicaciones cliente. Las cuatro redes LiteRT de reconstruccion se distribuyen como pares `model.tflite` + `metadata.json`, mientras que YuNet y los modelos de OpenCV Zoo se emplean en formato ONNX. El repositorio incluye `SHA256SUMS.txt` y un `manifest.json` con origen, tamano y suma de verificacion de cada activo.

Su relevancia practica es que permite instalar sin conexion un pipeline completo de animacion facial por captura de camara dentro de ComfyUI o GNM Studio, con licencias permisivas (Apache 2.0 y MIT) y sin depender de descargas individuales desde los repositorios de Google. La model card no documenta arquitecturas internas, numero de parametros ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes neuronales ligeras para reconstruccion facial y de cabeza (LiteRT/TFLite y ONNX); arquitecturas internas no documentadas en la model card |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos preentrenados de los repositorios upstream; no se documentan variantes int8/int4) |
| Idiomas soportados | zh, en (etiquetas declaradas en la model card; el modelo en si no procesa texto) |
| Licencia | Apache 2.0 (GNM v4, GLR v4, GMR v4, Expression Mapper v4, OpenCV Zoo) y MIT (YuNet, © 2020 Shiqi Yu) |
| Formato de pesos | `.tflite` (LiteRT), `.onnx`, `.npz` (datos de malla/submodelo) y `.json` (metadatos) |

## Arquitectura y entrenamiento

El repositorio agrega varios modelos independientes que operan en cascada sobre imagen de camara. Los cuatro componentes principales provienen de Google LLC y del equipo GNM en su version v4: GNM v4 aporta la geometria parametrica de cabeza y cuerpo en ficheros `.npz` (incluido un malla especifica para OpenXR), GLR v4 se encarga de la localizacion facial en dos variantes (una red pequena `edge_xxs` y una `vit_large`), GMR v4 realiza la prediccion 3D de la cabeza con columna vertebral ViT-large, y Expression Mapper v4 traduce expresiones faciales al sistema de mallas. Todos ellos emplean LiteRT (anteriormente TFLite) como formato de ejecucion.

Por su parte, la deteccion y el seguimiento corporal se apoyan en modelos de OpenCV Zoo, y la deteccion de rostros individual en entornos monocular con YuNet (ONNX, MIT). La model card no indica numero de tokens de entrenamiento, composicion del dataset, ni tecnicas de alineacion como RLHF o DPO, porque no se trata de un modelo de lenguaje. Tampoco describe innovaciones como decodificacion especulativa o atencion lineal; la unica innovacion operativa documentada es la verificacion por SHA-256 y la agrupacion por manifiesto para reutilizar descargas ya hechas.

## Capacidades

- Reconstruccion 3D de cabeza a partir de una sola camara monocular mediante GMR v4 (ViT-large).
- Reconstruccion 3D de cuerpo y postura mediante GNM v4 y el paquete `body_assets` de OpenCV Zoo.
- Localizacion facial y deteccion de landmarks/rostro con GLR v4 en dos tamanos (`edge_xxs` para recursos limitados, `vit_large` para mayor precision).
- Deteccion de multiples rostros en escena con YuNet, integrada en el nodo GNM para seleccionar el rostro a animar.
- Mapeo de expresiones faciales a mallas de cabeza con Expression Mapper v4.
- Compatibilidad con OpenXR: malla especifica de cabeza `gnm_openxr_head.npz` para integrarla en visores o entornos de realidad extendida.
- Ejecucion en local y sin conexion (modo offline completo desde GNM Studio con el paquete de modelos).
- Reutilizacion de descargas y verificacion de integridad por SHA-256 mediante manifest y lista de sumas.
- Integracion en ComfyUI mediante `extra_model_paths.yaml` y el nodo GNM.

## Casos de uso

- Animacion de avatares en tiempo real dentro de ComfyUI: el nodo GNM puede leer la camara y aplicar la malla de GNM v4 junto con Expression Mapper v4 a un personaje, por lo que cualquier usuario que ya trabaje en ComfyUI puede incorporar seguimiento facial sin montar un servidor adicional.
- Streaming y creacion de contenido con avatar: el pipeline usa `gnm_head.npz` y GLR `edge_xxs` en una sola pasada, por lo que funciona en portatiles con GPU integrada y permite transmitir con avatar animado desde el propio equipo sin subir video a un tercero.
- Previsualizacion de avatares para OpenXR: el archivo `gnm_openxr_head.npz` se exporta en el formato de malla que consumen los visores, de modo que se puede verificar la pose de cabeza antes de publicar en aplicaciones de realidad extendida.
- Revision de croma y rigging: el `body_assets` de OpenCV Zoo detecta esqueleto y postura, por lo que se puede capturar una interpretacion de cuerpo completo y comparar la reconstruccion con la malla para ajustar rigs en produccion.
- Sistemas de seleccion de rostro para grabaciones grupales: YuNet localiza multiples rostros y permite al usuario elegir cual animar antes de procesar; es adecuado en eventos o demos donde hay varios ponentes en camara.
- Investigacion y docencia sobre observacion monocular: al proporcionar los cuatro modelos completos y verificables en un solo repositorio, es posible reproducir experimentos de reconstruccion facial en condiciones controladas sin pedir acceso a los repositorios individuales de Google.
- Integracion en pipelines de video batch: el manifest permite automatizar el despliegue y la verificacion de los activos en servidores, de modo que se puede preparar un archivador de videos con caras animadas reproduciendo los mismos 14 archivos en cada nodo de un cluster.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El consumo depende del modelo seleccionado (GLR `edge_xxs` es el de menor coste y GLR/GMR `vit_large` son los mas exigentes); no se documentan cifras por variante.
- GPU recomendadas: no disponible. El formato LiteRT permite ejecucion en CPU y en aceleradores, pero la model card no indica minimos de GPU ni de acelerador.
- Cabe en GPU de consumo: previsiblemente si en los modelos `edge_xxs`, y con mayor carga en `vit_large`; no se aporta lista de GPUs verificadas.
- Opciones de despliegue: GNM Studio 1.5+ (con modelo offline completo) y ComfyUI via el nodo ComfyUI_GNM 1.5+, con `extra_model_paths.yaml` para apuntar a un directorio existente. No se mencionan vLLM, llama.cpp ni TGI por no ser un modelo de lenguaje.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La model card no cita modelos alternativos de reconstruccion facial monocular ni benchmarks comparativos; las unicas referencias son los propios repositorios upstream de Google.

## Limitaciones y advertencias

- Las predicciones son estimaciones; la propia model card advierte de que las oclusiones, los giros grandes de cabeza, las personas superpuestas y la profundidad monocular pueden producir reconstrucciones que se desvien del movimiento real. Hay que previsualizar antes de exportar.
- No es un modelo de lenguaje ni acepta texto libre como entrada; no tiene sentido valorarlo con metricas como MMLU, HumanEval o GSM8K.
- Los cuatro directorios LiteRT contienen pares `model.tflite` y `metadata.json` que no deben mezclarse ni intercambiarse entre variantes; un desajuste de versiones puede provocar errores de inferencia.
- Licencias heterogeneas: los modelos GNM/GLR/GMR/Expression Mapper v4 y OpenCV Zoo son Apache 2.0, mientras que YuNet es MIT con copyright de Shiqi Yu; hay que conservar los ficheros de licencia al redistribuir.
- El usuario debe disponer de los derechos de las imagenes y videos usados como entrada; la model card lo indica de forma explicita.
- Repositorio sin descargas ni likes, de recien creacion (26 de diciembre de 2026) y montado por un tercero: la procedencia se remienda a una revision concreta de cada upstream de Google, pero conviene verificar el SHA-256 frente al repositorio original antes de confiar en los pesos.
- No se documentan requisitos minimos de hardware ni cifras de latencia, por lo que no es posible garantizar el rendimiento en produccion sin pruebas propias.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/t8star/GNM-Comfy
- Proyecto e instrucciones de instalacion (GitHub): https://github.com/T8mars/Comfyui-GNM-T8
- Pagina de releases del programa: https://github.com/T8mars/Comfyui-GNM-T8/releases/latest
- GNM v4 (Google LLC): https://huggingface.co/google/gnm-v4/tree/8d61589a34a9d2edbaf29a36bf280421f3aab632
- GLR v4 (Google LLC): https://huggingface.co/google/glr-v4/tree/e7139c988ea7c1c6f0fc481fc0a5d7198f0f217a
- GMR v4 (Google LLC): https://huggingface.co/google/gmr-v4/tree/d035e2875e132e7b82924862c5e05974b041364c
- Expression Mapper v4 (Google LLC): https://huggingface.co/google/gnm-expression-mapper-v4/tree/90363294a9c1d3cefc2e983c6ab9e75ae34d178f
- OpenCV Zoo (modelos de cuerpo y pose): https://github.com/opencv/opencv_zoo/tree/48b10fa505aeb51fbd127fc60a5c660040e823b7/models
- YuNet (deteccion de rostros): https://huggingface.co/opencv/face_detection_yunet/tree/3cc26e7f1014a5ee5d74a42acee58bafc9d0a310
- Lista de sumas SHA-256: https://huggingface.co/t8star/GNM-Comfy/blob/main/SHA256SUMS.txt
- Manifest del repositorio: https://huggingface.co/t8star/GNM-Comfy/blob/main/manifest.json
