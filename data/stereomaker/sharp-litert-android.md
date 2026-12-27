# StereoMaker/SHARP-litert-android

## Resumen

SHARP LiteRT for Android es una derivada no oficial de SHARP, el modelo de Apple que genera una escena de 3D Gaussian Splatting (3DGS) completa a partir de una unica fotografia. La version de StereoMaker reempaqueta el modelo original en nueve submodelos LiteRT/TFLite cuantizados para ejecutarse integramente en un telefono Android, con las etapas pesadas en GPU, en un tiempo declarado de entre 30 y 95 segundos. El pipeline es image-to-3d: entrada de imagen, salida de un fichero PLY estandar con 1.179.648 gaussianas en dos capas de 768 x 768.

El modelo base es apple/Sharp, un transformer de vision con encoder de parches ViT, fusion multi-escala y decoders de profundidad y de gaussianas, del que aqui solo se distribuyen pesos cuantizados a 8 bits en formato TFLite. La relevancia practica es que permite single-image-to-3d en movil sin ONNX Runtime ni servidor: un ZIP de 624 MB (714 MB descomprimido) contiene los nueve ficheros y un script de referencia en Python que reproduce el pipeline completo en CPU de PC.

La licencia es apple-amlr (Apple Machine Learning Research Model License), restringida a investigacion y uso no comercial. El proyecto es no oficial y no esta afiliado ni respaldado por Apple. Es una publicacion muy reciente (24 de diciembre de 2026) con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de 9 submodelos LiteRT/TFLite: encoder ViT de imagen, patch encoder ViT en 4 bloques de capas, modulo de fusion multi-escala y decoders de profundidad y de gaussianas |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; resolucion de entrada 1536 x 1536, parches de 384 x 384 |
| Tipos de cuantizacion | 8 bits (encoders cuantizados de fp32 en v2); v1 incluia encoder de imagen a 4 bits y patch encoder derivado de pesos redondeados a 4 bits |
| Idiomas soportados | no disponible (modelo de imagen, sin componente textual) |
| Licencia | apple-amlr (Apple Machine Learning Research Model License), solo investigacion, no comercial |
| Formato de pesos | TFLite/LiteRT (.tflite) dentro de sharp_litert_v2.zip; salida PLY de 3DGS |

## Arquitectura y entrenamiento

El pipeline consta de nueve ficheros TFLite con tensores float32 en orden NHWC. El encoder de imagen procesa la foto completa y devuelve 577 x 1024 tokens; el patch encoder (`part0_6`) se ejecuta una vez por parche y las capas 6 a 24 se reparten en tres submodelos (`part6_12`, `part12_18`, `part18_24`) con la misma forma de entrada y salida. El modulo `merge` recompone los mapas espaciales (24, 48, 96, 192 y 384 de resolucion) y los decoders `decoder`, `head` y `finish` producen disparidad y los atributos de las gaussianas. La entrada se escala a 1536 x 1536 y se trocea en parches de 384 x 384 en tres escalas: configuracion de 21 parches (mas rapida) o 35 parches (la del SHARP original, con solape y mayor precision de profundidad).

Los modelos `decoder`, `head` y `finish` se ejecutan en GPU; `encoder`, `merge` y parte del resto pueden ir en CPU. Hay dos detalles de implementacion relevantes: las entradas de `decoder` y `head` se multiplican por 64 y las de `finish` por 16 (y se dividen las salidas) para preservar precision en media precision en ciertas GPU, y `head` se trocea en teselas de 128 x 128 con 4 pixeles de solape, resultado numericamente equivalente al procesamiento completo. La cuantizacion v2 rehace la cuantizacion a 8 bits desde los pesos fp32 originales, corrigiendo el error de 4 bits presente en la v1. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO, ya que esta ficha deriva de un modelo ya entrenado por Apple.

## Capacidades

- Generacion de una escena 3D Gaussian Splatting completa desde una unica imagen (single-image-to-3d).
- Estimas de profundidad en dos capas y composicion de 1.179.648 gaussianas (2 x 768 x 768) con posicion, color sRGB, opacidad, escala y rotacion.
- Salida en PLY estandar de 3DGS en coordenadas de camara (x derecha, y abajo, z adelante).
- Inferencia completamente local en Android, sin conexion ni servidor, con etapas pesadas en GPU mediante LiteRT.
- Dos modos de calidad: 21 parches (mas rapido) y 35 parches (misma estructura de ficheros, mas precision de profundidad).
- Ejecucion tambien en CPU, tanto en Android como en PC (script `run_sharp.py`).
- No dispone de tool calling, agentes, capacidades multilingues, vision por texto ni modo thinking.

## Casos de uso

