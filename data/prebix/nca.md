# prebix/nca

## Resumen

NCA v0.1 (Neural Core Architecture) es un modelo de seguimiento de entidades en video de tamano minimo (1.233.591 parametros) desarrollado por el autor prebix (Adnan Nkhilat) y publicado en Hugging Face. A diferencia de la mayoria de soluciones de vision por computador, no parte de pesos preentrenados: se ha entrenado al 100 % desde cero sobre datos sinteticos generados por el propio autor. El modelo procesa video fotograma a fotograma en CPU y devuelve instancias de objeto separadas con identidades persistentes, incluyendo posicion, tamano, color, movimiento y asociacion entre fotogramas.

La arquitectura combina un codificador CNN con tres nucleos comunicantes (64 canales cada uno) y un estado de memoria recurrente que se mantiene entre fotogramas. Las cabezas de salida siguen el esquema CenterNet (mapa de calor de centros, offset, tamano, embedding de identidad de 8 dimensiones, mascara de entidad, firma de color, clase y movimiento). La entrada se reduce a 128x80 pixeles y todas las cabezas operan sobre una rejilla de 20x32.

Es relevante ahora porque demuestra que es posible obtener resultados competitivos en seguimiento de instancias con un modelo de poco mas de un millon de parametros y ejecucion en CPU, lo que abre la puerta a despliegues en dispositivos sin GPU. No obstante, el propio autor lo presenta explicitamente como una version de investigacion v0.1, no apta todavia para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN encoder + 3 nucleos comunicantes (64 ch) + memoria recurrente; cabezas CenterNet-style |
| Parametros totales | 1.233.591 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision por fotograma con estado recurrente) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | MITNC-1.0 (MIT + NO CLAUDE), SPDX: LicenseRef-MITNC-1.0; source-available, no OSI |
| Formato de pesos | checkpoint PyTorch (`best.pt`, cargado con `weights_only=True`) |

## Arquitectura y entrenamiento

El modelo recibe fotogramas RGB redimensionados a 128x80 y los procesa mediante un codificador CNN que alimenta tres nucleos comunicantes de 64 canales cada uno, con un estado de memoria recurrente que persiste entre fotogramas. Los nucleos intercambian caracteristicas en cada paso, de modo que la identidad y el comportamiento frente a oclusiones emergen del estado recurrente y no solo de las cajas por fotograma. Las cabezas de salida, sobre una rejilla de 20x32, producen mapa de calor de centros, offset por celda hacia el centro de su instancia (para separar objetos que se tocan), tamano de caja, embedding de identidad L2-normalizado de 8 dimensiones por pixel, mascara de entidad, firma de color, clase y cabezas de movimiento/cambio.

El entrenamiento se realizo integramente desde cero sobre 7.200 clips sinteticos generados por el autor, sin datos de terceros: 4.600 clips digitales (motion graphics, UI, animacion 2D, juegos, infografias, texto cinetico, formas), 1.600 clips dificiles (objetos parecidos que se cruzan, oclusion y reaparicion, multitudes de 12 a 20, objetos diminutos, movimiento rapido, entradas y salidas, ventanas de UI solapadas con cursores) y 1.000 clips negativos (habitaciones vacias, senuelos estaticos, objetos que desaparecen y no vuelven, sombras y reflejos) orientados a evitar alucinaciones. Cada clip incluye mascaras y pistas exactas por instancia por construccion. El checkpoint publicado corresponde al paso 5.000 de una ejecucion de 6.000 pasos, interrumpida por falta de memoria (OOM) en el paso 5.300; se rescato y verifico el mejor checkpoint disponible.

## Capacidades

- Seguimiento de entidades en video fotograma a fotograma con identidades persistentes.
- Segmentacion de instancias con mascaras por objeto.
- Estimacion de posicion (centro), tamano (ancho y alto de caja), color y movimiento por instancia.
- Separacion de objetos que se tocan o se cruzan mediante la cabeza de offset y el embedding de identidad.
- Manejo de oclusiones y reapariciones gracias al estado recurrente.
- Ejecucion en CPU, sin GPU, con entrada de 128x80 y rejilla de 20x32.
- Capacidad anti-alucinacion entrenada con clips negativos (objetos que desaparecen y no vuelven, sombras, reflejos).
- No soporta tool calling, agentes, razonamiento textual ni capacidades multilingues: es un modelo puramente visual.

## Casos de uso

