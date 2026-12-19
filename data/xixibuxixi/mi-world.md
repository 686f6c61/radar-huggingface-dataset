# xixibuxixi/MI-World

## Resumen

MI-World (Multi-Inhabitant World Models with 3D Evolution) es un modelo de mundo interactivo multi-agente desarrollado por Kaixi Cong, Ruicheng Zhang, Zunnan Xu, Zhizhou Zhong, Xinyu Wang, Jiankang Deng, Jun Zhou y Shangchen Zhou, asociado a una publicacion en ICLR 2027. A diferencia de los modelos de lenguaje o de video generativo convencionales, MI-World mantiene un estado de mundo 3D persistente y editable representado como una rejilla de vóxeles, sobre el que operan varios agentes (NPC) de forma simultanea.

El sistema se organiza en dos escritores complementarios: un Global World Writer que reconstruye la escena global a partir de observaciones de dos vistas (profundidad, pose y semantica) y un Local World Writer que modela la dinamica y las transiciones de eventos. La generacion visual se realiza con un renderizador causal de 4 pasos destilado mediante DMD (Distribution Matching Distillation) sobre el VAE de video Wan2.1, y las decisiones de los agentes se toman con una politica NPC condicionada por texto y con multiples horizontes temporales.

El repositorio de Hugging Face (xixibuxixi/MI-World) contiene unicamente los pesos de inferencia, con un total de 11,42 GiB repartidos en 8 ficheros verificados por SHA-256, bajo licencia Apache 2.0 (con excepciones en componentes derivados de VGGT y Wan2.1). Es relevante ahora porque propone una alternativa a los world models puramente 2D o de video: un estado 3D editable y persistente que permite coherencia espacial entre multiples habitantes y edicion del mundo en tiempo de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sistema multi-componente: observer VGGT de dos vistas, VAE 3D de voxeles, Rectified Latent Flow, Local World Writer, renderizador causal DMD de 4 pasos y politica NPC multi-horizonte |
| Parametros totales | no disponible (el repositorio indica 11,42 GiB de pesos de inferencia, sin desglose de parametros) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en punto flotante, sin variantes GGUF/INT4/INT8 publicadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con excepciones upstream para VGGT y Wan2.1) |
| Formato de pesos | PyTorch (`.pt`, `.pth`) con `weights_only=True`; vocabulario en JSON |

## Arquitectura y entrenamiento

MI-World se estructura en torno a un estado de mundo 3D persistente basado en vóxeles, con un vocabulario unificado de 402 clases de bloques (VoxeLibre). El Global World Writer consta de dos etapas: un observer derivado de VGGT que estima profundidad, pose y semantica a partir de dos vistas (checkpoint en el paso 20.000), y un VAE 3D calibrado que comprime y reconstruye el volumen de vóxeles con una rejilla de 48³ a un latente de 12³ x 32 (paso 8.000), acompanado de un completer Rectified Latent Flow con EMA (paso 18.000). El Local World Writer (paso 3.000) modela la dinamica local y las transiciones de eventos.

La generacion visual la realiza un renderizador causal de 4 pasos destilado con DMD (paso 100, con EMA), que tambien se instancia por separado como backbone de politica congelado. El VAE de video empleado es el de Wan2.1. La politica NPC (paso 3.000) es condicionada por texto y opera con multiples horizontes temporales, lo que permite que varios habitantes actuen de forma coordinada sobre el mismo estado de mundo. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de video condicionada por un estado de mundo 3D persistente y editable.
- Razonamiento espacial 3D mediante reconstruccion de profundidad, pose y semantica a partir de dos vistas.
- Edicion del estado de mundo en tiempo de inferencia (rejilla de voxeles con 402 clases de bloques).
- Simulacion multi-agente: politica NPC condicionada por texto con multiples horizontes temporales.
- Modelado de dinamica y transiciones de eventos mediante el Local World Writer.
- Renderizado causal eficiente en 4 pasos (destilacion DMD).
- No se ha documentado soporte de tool calling, function calling ni capacidades multilingues.

