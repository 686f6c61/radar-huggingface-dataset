# OzzyGT/hi3d_v1_custom_blocks

## Resumen

Hi3D v1.0 es un modelo de generación de mallas 3D a partir de una imagen (image-to-3D) desarrollado por hi3d.ai, publicado originalmente como `hi3d-official/Hi3Dv1.0`. El repositorio que nos ocupa, `OzzyGT/hi3d_v1_custom_blocks`, no contiene pesos: es una implementación de bloques modulares para la librería Diffusers (`ModularPipelineBlocks`) que permite ejecutar el modelo con una API moderna y encadenable dentro de pipelines de la familia `diffusers>=0.41.0`.

La tarea concreta del modelo es el refinamiento de una malla 3D gruesa y sin texturas (coarse mesh), guiado por una imagen del objeto sobre fondo transparente. No genera la forma desde cero: parte de una geometría aproximada —por ejemplo, la salida de Hunyuan3D-2mini— y la refina para aumentar el detalle, produciendo una malla final exportable a GLB. Es, por tanto, una pieza de un pipeline de dos etapas típico en reconstrucción 3D generativa.

La relevancia de esta ficha radica en dos aspectos: por un lado, expone cómo integrar un modelo de reconstrucción 3D en el ecosistema Diffusers mediante bloques modulares y extracción de superficie FlexiCubes; por otro, aclara la separación de licencias entre el código (Apache-2.0) y los pesos (Hi3D Open License Agreement 1.0), un punto crítico para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion para refinamiento de mallas 3D, con extraccion de superficie FlexiCubes (adaptada de NVIDIA FlexiCubes); empaquetado como bloques modulares de Diffusers |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible (modelo image-to-3D, no textual) |
| Tipos de cuantizacion | no disponible; la carga de ejemplo usa `dtype=torch.float16` |
| Idiomas soportados | en (segun metadatos del repositorio) |
| Licencia | Codigo/bloques: Apache-2.0. Pesos: Hi3D Open License Agreement Version 1.0 |
| Formato de pesos | no incluidos en este repositorio; los pesos residen en `OzzyGT/hi3d_v1` (formato no especificado en la informacion disponible). Salida en malla exportable a GLB |

## Arquitectura y entrenamiento

El modelo subyacente es un modelo de difusión para geometría 3D que refina una malla gruesa guiada por una imagen. La implementación de bloques modulares separa el pipeline en etapas encadenables dentro de Diffusers y utiliza FlexiCubes para la extracción de superficie a partir del campo implícito generado, lo que permite obtener mallas con topología controlable y resolución ajustable (512, 1024 por defecto, 1536).

No se dispone de información sobre el número de tokens o muestras de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF/DPO u otras etapas de ajuste. La model card no documenta innovaciones de entrenamiento; la innovación destacable es de ingeniería: la integración como `ModularPipelineBlocks` con soporte de `trust_remote_code` y `trust_components_code`, y la resolución configurable en tiempo de carga.

## Capacidades

- Refinamiento image-to-3D: dada una imagen RGBA del objeto y una malla gruesa alineada, produce una malla refinada con mayor detalle geométrico.
- Extracción de superficie mediante FlexiCubes, con resolución configurable (512, 1024, 1536).
- Integración con el ecosistema Diffusers mediante bloques modulares y API `ModularPipelineBlocks`.
- Encadenamiento con otros pipelines: el ejemplo documenta el uso conjunto con los bloques de Hunyuan3D-2mini para la etapa de forma gruesa.
- Control de reproducibilidad mediante semilla (`generator=torch.Generator().manual_seed(...)`) y número de pasos (25 en el ejemplo).
- Exportación de resultados a formatos de malla estándar (GLB mediante `trimesh`).
- No se documentan capacidades de texto, código, matemáticas, tool calling, agentes ni audio.

## Casos de uso

