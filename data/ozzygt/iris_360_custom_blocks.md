# OzzyGT/iris_360_custom_blocks

## Resumen

`OzzyGT/iris_360_custom_blocks` es un repositorio de bloques modulares para Diffusers que encapsula el modelo `iris-360` de Sperid Labs, un modelo de difusion de 9B parametros afinado a partir de FLUX.2 [klein] especializado en generar panoramas equirectangulares de 360 grados con resolucion de 3200 x 1600 pixeles. El modelo resuelve un problema concreto: producir imagenes panoramicas coherentes en los 360 grados, bien desde texto, bien a partir de hasta cuatro fotografias de un mismo lugar, o combinando ambas modalidades.

Los bloques no contienen los pesos: actuan como capa de orquestacion que carga los pesos desde dos repositorios separados, `OzzyGT/iris_360_fast_diffusers` (variante de 8 pasos de inferencia) y `OzzyGT/iris_360_dev_diffusers` (variante de 50 pasos). Es relevante ahora porque el pipeline modular de Diffusers (requiere `diffusers>=0.41.0` y `transformers>=5.0.0`) permite reutilizar estos bloques dentro de pipelines personalizados sin reescribir la logica de generacion.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 22 de diciembre de 2026. La licencia declarada de los bloques es Apache-2.0, mientras que los pesos tienen licencia no comercial segun el propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion (fine-tune de FLUX.2 [klein]) con bloques modulares de Diffusers |
| Parametros totales | 9B (modelo base `iris-360`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; modelo de difusion texto-a-imagen) |
| Tipos de cuantizacion | no disponible (el autor excluye los ficheros `*int8*` al descargar los pesos originales) |
| Idiomas soportados | en (ingles; el autor indica que el prompt puede escribirse en cualquier idioma) |
| Licencia | Apache-2.0 para los bloques; pesos con licencia no comercial |
| Formato de pesos | Safetensors en layout Diffusers (cargados desde repositorios separados) |

## Arquitectura y entrenamiento

El modelo subyacente `iris-360` es un fine-tune de FLUX.2 [klein] con 9B parametros, orientado a la generacion de panoramas equirectangulares. La salida nativa es una imagen 2:1 de 3200 x 1600 pixeles, que es la proyeccion estandar para visores de 360 grados. El repositorio de bloques no entrena nada por si mismo: expone la logica de pipeline (prompt, carga de imagenes de referencia, mejora opcional de prompt, control de pasos) y delega los pesos en los repositorios `fast` y `dev`.

El autor documenta dos variantes de inferencia: `fast`, con 8 pasos fijos, y `dev`, con 50 pasos por defecto y configurable mediante `num_inference_steps`. El pipeline admite un parametro `enhance_prompt` que reescribe un prompt corto a la estructura recomendada (lugar, delante, derecha, detras, izquierda, arriba, abajo) usando el codificador de texto. Tambien incluye un parametro `no_people` activado por defecto que anade al prompt la indicacion de que no hay personas, replicando el estilo de los captions de entrenamiento. No se han publicado en la informacion disponible datos sobre numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Generacion de texto a imagen de panoramas equirectangulares 360 grados a 3200 x 1600.
- Generacion de imagen a imagen a partir de una a cuatro fotografias de un mismo lugar; la primera foto se coloca delante y el modelo ubica las demas.
- Generacion combinada: fotos de referencia mas prompt para describir lo que no aparece en las imagenes.
- Mejora automatica de prompt (`enhance_prompt=True`) para reescribir prompts cortos en la estructura direccional recomendada.
- Control de presencia de personas mediante el parametro `no_people` (activo por defecto).
- Seleccion de regimen de inferencia: 8 pasos (`fast`) o 50 pasos configurables (`dev`).
- Salida compatible con visores 360 estandar 2:1; para visores que exigen metadatos (por ejemplo Google Photos) se documenta el uso de `exiftool` con etiquetas XMP-GPano.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso (no aplica a un modelo de difusion).

## Casos de uso