- Analisis de motion graphics y contenido digital: el modelo esta entrenado mayoritariamente con clips digitales (4.600 de 7.200) y demuestra buen rendimiento en texto cinetico, ventanas de UI, cursores y formas, por lo que es adecuado para auditar piezas de animacion o detectar elementos en videos de producto.
- Prototipado de seguimiento de objetos en CPU: al ejecutarse sin GPU y con 1,23 M de parametros, permite experimentar con pipelines de tracking en portatiles o dispositivos embebidos antes de invertir en modelos mayores.
- Investigacion sobre modelos desde cero: sirve como referencia reproducible de entrenamiento sintetico puro con anotaciones exactas por construccion, util para estudiar la emergencia de identidad en estado recurrente.
- Generacion de overlays de depuracion: el script `run_nca.py` produce un video lado a lado (original frente a vista del modelo con mascaras, puntos de centro e IDs), util para revisar visualmente el comportamiento de un tracker.
- Filtrado de contenido en escenas controladas: los clips negativos y la deteccion de objetos que desaparecen y no vuelven permiten usar el modelo como base para detectar presencia real frente a reflejos o senuelos en entornos digitales.
- Benchmark de tecnicas de asociacion: las cabezas de velocidad, color y embedding permiten comparar estrategias de asociacion de instancias (velocity + colour + embedding) en un modelo ligero y rapido de ejecutar.

## Benchmarks y rendimiento

Datos publicados en la model card (validacion retenida sobre mezcla sintetica con clips dificiles y negativos, y suite de fallos de 18 escenarios adversariales con tracker v2):

| Metrica | Valor |
|---|---|
| Val IoU (validacion retenida) | 0,940 |
| Centre F1 (validacion retenida) | 0,876 |
| Mean IoU (suite de fallos) | 0,937 |
| HOTA (suite de fallos) | 0,799 |
| IDF1 (suite de fallos) | 0,853 |
| Falsos positivos ghost/false-start | 0,01 por fotograma |
| IoU en oclusion larga | 0,983 |
| IDF1 en cruce de objetos parecidos | 0,961 |

No se han publicado resultados de benchmarks estandar (por ejemplo, MMLU, HumanEval o GSM8K, que no aplican a un modelo de vision) ni comparaciones con modelos de terceros en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 1,23 M de parametros y entrada de 128x80, el modelo esta disenado para ejecutarse en CPU y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; el autor indica ejecucion en CPU como modo principal.
- Cabe en GPU consumer: si, en cualquier GPU consumer actual; tambien en CPU sin GPU.
- Opciones de despliegue: script propio `run_nca.py` (carga `best.pt` con `weights_only=True`) y uso programatico mediante `load_v3` y `decode_instances` del modulo `model_v3`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se han publicado comparaciones con modelos de terceros en la informacion disponible. Como referencia de categoria, el modelo se situa en la familia de trackers de instancias ligeros (tipo CenterNet con asociacion por embedding), pero no se dispone de datos comparativos frente a alternativas concretas como ByteTrack, FairMOT o SORT en esta ficha.

| Modelo | Parametros | Contexto / entrada | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NCA v0.1 | 1,23 M | 128x80, rejilla 20x32 | Val IoU 0,940; HOTA 0,799 | MITNC-1.0 | Hugging Face (prebix/nca) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Multitudes densas de objetos casi identicos se fusionan: la segmentacion de la region es buena, pero la identidad individual dentro de la masa es debil.
- Paneles de UI oscuros y cursores se detectan mal; los objetos brillantes se detectan mucho mejor.
- Los cambios de iluminacion son un punto debil (el escenario de apariencia e iluminacion regresiono respecto al checkpoint anterior).
- La identidad en escenas reales es mas debil que en contenido digital, porque el entrenamiento es exclusivamente sintetico.
- Entrada muy pequena (128x80) y rejilla de 20x32: las mascaras son poco precisas, los objetos de unos 2 px son dificiles y los IDs pueden fragmentarse tras oclusiones largas en multitudes.
- Version v0.1 de investigacion: el autor advierte explicitamente que no debe tratarse como modelo de produccion ni de nivel startup.
- Licencia MITNC-1.0 (MIT + NO CLAUDE): source-available, no es open source OSI; conviene revisar el archivo LICENSE antes de cualquier uso comercial o de redistribucion.
- Riesgo de alucinacion mitigado con clips negativos, pero no eliminado; los falsos positivos ghost/false-start se situan en 0,01 por fotograma en la suite de fallos.
- No hay datos de cuantizacion, idiomas ni benchmarks estandar; el modelo no procesa lenguaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/prebix/nca
- Licencia (archivo LICENSE en el repositorio del modelo): https://huggingface.co/prebix/nca/blob/main/LICENSE
- Demo mencionada en la model card: `demo-digital.mp4` (referenciada en el repositorio, sin URL directa disponible)
- No se han encontrado papers, blogs, repositorios adicionales ni demos externas en la informacion proporcionada.