- Captura de objetos en movil para estudios de investigacion: el usuario fotografia un objeto y obtiene un PLY de 3DGS en 30-95 segundos, util para datasets de investigacion en reconstruccion 3D monoculo.
- Realidad aumentada experimental no comercial: el PLY generado puede cargarse en un visor Android de 3DGS para superponer objetos reconstruidos sobre la camara.
- Prototipado de pipelines de reconstruccion: `run_sharp.py` sirve de referencia en PC para validar entradas, escalados y tiling antes de portar la logica al dispositivo.
- Comparacion de esquemas de cuantizacion: los ficheros v1 y v2 permiten medir el efecto de cuantizar encoders a 4 frente a 8 bits sobre la calidad visual de las gaussianas.
- Demos offline en ferias o entornos sin red: todo el proceso corre en el telefono, sin depender de servidores.
- Educacion e investigacion en 3DGS: con nine modelos separados y funciones de recompostura en Python plano, es facil aislar cada etapa (parches, fusion, disparidad, composicion) para analisis academico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos numericos del autor son de tiempo: 30 a 95 segundos por imagen en Android y una mejora de 1,7 a 4 veces frente a la version ONNX Runtime (CPU) con 21 parches. El repositorio se actualiza indicando que los 35 parches ofrecen "mayor precision de profundidad", sin cifras de calidad.

## Requisitos de hardware

- Despliegue principal: telefono Android con LiteRT (`ai-edge-litert`) y GPU compatible; los ficheros tambien funcionan en CPU.
- Repo de 1,1 GB; el ZIP v2 pesa 624 MB y ocupa 714 MB descomprimido. Al mantener un solo modelo en memoria a la vez, el pico de memoria es inferior a la suma de los nueve submodelos.
- GPU de PC no requerida: `run_sharp.py` se probo en CPU en Windows con Python 3.12, ai-edge-litert 2.5.0, numpy 2.5.5 y Pillow 13.0.0.
- VRAM estimada: no disponible. En movil es un modelo de inferencia LiteRT, no de GPU de escritorio; no hay datos de consumo de memoria ni de rendimiento por dispositivo.
- Latencia: 30-95 s por imagen en Android segun el dispositivo y el layout (21 o 35 parches). Throughput no disponible.
- Opciones de despliegue: LiteRT (Android), script de referencia en Python con `ai-edge-litert` (PC), y la variante ONNX Runtime de StereoMaker/SHARP-onnx-android para CPU.

## Comparativa con modelos similares

| Modelo | Enfoque | Ejecucion | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| StereoMaker/SHARP-litert-android (v2) | SHARP en LiteRT, 21/35 parches | Android GPU/CPU y PC (CPU) | 8 bits | apple-amlr (no comercial) | Hugging Face, 0 descargas, 0 likes |
| StereoMaker/SHARP-onnx-android | SHARP en ONNX Runtime | Android CPU | no disponible | apple-amlr (derivada) | Hugging Face; 1,7-4 veces mas lento segun el autor con 21 parches |
| apple/Sharp (modelo base) | 3DGS desde una imagen, ViT y decoders | Infraestructura de desarrollo, no movil | fp32 original | apple-amlr | Hugging Face oficial de Apple |

No se dispone de datos de otros modelos de single-image-to-3d en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia apple-amlr: solo investigacion y uso no comercial. No se permite uso comercial sin autorizacion de Apple.
- Derivada no oficial: no esta afiliada ni respaldada por Apple; el autor lo indica explicitamente.
- Sin metricas de calidad publicadas: no hay PSNR, LPIPS ni comparativas objetivas frente al SHARP original; la mejora de v2 sobre v1 se describe cualitativamente.
- Se recomienda la v2: la v1 contiene error de cuantizacion a 4 bits en el patch encoder y el encoder de imagen a 4 bits.
- Requiere focal conocida o asumir `focal_px = width` (factor 1); una focal incorrecta degrada la geometria de la profundidad.
- Escalado obligatorio de entradas (x64 en decoder y head, x16 en finish): omitirlo cambia las salidas, incluso en CPU.
- El tiling de `head` debe usar 128 x 128 con 4 pixeles de solape y recorte central para ser equivalente.
- Sesgos, alucinacion, idiomas y rendimiento en produccion: no disponible. Es un modelo de imagen, por lo que no aplican sesgos linguisticos ni alucinacion textual.
- Ausencia de traccion en el repositorio (0 descargas, 0 likes, creado el 24 de diciembre de 2026): no hay comunidad ni soporte contrastado.
- Los repositorios de la busqueda web (Brainworx bx_stereomaker, Surfy Stereomaker) no tienen relacion con este modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/StereoMaker/SHARP-litert-android
- Modelo base: https://huggingface.co/apple/Sharp
- Version ONNX Runtime para Android: https://huggingface.co/StereoMaker/SHARP-onnx-android
- Paper referenciado (arXiv 2512.10685): https://arxiv.org/abs/2512.10685
- Licencia: fichero `LICENSE` dentro del repositorio (Apple Machine Learning Research Model License Agreement)
