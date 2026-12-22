# OzzyGT/flito_1step_diffusers

## Resumen

FLiTo 1-step Diffusers es una conversión al formato Diffusers (ModularPipeline) del modelo apple/FLiTo en su variante de un solo paso para generación 3D a partir de una única imagen. El modelo produce, opcionalmente, una representación de Gaussian splatting o una malla (mesh) coloreada exportable a glTF/GLB. Lo publica el usuario OzzyGT como adaptación comunitaria del modelo original de Apple Machine Learning Research, y el repositorio contiene únicamente pesos y configuraciones: el codificador de imagen DINOv2, el transformer, los decodificadores de vóxeles y ocupación, el decodificador gaussiano y el decodificador de malla.

La relevancia de esta ficha radica en que permite ejecutar FLiTo dentro del ecosistema Diffusers moderno (versión 0.41.0 o superior) sin depender de un pipeline propietario, con requisitos de VRAM moderados (unos 3 GiB para el splat y unos 7,5 GiB para la malla) y con soporte para cuantización en bfloat16. El modelo se apoya en tres componentes base: apple/FLiTo como modelo principal, microsoft/TRELLIS-image-large para el decodificador de ocupación y facebook/dinov2-with-registers-large como codificador de imagen.

El repositorio tiene un tamaño de 5,5 GB y se distribuye bajo licencia Apple Machine Learning Research Model License (uso exclusivamente de investigación), con los componentes derivados de TRELLIS bajo MIT y DINOv2 bajo Apache-2.0. El número de descargas y likes es muy bajo (12 descargas, 0 likes), lo que indica que se trata de una publicación reciente y poco difundida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline modular Diffusers con codificador de imagen DINOv2, transformer y decodificadores de vóxeles, ocupación, gaussianas y malla |
| Parametros totales | No disponible (el recuento de parámetros figura como no verificado) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo de imagen a 3D, no de texto) |
| Tipos de cuantizacion | Inferencia en bfloat16 (el decodificador de ocupación se almacena en float32) |
| Idiomas soportados | Inglés (etiqueta `en` en la model card) |
| Licencia | apple-amlr (Apple Machine Learning Research Model License), solo investigación |
| Formato de pesos | safetensors, integrados en un repositorio Diffusers ModularPipeline |
| Tamano del repositorio | 5,5 GB |
| Entrada | Imagen RGBA con el fondo eliminado (se conserva el canal alfa) |
| Salidas | Gaussian splat (.ply) o malla (.glb) |
| Modelo base | apple/FLiTo, microsoft/TRELLIS-image-large, facebook/dinov2-with-registers-large |
| Libreria | diffusers (>= 0.41.0), transformers (>= 5.0.0), accelerate |
| Pipeline tag | image-to-3d |

## Arquitectura y entrenamiento

El modelo sigue un pipeline de generación 3D en un solo paso a partir de una imagen. La entrada se procesa con el codificador DINOv2 con registros (facebook/dinov2-with-registers-large, sin modificaciones y bajo Apache-2.0) para extraer características visuales. Un transformer procesa esas características y alimenta a continuación varios decodificadores: un decodificador de vóxeles y ocupación (procedente de microsoft/TRELLIS-image-large, bajo licencia MIT y almacenado en float32), un decodificador gaussiano que produce el Gaussian splatting y un decodificador de malla que genera una malla coloreada a partir de las gaussianas.

La innovación principal es la generación en un único paso (1-step), que evita el coste computacional de los procesos iterativos de difusión típicos en pipelines image-to-3D. El modelo se ejecuta mediante bloques personalizados de "FLiTo Modular Diffusers" (repositorio OzzyGT/flito_custom_blocks) que incluyen el código del modelo y cargan los pesos desde este repositorio, requiriendo `trust_remote_code=True`. No se dispone de información sobre el número de tokens, la composición del dataset de entrenamiento ni si se aplicaron técnicas de RLHF o DPO; estos datos corresponden al modelo original apple/FLiTo y no están detallados en la información proporcionada.

## Capacidades

- Generación de Gaussian splatting 3D a partir de una sola imagen RGBA con fondo eliminado.
- Generación opcional de malla 3D coloreada a partir de las gaussianas, exportable a glTF/GLB e importable en Blender y visores glTF.
- Exportación del splat a formato .ply, compatible con la mayoría de visores de Gaussian splatting.
- Ejecución en un solo paso (1-step), sin bucle iterativo de difusión.
- Control de reproducibilidad mediante semilla (`generator=torch.Generator("cuda").manual_seed(42)`).
- Soporte de inferencia en bfloat16.
- Integración con el ecosistema Diffusers ModularPipeline.
- No dispone de capacidades de texto, razonamiento, código, tool calling, agentes ni visión general: su única tarea es image-to-3D.

## Casos de uso