- Generacion de panoramas para realidad virtual y recorridos inmersivos: el modelo produce directamente una imagen 2:1 de 3200 x 1600 lista para visores 360, evitando el stitching manual de varias vistas.
- Reconstruccion de espacios a partir de fotos: con hasta cuatro fotografias de una habitacion o local, el pipeline completa las zonas no fotografiadas (por ejemplo, "a fireplace and bookshelves behind me") y devuelve un panorama coherente.
- Creacion de fondos equirectangulares para motores 3D y escenas de videojuegos: la resolucion 2:1 y la proyeccion equirectangular permiten usarla como skybox o entorno HDRI de referencia.
- Prototipado rapido de conceptos de interiorismo y arquitectura: la variante `fast` de 8 pasos permite iterar sobre descripciones direccionales (delante, derecha, detras, izquierda, arriba, abajo) con coste de inferencia bajo.
- Generacion de material para visores de consumo: el flujo documentado con `exiftool` anade los metadatos XMP-GPano que exigen visores como Google Photos para reconocer la imagen como panorama.
- Automatizacion de pipelines de contenido inmersivo: al estar empaquetado como bloques de Diffusers, se puede integrar en scripts de generacion por lotes con semillas fijas (`torch.Generator(...).manual_seed(...)`) para reproducibilidad.
- Mejora de prompts para usuarios no tecnicos: `enhance_prompt=True` reescribe una descripcion corta ("a lighthouse on a rocky island in a storm") a la estructura direccional que el modelo interpreta mejor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 54 GiB con todos los componentes en GPU, segun la model card.
- Para GPUs mas pequenas, el autor remite a recetas de offloading en el repositorio `asomoza/diffusers-recipes` (ruta `models/iris_360/README.md`).
- No se especifican GPU concretas recomendadas (A100, H100, RTX 4090, etc.) en la informacion disponible.
- No cabe en GPU de consumo sin offloading, dado el requisito de ~54 GiB.
- Despliegue: via `diffusers>=0.41.0` con `ModularPipelineBlocks`, `transformers>=5.0.0`, `accelerate` y PyTorch; el ejemplo usa `dtype={"default": torch.bfloat16, "vae": torch.float32}`.
- Latencia y throughput: no disponibles. Solo se conoce el numero de pasos por variante (8 en `fast`, 50 por defecto en `dev`).
- Nota de seguridad: el pipeline requiere `trust_remote_code=True`, lo que ejecuta codigo Python descargado del Hub.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `iris-360` (base, `speridlabs/iris-360`) | 9B | Panorama 3200 x 1600 equirectangular | no disponible | no comercial (pesos) | Hugging Face |
| `OzzyGT/iris_360_custom_blocks` (este repo) | 9B (pesos externos) | Panorama 3200 x 1600 equirectangular | no disponible | Apache-2.0 (bloques), no comercial (pesos) | Hugging Face |
| FLUX.2 [klein] (modelo base del fine-tune) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de otros modelos comparables de generacion de panoramas 360 en la informacion proporcionada.

## Limitaciones y advertencias

- Los pesos tienen licencia no comercial; el uso comercial de las imagenes generadas o del modelo requiere revisar la licencia de los repositorios de pesos (`OzzyGT/iris_360_fast_diffusers` y `OzzyGT/iris_360_dev_diffusers`), que el autor declara no comercial.
- La licencia Apache-2.0 solo cubre los bloques de codigo de este repositorio, no los pesos.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo Python del Hub; solo debe usarse con repositorios de confianza y revisando el codigo.
- El requisito de ~54 GiB de VRAM con todos los componentes en GPU limita el despliegue a hardware de gama alta o a configuraciones con offloading.
- El parametro `enhance_prompt` no debe usarse con fotos de referencia, ya que el mejorador de prompt no ve las imagenes.
- El idioma declarado es ingles; aunque el autor indica que el prompt puede escribirse en cualquier idioma, no hay evaluacion publicada de calidad multilingue.
- El parametro `no_people` esta activado por defecto y anade una indicacion de ausencia de personas al prompt; si se desea lo contrario debe desactivarse explicitamente.
- Algunos visores 360 (como Google Photos) no reconocen la imagen como panorama sin metadatos XMP-GPano anadidos manualmente con `exiftool`.
- No hay datos publicados de sesgos, tasa de alucinacion visual ni evaluaciones cuantitativas de calidad.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.

## Enlaces

- Repositorio de bloques: https://huggingface.co/OzzyGT/iris_360_custom_blocks
- Modelo base: https://huggingface.co/speridlabs/iris-360
- Codigo del modelo base: https://github.com/speridlabs/iris-360
- Pesos variante fast: https://huggingface.co/OzzyGT/iris_360_fast_diffusers
- Pesos variante dev: https://huggingface.co/OzzyGT/iris_360_dev_diffusers
- Recetas de offloading: https://github.com/asomoza/diffusers-recipes/blob/main/models/iris_360/README.md
- Ejemplos (imagen y video): https://huggingface.co/datasets/OzzyGT/diffusers-examples/tree/main/iris_360
- Licencia Apache-2.0: https://huggingface.co/OzzyGT/iris_360_custom_blocks/blob/main/LICENSE
