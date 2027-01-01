# ThalisAI/solstice-62m-controlnet

## Resumen

Solstice 62M ControlNet es un conjunto de cinco adaptadores ControlNet de 17,4 millones de parametros cada uno, desarrollados por ThalisAI (thalismind) para el modelo de generacion de sprites pixel-art Solstice 62M (`d62-1224`, version 1.0). Su funcion es condicionar la generacion de nuevos sprites de 32x32 pixeles a partir de mapas estructurales derivados de un sprite existente: bordes, profundidad, segmentacion, garabato y pose. De este modo se pueden redibujar siluetas y composiciones ya conocidas con materiales, sujetos o prompts nuevos sin perder la forma original.

Cada adaptador se ejecuta en paralelo al modelo base sin modificarlo y funciona tanto con la variante Turbo (20 pasos) como con la Regular. Los mapas de control pueden generarse automaticamente a partir de una imagen PNG de 32x32 con fondo transparente, por lo que no es necesario dibujarlos a mano. La relevancia actual radica en que ofrece control estructural fino en un modelo de difusion muy pequeno (62M), algo poco comun en el ecosistema de generacion de pixel art.

El modelo se distribuye en safetensors bajo licencia Apache 2.0 y esta pensado para flujos de trabajo de videojuegos indie, prototipado de assets y pipelines de retexturizado de sprites.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores ControlNet sobre el modelo de difusion Solstice 62M (referencia: paper arXiv 2302.05543) |
| Parametros totales | 17,4M por adaptador (5 adaptadores: edge, depth, segmentation, scribble, pose) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo text-to-image, no de lenguaje) |
| Tipos de cuantizacion | No disponible (pesos en safetensors de precision no especificada) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | ThalisAI/solstice-62m-pixel-art (`d62-1224`, version 1.0) |
| Resolucion de salida | 32x32 pixeles |
| Tamano del repositorio | 0,3 GB |
| Fuerza recomendada por adaptador | Edge: 0,6; Depth: 0,6; Segmentation: 1,2; Scribble: 1,2; Pose: 1,0 |

## Arquitectura y entrenamiento

Los cinco adaptadores siguen el esquema ControlNet: una red auxiliar que inyecta informacion de control (mapas de bordes, profundidad, segmentacion, garabato o esqueleto de pose) en el modelo de difusion base sin alterar sus pesos. Cada uno cuenta con 17,4M de parametros y se ejecuta junto al modelo Solstice 62M sin modificarlo. Los ejemplos oficiales emplean Turbo a 20 pasos con el codificador de texto Prism 60M; tambien hay soporte para la variante Regular mediante el checkpoint `teacher.safetensors`.

Los datos de entrenamiento concretos (numero de sprites, composicion del dataset, uso de RLHF o DPO) no se detallan en la model card; al ser un modelo de difusion no se aplica RLHF. Cada red se entreno dos veces y se publico la mejor ejecucion. La generacion de los mapas de control se delega en modelos auxiliares: Depth Anything V2 Small para profundidad, SAM 2.1 small para segmentacion y ViTPose++ large para pose. La evaluacion mide dos metricas: el grado de seguimiento del mapa y el exito (material correcto, sujeto correcto y contorno coincidente) frente a una guia libre que solo conserva la silueta rellena del sprite.

## Capacidades

- Generacion de sprites pixel-art de 32x32 condicionada por cinco tipos de mapas de control: bordes, profundidad, segmentacion, garabato y pose.
- Reemplazo de material y sujeto sobre una silueta dada (por ejemplo, un buho de esmeralda verde sobre la forma de un sprite existente).
- Seguimiento de contorno y lineas internas mediante el adaptador de bordes (fuerza 0,6).
- Conservacion de relaciones de profundidad con el adaptador de profundidad (fuerza 0,6).
- Agrupacion de pixeles por partes mediante el adaptador de segmentacion (fuerza 1,2).
- Transferencia de pose a partir de un esqueleto con el adaptador de pose (fuerza 1,0), con resultados no evaluados aun.
- Generacion automatica de mapas a partir de un PNG 32x32 con fondo transparente, sin necesidad de dibujarlos.
- Compatibilidad con las variantes Turbo (20 pasos) y Regular del modelo base.
- Condicionamiento por texto mediante el codificador Prism 60M.
- No dispone de tool calling, capacidades de agente ni procesamiento de lenguaje natural: es un modelo exclusivamente text-to-image.