- Reconstrucción 3D a partir de fotografía de producto: se captura una imagen del objeto sobre fondo transparente, se obtiene una malla gruesa con un modelo de primera etapa (por ejemplo Hunyuan3D-2mini) y se refina con Hi3D para generar un activo 3D listo para catálogo o configurador web.
- Pipeline de dos etapas en e-commerce: automatizar la conversión de fotos a mallas GLB optimizadas para visores 3D, usando la resolución 512 para previsualizaciones rápidas y 1536 para el activo final.
- Prototipado en diseño industrial: refinar bocetos geométricos aproximados (CAD simplificado o mallas de bloqueo) guiados por renders de referencia, acelerando la iteración antes de modelado fino.
- Creación de activos para videojuegos y VR: generar mallas base refinadas que luego se retopologizan y texturizan en herramientas DCC, reduciendo el tiempo de modelado inicial.
- Investigación en reconstrucción 3D generativa: usar los bloques modulares como componente reproducible dentro de experimentos que comparen extractores de superficie o estrategias de refinamiento, gracias a la semilla y la resolución configurables.
- Docencia y demos técnicas: el ejemplo autocontenido con `trimesh` y Diffusers permite ilustrar un pipeline image-to-3D completo en un notebook, incluyendo la carga de pesos en `float16` en GPU.
- Automatización de catalogación de patrimonio o arqueología: refinar reconstrucciones preliminares de objetos a partir de fotografías con fondo recortado para documentación digital.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el ejemplo carga los componentes en `float16` sobre CUDA, lo que sugiere que una GPU con al menos 8-12 GB podría ser suficiente para resoluciones moderadas, aunque este dato no está confirmado en la información proporcionada.
- GPU recomendadas: no especificadas. El ejemplo usa `pipe.to("cuda")` sin indicar modelo concreto.
- GPU de consumo: no confirmado; la carga en `float16` es compatible con GPUs consumer modernas, pero no hay datos oficiales de consumo de memoria.
- Opciones de despliegue: Diffusers (`ModularPipelineBlocks` con `diffusers>=0.41.0`), PyTorch, `transformers>=5.3.0`, `numpy`, `pillow`, `pyfqmr` y `trimesh` para E/S de mallas. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles. El ejemplo usa 25 pasos a resolución 1024; la resolución 512 se describe como "más rápida y con menos detalle" y 1536 como "con más detalle", sin cifras.

## Comparativa con modelos similares

| Modelo | Tarea | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hi3D v1.0 (este) | Refinamiento image-to-3D sobre malla gruesa | no disponible | no aplica | Pesos: Hi3D Open License 1.0; codigo: Apache-2.0 | Hugging Face |
| Hunyuan3D-2mini | Generacion de forma 3D gruesa desde imagen | no disponible | no aplica | no disponible en esta ficha | Hugging Face (bloques `OzzyGT/hunyuan3d_2mini_custom_blocks`) |
| FlexiCubes (NVIDIA) | Extraccion de superficie desde campos implicitos | no disponible | no aplica | no disponible en esta ficha | GitHub (nv-tlabs/FlexiCubes) |

La comparación es limitada: Hunyuan3D-2mini es una etapa previa (forma gruesa) y FlexiCubes es un componente de extracción de superficie, no un modelo generativo equivalente. No se dispone de datos de rendimiento comparables entre ellos en la información proporcionada.

## Limitaciones y advertencias

- El modelo no genera geometría desde cero: requiere una malla gruesa alineada con la imagen; su calidad depende de la etapa previa.
- La imagen de entrada debe mostrar el objeto sobre fondo transparente (RGBA); imágenes sin canal alfa o con fondos complejos pueden degradar el resultado.
- `trust_remote_code=True` y `trust_components_code=True` ejecutan código Python descargado del Hub; deben usarse solo con repositorios de confianza y revisando el código antes.
- Licencia de pesos restrictiva: los pesos están bajo la Hi3D Open License Agreement Version 1.0, no Apache-2.0; el uso comercial debe verificarse contra los términos de `LICENSE` y `NOTICE` del repositorio de pesos.
- Este repositorio no contiene pesos; requiere descargar `OzzyGT/hi3d_v1` y sus clases personalizadas.
- Dependencias de versión estrictas: `diffusers>=0.41.0`, `transformers>=5.3.0`, además de `pyfqmr` y `trimesh`.
- No se documentan sesgos, tasas de alucinación geométrica ni evaluaciones de calidad; no hay benchmarks publicados.
- El soporte de idioma declarado es solo `en`, aunque al ser un modelo visual el impacto es limitado; no se documentan capacidades multilingües.
- Resoluciones altas (1536) incrementan el coste computacional y de memoria sin cifras publicadas de latencia.

## Enlaces

- Repositorio de bloques (este): https://huggingface.co/OzzyGT/hi3d_v1_custom_blocks
- Repositorio de codigo y pesos: https://huggingface.co/OzzyGT/hi3d_v1
- Modelo base oficial: https://huggingface.co/hi3d-official/Hi3Dv1.0
- Bloques de Hunyuan3D-2mini (etapa previa): https://huggingface.co/OzzyGT/hunyuan3d_2mini_custom_blocks
- NVIDIA FlexiCubes: https://github.com/nv-tlabs/FlexiCubes
- Sitio oficial de Hi3D: http://hi3d.ai/
- Dataset de ejemplos (imagenes y mallas): https://huggingface.co/datasets/OzzyGT/diffusers-examples
- Licencia de los bloques: https://huggingface.co/OzzyGT/hi3d_v1_custom_blocks/blob/main/LICENSE
