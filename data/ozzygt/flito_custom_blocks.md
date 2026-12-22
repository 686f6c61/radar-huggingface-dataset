# OzzyGT/flito_custom_blocks

## Resumen

`OzzyGT/flito_custom_blocks` es un paquete de bloques modulares para Diffusers que implementa el modelo FLiTo de Apple (Apple AIML Research) para reconstruccion 3D a partir de una sola imagen. El modelo genera en un unico paso una representacion de Gaussian splatting 3D y, opcionalmente, una malla poligonal coloreada, sin necesidad de optimizacion iterativa posterior. Los bloques incluyen el codigo del modelo y cargan los pesos desde el repositorio `OzzyGT/flito_1step_diffusers`.

El interes practico del paquete es que traslada el modelo original de Apple al ecosistema `ModularPipeline` de Diffusers, lo que permite integrarlo en pipelines estandarizados con `diffusers>=0.41.0`, `transformers>=5.0.0` y `accelerate`. La inferencia es ligera: unos 3 GiB de VRAM para el Gaussian splat y unos 7,5 GiB para el modo con malla, lo que lo hace viable en GPU de consumo. Su licencia Apache-2.0 para el codigo y la disponibilidad de pesos en abierto lo convierten en una opcion relevante para prototipos de reconstruccion 3D monocular.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo generativo de un solo paso con codificador de imagen (DINOv2 with registers large) y decoder de ocupacion (TRELLIS-image-large); salida de Gaussian splatting y malla via FlexiCubes |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | no disponible; la model card usa `bfloat16` en los ejemplos |
| Idiomas soportados | en (etiqueta de idioma del repositorio) |
| Licencia | Apache-2.0 (codigo); los pesos se rigen por la licencia del repositorio `OzzyGT/flito_1step_diffusers` |
| Formato de pesos | Checkpoints de Apple convertidos a carpetas Diffusers; salidas en `.ply` (Gaussian splat) y `.glb` (malla) |

## Arquitectura y entrenamiento

FLiTo es un modelo de reconstruccion 3D monocular que produce una escena de Gaussian splatting y, opcionalmente, una malla en un solo paso de inferencia. El pipeline combina un codificador de imagen basado en `facebook/dinov2-with-registers-large`, un decoder de ocupacion tomado de `microsoft/TRELLIS-image-large` y un modulo de extraccion de malla basado en FlexiCubes de NVIDIA (Apache-2.0). El paquete `flito_custom_blocks` reimplementa el codigo del modelo desde cero para Diffusers y carga los pesos convertidos desde los checkpoints originales de Apple (`flito_1step.ckpt` y `lito_new_ft_voxel.ckpt`).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. El script `convert_flito_to_diffusers.py` permite reproducir la conversion de los checkpoints de Apple a formato Diffusers. La innovacion destacable es la generacion en un solo paso (frente a enfoques iterativos como el SDS o la optimizacion por gradiente), lo que reduce drasticamente el coste de inferencia.

## Capacidades

- Reconstruccion 3D monocular: genera un Gaussian splat 3D a partir de una unica imagen RGBA con fondo eliminado.
- Generacion de malla: con `use_mesh=True` produce una malla coloreada exportable a `.glb`, compatible con Blender y visores glTF.
- Procesamiento por lotes: acepta una imagen o una lista de imagenes, devolviendo listas con una salida por entrada.
- Control de parametros de reconstruccion: `fill_ratio` (0,8 por defecto) para el encuadre del objeto y `occupancy_threshold` (0,5 por defecto) para el umbral de ocupacion de vóxeles.
- Exportacion a formatos estandar: `.ply` para Gaussian splats y `.glb` para mallas.
- No soporta generacion de texto, tool calling, agentes ni capacidades multilingues; es un modelo exclusivamente de vision a 3D.

## Casos de uso