## Casos de uso

- Prototipado de sprites para videojuegos indie: dado un sprite aprobado, generar variantes con materiales distintos (madera, metal, hielo) manteniendo la silueta y el contorno gracias al adaptador de bordes, acelerando la exploracion de estilos.
- Retexturizado masivo de assets: aplicar el adaptador de segmentacion para conservar las partes del sprite (cabeza, torso, arma) y sustituir el material con prompts concretos, util para packs tematicos de un mismo personaje.
- Creacion de variantes cromaticas y de material para tiendas o temporadas: a partir de un sprite base de 32x32, generar versiones con nuevos prompts (por ejemplo, "castillo de hierro oxidado") sin redibujar el contorno.
- Animacion basica por transferencia de pose: usar el adaptador de pose con esqueletos extraidos de sprites existentes para trasladar posturas a personajes nuevos, como esqueletos o goblins en la misma pose.
- Integracion en pipelines de CI/CD de assets: el script `draw_controlnet.py` genera hojas comparativas con cuatro semillas por peticion, lo que permite revisar y versionar resultados de forma automatizada.
- Generacion de mapas de control sin intervencion manual: el pipeline crea los mapas de borde, profundidad, segmentacion o pose a partir del propio sprite, lo que reduce el coste de preparacion de datos para artistas y disenadores.
- Docencia y experimentacion con ControlNet a baja escala: al ser un modelo de 62M con adaptadores de 17,4M, permite estudiar el efecto de la fuerza de control sobre un modelo de difusion pequeno en hardware modesto.

## Benchmarks y rendimiento

Evaluacion oficial con Turbo a 20 pasos y 4 semillas, frente a la guia libre (solo silueta rellena). 28 sujetos en 8 materiales nuevos cada uno:

| Adaptador (Turbo 20-step, 4 semillas) | Seguimiento del mapa: guia | Seguimiento del mapa: red | Exito: guia | Exito: red |
|---|---:|---:|---:|---:|
| Edge | 0,68 | 0,83 | 77,0% | 76,8% |
| Depth | 0,81 | 0,89 | 77,0% | 79,1% |
| Segmentation | 0,92 | 0,94 | 77,0% | 79,0% |
| Scribble | 0,91 | 0,94 | 77,0% | 67,6% |
| Scribble (contorno con margen de un pixel) | 0,91 | 0,94 | 77,0% | 77,1% |

| Adaptador (Regular, 1 semilla) | Seguimiento del mapa: guia | Seguimiento del mapa: red | Exito: guia | Exito: red |
|---|---:|---:|---:|---:|
| Edge | 0,68 | 0,80 | 82,1% | 82,1% |
| Depth | 0,87 | 0,90 | 82,1% | 86,2% |
| Segmentation | 0,93 | 0,93 | 82,1% | 83,5% |
| Scribble | 0,90 | 0,90 | 82,1% | 70,1% |
| Scribble (contorno con margen de un pixel) | 0,90 | 0,90 | 82,1% | 81,7% |

