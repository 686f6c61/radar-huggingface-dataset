# OzzyGT/gemx_soma_diffusers

## Resumen

GEM-X SOMA Diffusers es una conversión al ecosistema Diffusers del modelo corporal nativo77 de nvidia/GEM-X, desarrollada por el usuario OzzyGT. GEM-X es un modelo de NVIDIA (NVlabs) que reconstruye el movimiento 3D de una persona a partir de un vídeo, es decir, realiza captura de movimiento (motion capture) monocular sin marcadores. Este repositorio empaqueta los pesos, configuraciones y código necesarios para ejecutar el pipeline completo dentro de Diffusers mediante bloques modulares.

El repositorio integra cuatro componentes: el detector de personas RT-DETR (PekingU/rtdetr_r101vd_coco_o365), el modelo de keypoints de GEM-X, el codificador de pose y el transformer de movimiento, además del esqueleto neutro SOMA77 de Kimodo. El resultado es una secuencia de movimiento en metros con convención +Y arriba, orden de articulaciones y convención de rotación de Kimodo, con bloqueo de pies opcional cuando estos tocan el suelo.

Es relevante para desarrolladores e investigadores que necesiten pipelines de captura de movimiento reproducibles y encadenables dentro de Diffusers, sin depender del código original de GEM-X. El tamaño del repositorio es de 7,4 GB y la licencia de los pesos es la NVIDIA Open Model License, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline modular Diffusers: detector RT-DETR + modelo de keypoints GEM-X + codificador de pose + transformer de movimiento |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa clips de video a 30 FPS) |
| Tipos de cuantizacion | no disponible (el autor recomienda float32, que coincide con GEM-X) |
| Idiomas soportados | en |
| Licencia | nvidia-open-model-license (pesos GEM-X); Apache-2.0 para detector y codigo/esqueleto |
| Formato de pesos | safetensors (libreria diffusers) |

## Arquitectura y entrenamiento

El pipeline es una composicion modular en Diffusers que encadena varias etapas: primero un detector de personas RT-DETR (variante r101vd entrenada en COCO y Objects365) que localiza al sujeto en cada fotograma; despues el modelo de keypoints de GEM-X extrae las articulaciones 2D; a continuacion un codificador de pose y un transformer de movimiento reconstruyen la trayectoria 3D en el espacio mundial. El esqueleto de salida es el SOMA77 neutro de Kimodo, con 77 articulaciones y una convencion de rotacion concreta.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, ya que la model card remite a la documentacion original de nvidia/GEM-X. La innovacion destacable de esta conversion es el empaquetado como bloques modulares de Diffusers (`ModularPipelineBlocks`) que permiten cargar componentes desde el Hub y encadenar el pipeline con `init_pipeline()`, ademas del bloqueo de pies (`foot_lock`) para estabilizar el contacto con el suelo y la opcion de devolver los parametros corporales SOMA.

## Capacidades

- Reconstruccion de movimiento 3D monocular de una persona a partir de video a 30 FPS.
- Deteccion de personas integrada mediante RT-DETR.
- Extraccion de keypoints 2D y estimacion de pose.
- Salida de movimiento en metros, con +Y arriba y convencion de rotacion de Kimodo.
- Salida opcional de parametros corporales SOMA.
- Bloqueo de pies en contacto con el suelo (configurable con `foot_lock`).
- Integracion nativa con el ecosistema Diffusers mediante bloques modulares.
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision general, tool calling ni agentes; el modelo esta especializado en captura de movimiento.

## Casos de uso