- Prototipado rápido de activos 3D para videojuegos y realidad aumentada: a partir de una fotografía con fondo transparente se obtiene un Gaussian splat o una malla en un solo paso, lo que permite iterar sobre diseños de personajes u objetos en segundos con unos 3 GiB de VRAM.
- Captura de producto para comercio electrónico: convertir fotos de producto con fondo eliminado en representaciones 3D navegables (.ply o .glb) para visores web, aprovechando la exportación directa a glTF.
- Escaneo y reconstrucción de objetos físicos en investigación: generar mallas coloreadas a partir de imágenes únicas para estudios de reconstrucción 3D, con la ventaja de que el modelo está licenciado solo para investigación.
- Generación de contenido para impresión 3D: la salida de malla en glTF/GLB importable en Blender permite retocar y preparar modelos para fabricación aditiva.
- Integración en pipelines de creación de contenido aumentado: el modelo se puede encadenar dentro de un ModularPipeline de Diffusers junto con otros bloques, por ejemplo para preprocesar imágenes o para postprocesar las mallas generadas.
- Demostraciones y evaluación de técnicas 1-step en investigación: sirve como referencia reproducible para comparar la generación 3D en un solo paso frente a métodos iterativos de difusión, dado que el código y los pesos están disponibles bajo licencia de investigación.
- Visualización científica o educativa: generar representaciones 3D de especímenes u objetos a partir de una única fotografía para su uso en materiales didácticos o visores interactivos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 3 GiB para la generación de Gaussian splat y aproximadamente 7,5 GiB para la generación de malla (datos indicados en la model card).
- GPU recomendadas: no se especifican modelos concretos en la información disponible; el ejemplo oficial usa `pipe.to("cuda")` con dtype bfloat16.
- Compatibilidad con GPU de consumo: por los requisitos de VRAM (3 GiB para splat, 7,5 GiB para malla), el modo splat cabe en GPU de consumo con 4 GB o más y el modo malla en GPU de consumo con 8 GB o más; no se detallan modelos concretos.
- Opciones de despliegue: Diffusers ModularPipeline (>= 0.41.0) con transformers (>= 5.0.0) y accelerate, mediante los bloques de OzzyGT/flito_custom_blocks y `trust_remote_code=True`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. Como referencia cualitativa, la generación es de un solo paso (1-step), lo que reduce el coste frente a pipelines iterativos.
- Ejemplo de salida del autor: con semilla 42 se generaron 867.968 gaussianas en modo splat y 974.540 caras en modo malla.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OzzyGT/flito_1step_diffusers | Image-to-3D 1-step (splat y malla) | No disponible | No aplica | apple-amlr (solo investigación) | Hugging Face, Diffusers |
| apple/FLiTo (original) | Image-to-3D 1-step | No disponible | No aplica | apple-amlr (solo investigación) | Hugging Face, repositorio ml-flito |
| microsoft/TRELLIS-image-large | Image-to-3D | No disponible | No aplica | MIT | Hugging Face |
| facebook/dinov2-with-registers-large | Codificador de imagen (componente) | No disponible | No aplica | Apache-2.0 | Hugging Face |

La comparativa se limita a los modelos base citados en la model card, ya que no se proporcionan datos de rendimiento ni de parámetros de alternativas directas. apple/FLiTo es el modelo original del que esta ficha es una conversión a Diffusers; TRELLIS-image-large aporta el decodificador de ocupación y DINOv2 el codificador de imagen, por lo que no son alternativas equivalentes sino componentes del pipeline.

## Limitaciones y advertencias

- Licencia restrictiva: los pesos de FLiTo se distribuyen bajo Apple Machine Learning Research Model License, solo para uso de investigación; no se permite uso comercial sin autorización expresa de Apple.
- Requiere `trust_remote_code=True`, lo que ejecuta código Python descargado del Hub (el repositorio de bloques OzzyGT/flito_custom_blocks); solo debe usarse con repositorios de confianza y revisando el código antes.
- La entrada debe ser una imagen RGBA con el fondo ya eliminado; no se documenta comportamiento con imágenes RGB sin canal alfa.
- El modelo está orientado a una única imagen; no se documenta soporte para múltiples vistas ni para refinamiento iterativo.
- El idioma declarado es inglés, aunque al ser un modelo image-to-3D la relevancia del idioma es limitada.
- No se han publicado benchmarks ni métricas de calidad objetivas, por lo que el rendimiento cualitativo debe validarse en el caso de uso concreto.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de los pesos ni la VRAM a partir de él.
- El repositorio tiene muy baja adopción (12 descargas, 0 likes) y fue creado en diciembre de 2026, por lo que puede carecer de soporte comunitario y de validación externa.
- La generación de malla requiere aproximadamente 7,5 GiB de VRAM, lo que puede superar la capacidad de GPU de consumo con 6 GB u 8 GB compartidos con el sistema.
- El decodificador de ocupación se almacena en float32, lo que incrementa el uso de memoria frente a una versión en bfloat16.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/OzzyGT/flito_1step_diffusers
- Modelo original apple/FLiTo: https://huggingface.co/apple/FLiTo
- Repositorio de bloques personalizados: https://huggingface.co/OzzyGT/flito_custom_blocks
- Repositorio ml-flito de Apple: https://github.com/apple-aiml-research/ml-flito
- Modelo base TRELLIS-image-large: https://huggingface.co/microsoft/TRELLIS-image-large
- Modelo base DINOv2 con registros: https://huggingface.co/facebook/dinov2-with-registers-large
- Licencia Apple Machine Learning Research Model: https://huggingface.co/OzzyGT/flito_1step_diffusers/blob/main/LICENSE
- Licencia TRELLIS (MIT): https://huggingface.co/OzzyGT/flito_1step_diffusers/blob/main/LICENSE_TRELLIS
- Licencia DINOv2 (Apache-2.0): https://huggingface.co/OzzyGT/flito_1step_diffusers/blob/main/LICENSE_DINOv2
- Imagen de ejemplo: https://huggingface.co/datasets/OzzyGT/diffusers-examples/resolve/main/FLiTo/flito_mushroom_input.png
- Vídeo de ejemplo (splat): https://huggingface.co/datasets/OzzyGT/diffusers-examples/resolve/main/FLiTo/flito_mushroom_seed42_bf16_splat.mp4
- Vídeo de ejemplo (malla): https://huggingface.co/datasets/OzzyGT/diffusers-examples/resolve/main/FLiTo/flito_mushroom_seed42_bf16_mesh.mp4