## Casos de uso

- Simulacion de entornos 3D interactivos: el modelo mantiene un estado de voxeles persistente que permite editar el mundo y observar la evolucion de la escena entre pasos, adecuado para prototipar videojuegos o entornos de entrenamiento.
- Generacion de video con coherencia espacial: al condicionar el renderizado sobre un estado 3D explicito, se reducen las inconsistencias geometricas tipicas de los modelos de video puramente 2D.
- Investigacion en world models multi-agente: la politica NPC multi-horizonte y el Local World Writer permiten estudiar coordinacion y dinamica de varios habitantes sobre un mismo mundo.
- Entrenamiento de agentes embodied: el estado 3D editable sirve como entorno sintetico para politicas de navegacion o manipulacion, con observaciones renderizadas por el estudiante DMD.
- Prototipado de escenas voxelizadas: el vocabulario de 402 clases y el VAE 3D calibrado permiten reconstruir y completar escenas a partir de dos vistas, util para edicion 3D asistida.
- Demostraciones academicas de reconstruccion y generacion: el observer VGGT y el completer Rectified Latent Flow pueden emplearse por separado para tareas de reconstruccion de profundidad y pose o de completado de volumen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el bundle de pesos ocupa 11,42 GiB, por lo que se requiere al menos esa cantidad de memoria mas el overhead de activaciones y del VAE de Wan2.1.
- GPU recomendadas: no disponibles en la informacion proporcionada; por el tamano del bundle, se espera que sea necesario al menos una GPU con 24 GB o superior, aunque no hay confirmacion oficial.
- Cabe en consumer GPU: no confirmado; el bundle de 11,42 GiB sugiere que podria cargarse en GPUs de 24 GB (RTX 3090/4090) si el overhead de inferencia es moderado, pero no hay datos oficiales.
- Opciones de despliegue: el repositorio proporciona un paquete Python (`python -m miworld verify` y `python -m miworld smoke --local-only`) y descarga via `huggingface-cli`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MI-World | no disponible (11,42 GiB de pesos) | no disponible | sin benchmarks publicados | Apache 2.0 (con excepciones VGGT/Wan2.1) | Hugging Face (xixibuxixi/MI-World) |
| VGGT | no disponible | no disponible | no disponible | licencia upstream de VGGT | GitHub facebookresearch/vggt |
| Wan2.1 | no disponible | no disponible | no disponible | licencia upstream de Wan2.1 | GitHub Wan-Video/Wan2.1 |
| World models de video 2D (genericos) | no disponible | no disponible | no disponible | variable | variable |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con alternativas de la misma categoria; las filas de VGGT y Wan2.1 se incluyen porque son componentes upstream declarados por el autor.

## Limitaciones y advertencias

- No hay resultados de benchmarks publicados, por lo que el rendimiento real no puede verificarse con datos objetivos.
- El repositorio contiene unicamente pesos de inferencia (`weights_only=True`, sin estados de optimizador ni RNG); no se distribuye codigo de entrenamiento en el propio repositorio.
- El observer global deriva de VGGT y el VAE de video de Wan2.1, por lo que estan sujetos a las licencias upstream y no solo a Apache 2.0; es necesario revisar ambas antes de uso comercial.
- No se documentan idiomas soportados ni capacidades multilingues.
- No se documentan tipos de cuantizacion ni formatos GGUF, lo que limita el despliegue en entornos con poca memoria.
- El modelo esta orientado a investigacion (ICLR 2027) y no se ha validado en produccion; el riesgo de artefactos en la generacion de video y de incoherencias en el estado de voxeles no esta cuantificado.
- No se dispone de informacion sobre sesgos, composicion del dataset ni proceso de alineacion (RLHF/DPO).
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/xixibuxixi/MI-World
- VGGT (componente upstream): https://github.com/facebookresearch/vggt
- Wan2.1 (componente upstream): https://github.com/Wan-Video/Wan2.1
- Fichero de verificacion de pesos: `weights.json` dentro del repositorio de Hugging Face