- Prototipado rapido de activos 3D: a partir de una foto de producto con fondo recortado se obtiene un Gaussian splat en un solo paso con unos 3 GiB de VRAM, util para previsualizar activos antes de modelarlos en detalle.
- Generacion de mallas para impresion 3D o motores de juego: el modo `use_mesh=True` produce un `.glb` coloreado que importa en Blender; al ser una malla densa, conviene simplificarla con herramientas de reduccion.
- Realidad aumentada y web: los Gaussian splats en `.ply` se visualizan en la mayoria de visores de splatting, lo que permite incrustar objetos reconstruidos en experiencias web o apps AR.
- Escaneo de objetos en movil o camara: con una sola imagen RGBA se reconstruye un objeto centrado, adecuado para catalogos de e-commerce o inventarios visuales.
- Investigacion en reconstruccion 3D monocular: el paquete permite reproducir FLiTo dentro de Diffusers y comparar variantes de umbral de ocupacion o encuadre sin tocar el codigo original de Apple.
- Pipelines de generacion aumentada: combinado con un modelo de segmentacion que recorte el fondo, se puede encadenar la entrada RGBA y automatizar la conversion de imagenes a activos 3D en lote.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: unos 3 GiB para el modo Gaussian splat y unos 7,5 GiB para el modo con malla, segun la model card, en `bfloat16`.
- GPU recomendadas: cualquier GPU con al menos 8 GiB de VRAM para el modo malla; para el modo splat basta con unos 4 GiB. Una RTX 4090 o superior ofrece margen amplio; GPUs de datacenter como A100 o H100 no son necesarias.
- Cabe en GPU de consumo: si, en tarjetas con 8 GiB o mas para el modo malla y 4 GiB para el modo splat.
- Opciones de despliegue: `diffusers` con `ModularPipeline` (requiere `diffusers>=0.41.0`, `transformers>=5.0.0`, `accelerate` y `trust_remote_code=True`). No se mencionan soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada. El ejemplo de la model card genera 867.968 Gaussianos en modo splat y 974.540 caras en modo malla con semilla 42.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OzzyGT/flito_custom_blocks (FLiTo) | Image-to-3D, un paso | no disponible | no aplica | Apache-2.0 (codigo) | Hugging Face, Diffusers |
| apple/FLiTo | Image-to-3D, un paso | no disponible | no aplica | no disponible en la informacion | Hugging Face, repo Apple |
| microsoft/TRELLIS-image-large | Image-to-3D | no disponible | no aplica | no disponible en la informacion | Hugging Face (usado como dependencia) |
| facebook/dinov2-with-registers-large | Codificador de imagen | no disponible | no aplica | no disponible en la informacion | Hugging Face (usado como dependencia) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- La imagen de entrada debe ser RGBA con el fondo ya eliminado; el modelo no realiza segmentacion ni recorte de fondo.
- El objeto debe estar aproximadamente centrado, porque el recorte cuadrado se toma alrededor del centro de la imagen.
- La malla generada es densa (cerca de un millon de caras en el ejemplo) y requiere simplificacion para muchos usos en produccion.
- El ejemplo oficial usa `trust_remote_code=True`, lo que ejecuta codigo Python descargado del Hub; solo debe usarse con repositorios de confianza y revisando el codigo.
- La licencia Apache-2.0 cubre el codigo de los bloques; los pesos dependen de la licencia del repositorio `OzzyGT/flito_1step_diffusers`, que debe verificarse antes de uso comercial.
- No hay informacion publicada sobre sesgos, tasas de alucinacion geometrica ni calidad de reconstruccion en objetos no centrados o con oclusiones.
- El repositorio tiene un numero muy bajo de descargas (10) y ningun like, lo que sugiere poca validacion comunitaria.
- El modelo solo soporta ingles como idioma etiquetado y no tiene capacidades de texto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OzzyGT/flito_custom_blocks
- Pesos convertidos: https://huggingface.co/OzzyGT/flito_1step_diffusers
- Modelo base Apple FLiTo: https://huggingface.co/apple/FLiTo
- Codigo original de Apple: https://github.com/apple-aiml-research/ml-flito
- Decoder de ocupacion TRELLIS: https://huggingface.co/microsoft/TRELLIS-image-large
- Codificador de imagen DINOv2: https://huggingface.co/facebook/dinov2-with-registers-large
- Licencia: https://huggingface.co/OzzyGT/flito_custom_blocks/blob/main/LICENSE
- Aviso de licencias de terceros: https://huggingface.co/OzzyGT/flito_custom_blocks/blob/main/NOTICE
- Ejemplos de imagen y video: https://huggingface.co/datasets/OzzyGT/diffusers-examples