- Captura de movimiento para animacion: a partir de un clip de una persona en movimiento, el pipeline genera una secuencia SOMA77 que puede importarse en herramientas de animacion 3D para rigging y retargeting.
- Analisis biomecanico y deportivo: procesar grabaciones de entrenamiento a 30 FPS para extraer trayectorias articulares en metros y estudiar la tecnica de un atleta.
- Prototipado en investigacion de vision por computador: usar los bloques modulares de Diffusers para integrar la reconstruccion de movimiento en pipelines experimentales sin reescribir el codigo original.
- Generacion de datos sinteticos de movimiento: combinar la salida del modelo con generadores de video (como se muestra en la demo con MiniMax-H3) para producir clips con movimiento coherente.
- Realidad virtual y avatares: alimentar avatares con movimiento capturado desde video monocular sin necesidad de trajes de captura dedicados.
- Postproduccion audiovisual: extraer movimiento de material de archivo para VFX o para reemplazar actuaciones en escenas ya rodadas.
- Docencia y demostraciones tecnicas: el ejemplo de karate con bloqueo de pies sirve como caso reproducible para explicar pipelines de captura monocular.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio pesa 7,4 GB y el autor recomienda ejecutar en float32, lo que implica una huella de memoria superior a la de una carga cuantizada.
- GPU recomendadas: no disponible; el ejemplo de la model card usa `pipe.to("cuda")` sin especificar modelo de GPU.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; el uso de float32 y la presencia de varios submodelos (detector, keypoints, transformer) sugieren requisitos moderados o altos.
- Opciones de despliegue: Diffusers >= 0.41.0 con los bloques `OzzyGT/gemx_soma_custom_blocks`; requiere `transformers>=5.3.0`, `torchvision>=0.25`, `opencv-python-headless>=4.10`, `scipy>=1.11`, `imageio` e `imageio-ffmpeg`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GEM-X SOMA Diffusers (este) | Captura de movimiento monocular 3D | no disponible | Video a 30 FPS | NVIDIA Open Model License | Hugging Face (Diffusers) |
| nvidia/GEM-X (original) | Captura de movimiento monocular 3D | no disponible | Video | NVIDIA Open Model License | Hugging Face / GitHub NVlabs |
| Modelos de estimacion de pose 2D (p. ej. RT-DETR + keypoints) | Deteccion y pose 2D | no disponible | Imagen / video | Apache-2.0 (componente) | Hugging Face |

No se dispone de datos comparativos de rendimiento entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles como idioma declarado; no se documentan capacidades multilingues.
- El clip de entrada debe estar a 30 FPS; otras frecuencias requieren remuestreo previo.
- Esta especializado en captura de movimiento; no genera texto, codigo ni responde a instrucciones.
- La licencia NVIDIA Open Model License impone condiciones al uso comercial de los pesos de GEM-X; es necesario revisar el acuerdo y el NOTICE antes de desplegar en produccion.
- El detector RT-DETR y el codigo/esqueleto de Kimodo son Apache-2.0, pero los pesos de GEM-X no.
- El uso de `trust_remote_code=True` y `trust_components_code=True` ejecuta codigo descargado del Hub; solo debe hacerse con repositorios de confianza.
- No se documentan sesgos especificos, tasas de alucinacion ni limites de contexto; al ser un modelo de vision, los errores se manifestarian como artefactos de pose o deriva en la trayectoria.
- El bloqueo de pies es una correccion post-proceso; para la prediccion cruda de GEM-X debe usarse `foot_lock=False`.
- La informacion sobre requisitos de VRAM y rendimiento es escasa, lo que dificulta planificar el despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OzzyGT/gemx_soma_diffusers
- Bloques modulares Diffusers: https://huggingface.co/OzzyGT/gemx_soma_custom_blocks
- Modelo original GEM-X: https://huggingface.co/nvidia/GEM-X
- Repositorio GEM-X: https://github.com/NVlabs/GEM-X
- Detector RT-DETR base: https://huggingface.co/PekingU/rtdetr_r101vd_coco_o365
- Esqueleto Kimodo: https://github.com/nv-tlabs/kimodo
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- NOTICE: https://huggingface.co/OzzyGT/gemx_soma_diffusers/blob/main/NOTICE
- Licencia del codigo: https://huggingface.co/OzzyGT/gemx_soma_diffusers/blob/main/LICENSE
- Ejemplo de video: https://huggingface.co/datasets/OzzyGT/diffusers-examples/resolve/main/gem-x/gemx_soma_karate_foot_lock_v2.mp4