El adaptador de pose no tiene puntuacion publicada. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repositorio ocupa 0,3 GB (cinco adaptadores de 17,4M de parametros); sumado al modelo base de 62M y al codificador de texto Prism 60M, el conjunto es muy pequeno y cabe con holgura en GPUs de consumo.
- GPU recomendadas: al ser un modelo de 62M con adaptadores de 17,4M, cualquier GPU consumer reciente (RTX 3060 o superior, RTX 4090) deberia ser suficiente; no se publican requisitos oficiales.
- Cabe en GPU consumer: si, previsiblemente en practicamente cualquier GPU con 4-8 GB de VRAM; los modelos auxiliares de mapas (Depth Anything V2 Small, SAM 2.1 small, ViTPose++ large) anaden requisitos moderados.
- Opciones de despliegue: script oficial `draw_controlnet.py` del repositorio de GitHub; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion de imagen).
- Latencia y throughput estimados: no disponibles. El flujo Turbo emplea 20 pasos; no hay cifras de tiempo por imagen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice 62M ControlNet (adaptadores) | 17,4M por adaptador sobre base de 62M | 32x32 pixeles | Seguimiento de mapa 0,80-0,94; exito 67,6%-86,2% | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| Solstice 62M pixel-art (modelo base) | 62M | 32x32 pixeles | No disponible en esta ficha | Apache 2.0 (segun el repositorio base) | Hugging Face |
| ControlNet estandar para Stable Diffusion (referencia del paper 2302.05543) | Orden de cientos de millones | 512x512 o superior | No disponible | No disponible | Publico |
| Modelos comparables de pixel art de 32x32 con ControlNet | No disponible | No disponible | No disponible | No disponible | No disponible |

No se conocen alternativas publicas directamente comparables en el nicho de sprites de 32x32 con adaptadores ControlNet; los datos de los modelos de referencia no se han verificado en la informacion disponible.

## Limitaciones y advertencias

- Los adaptadores siguen el mapa de control mejor que la guia libre, pero no mejoran de forma clara el acierto del prompt: el exito con Scribble cae del 77,0% al 67,6% en Turbo y del 82,1% al 70,1% en Regular.
- Los mapas de garabato son imprecisos en torno a un pixel por diseno, ya que se generaron a partir de sprites terminados; no se probaron garabatos dibujados a mano.
- El adaptador de pose no esta evaluado; el extractor de pose falla sobre todo en ropas y cuerpos poco habituales, y en los ejemplos las patadas salieron mas bajas y el goblin no levanto los brazos como el caballero.
- Solo se probo con sprites generados por el propio Solstice; sprites procedentes de otras fuentes no se han testeado.
- Compatible unicamente con la version `d62-1224` (1.0) del modelo base; versiones anteriores no estan soportadas.
- La fuerza de control excesiva hace que el modelo siga el mapa a costa de ignorar el prompt; hay que ajustarla segun la tabla (0,6 para bordes y profundidad, 1,2 para segmentacion y garabato).
- La generacion de mapas de profundidad, segmentacion y pose descarga modelos auxiliares adicionales (Depth Anything V2 Small, SAM 2.1 small, ViTPose++ large) con sus propias licencias.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda conservar los avisos de licencia y atribucion.
- Riesgo de alucinacion en el sentido de materiales o detalles del prompt no reflejados fielmente en el sprite; el modelo tiene 0 descargas y 0 likes, por lo que no existe validacion de la comunidad.
- No hay datos sobre sesgos, idiomas soportados ni comportamiento fuera del dominio de pixel art.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThalisAI/solstice-62m-controlnet
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Repositorio de codigo: https://github.com/thalismind/solstice-62m
- Pagina de investigacion de ControlNet: https://github.com/thalismind/solstice-62m/tree/main/research/controlnet
- Pagina de investigacion de difusion factorizada: https://github.com/thalismind/solstice-62m/tree/main/research/factorized-diffusion
- Paper de referencia sobre ControlNet: https://arxiv.org/abs/2302.05543
- Depth Anything V2 Small: https://huggingface.co/depth-anything/Depth-Anything-V2-Small-hf
- SAM 2.1 small: https://huggingface.co/facebook/sam2.1-hiera-small
- ViTPose++ large: https://huggingface.co/usyd-community/vitpose-plus-large
- Perfil del autor: https://github.com/thalismind
