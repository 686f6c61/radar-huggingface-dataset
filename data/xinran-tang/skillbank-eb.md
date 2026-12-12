# XinRan-Tang/skillbank-eb

## Resumen

SkillBank para Earth-Bench (skillbank-eb) es un repositorio de artefactos de conocimiento, no un modelo de pesos. Lo publica XinRan-Tang como parte del proyecto SkillEarth, un marco de evolucion de habilidades ("skill evolution") que ensena a agentes de proposito general a operar sobre datos geoespaciales y de teledeteccion. El repositorio contiene ficheros `SKILL.md` reutilizables que describen como resolver flujos de uso de herramientas del benchmark Earth-Bench, incluyendo tareas espectrales, de producto y RGB.

Cada skill registra cuando aplica, un plan de ejecucion, reglas de enrutamiento de observaciones fundamentadas y las interfaces de herramienta necesarias. El unico backbone soportado en esta version es Qwen3-4B-Instruct (variante 2507), con modos de planificacion automatica (AP) e instruccion (IF). El repositorio tiene un tamano de 0,0 GB, cero descargas y cero likes en el momento de la consulta, y no declara licencia ni idiomas.

La relevancia de este artefacto es metodologica: propone separar el conocimiento procedimental (las skills) del modelo base, de forma que un agente pequeno de 4B parametros pueda ejecutar tareas geoespaciales multi-paso guiado por skills extraidas y evolucionadas. Es material complementario del paper arXiv:2611.15481, no un checkpoint entrenado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no aplica (repositorio de skills en Markdown; el backbone referenciado es Qwen3-4B-Instruct) |
| Parametros totales | no disponible (el backbone Qwen3-4B-Instruct tiene ~4B, dato no declarado en el repo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no aplica; contenido en ficheros `SKILL.md` (texto Markdown) |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado ni pesos. Su unidad es el fichero `SKILL.md`, que codifica una habilidad procedimental con cuatro componentes declarados: condicion de aplicabilidad, plan de ejecucion, reglas de enrutamiento de observaciones fundamentadas y las interfaces de herramienta requeridas. La estructura de directorios es `qwen3-4b-instruct-2507/<skill-name>/SKILL.md`, es decir, las skills estan especializadas por backbone.

El marco SkillEarth, descrito en el paper asociado, propone la evolucion de skills como mecanismo para que agentes de proposito general adquieran competencia en dominios de observacion de la Tierra sin reentrenamiento del modelo base. No se detalla en la informacion disponible el numero de tokens, la composicion del dataset de entrenamiento ni si hubo RLHF o DPO; el artefacto publicado es el banco de skills resultante, no el proceso de optimizacion. El uso previsto es copiar el directorio del backbone dentro de `skillbank/` del repositorio SkillEarth para que el runner de Earth-Bench lo cargue.

## Capacidades

- Proporciona skills para flujos de uso de herramientas de Earth-Bench en tareas espectrales, de producto y RGB.
- Soporta dos modos de operacion: planificacion automatica (AP) e instruccion (IF).
- Define reglas de enrutamiento de observaciones fundamentadas para encadenar pasos multi-herramienta.
- Especifica las interfaces de herramienta necesarias para cada skill, lo que facilita la integracion con el runner.
- Orientado a agentes de proposito general (backbone Qwen3-4B-Instruct) en lugar de modelos especializados de teledeteccion.
- No incluye capacidades de generacion, vision, audio ni tool calling por si mismo; estas dependen del backbone y del runner.

## Casos de uso

- Evaluacion de agentes geoespaciales: cargar el banco en el runner de Earth-Bench para medir el rendimiento de Qwen3-4B-Instruct en modos AP e IF con skills guiadas.
- Reproduccion de resultados del paper: colocar el directorio `qwen3-4b-instruct-2507` en `skillbank/` para replicar los experimentos publicados en arXiv:2611.15481.
- Desarrollo de pipelines de teledeteccion asistidos por agente: usar las skills como plantillas de planes de ejecucion para tareas espectrales y de producto.
- Punto de partida para nuevas skills: extender el banco con nuevas habilidades siguiendo el formato `SKILL.md` documentado.
- Integracion en entornos de investigacion: incorporar el banco a flujos de experimentacion con agentes de 4B parametros en lugar de modelos mayores.
- Comparativa de estrategias de prompting frente a skills: usar el banco como referencia para contrastar ejecucion guiada por skills con ejecucion end-to-end.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El paper asociado (arXiv:2611.15481) reporta comparaciones cuantitativas con agentes de teledeteccion existentes en OpenEarth-Bench (modo end-to-end) y Earth-Bench (modo IF), pero los valores numericos no se incluyen en la informacion proporcionada.

## Requisitos de hardware

- Al no contener pesos, el repositorio no requiere VRAM por si mismo; el coste depende del backbone Qwen3-4B-Instruct.
- Un modelo de ~4B parametros en cuantizacion de 4 bits requiere del orden de 2-3 GB de VRAM; en FP16, en torno a 8 GB. Estos valores son estimaciones generales, no datos declarados en el repositorio.
- GPU consumer como RTX 4090 o RTX 3090 pueden alojar el backbone en FP16; GPUs de datacenter (A100, H100) permiten mayor throughput y lotes mayores.
- Opciones de despliegue del backbone: vLLM, llama.cpp, Ollama o TGI, segun el formato de pesos que se obtenga por separado del repositorio de Qwen.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Artefacto | Tipo | Backbone | Benchmark | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| skillbank-eb (este) | Banco de skills | Qwen3-4B-Instruct | Earth-Bench (AP e IF) | no disponible | Hugging Face |
| skillbank-oea | Banco de skills | no disponible | OpenEarth-Bench | no disponible | Hugging Face |
| Modelos de pesos de Qwen3-4B-Instruct | Modelo base | no aplica | no disponible | no disponible en esta ficha | Hugging Face |

No se dispone de datos de rendimiento comparado en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo: no puede usarse para inferencia directa sin el backbone y el runner de SkillEarth.
- Solo cubre el backbone Qwen3-4B-Instruct (2507); no hay garantia de compatibilidad con otros modelos.
- Licencia no declarada: no se puede asumir uso comercial sin consultar al autor.
- Idiomas no declarados; el contenido de las skills esta en el formato del benchmark, presumiblemente en ingles.
- Repositorio sin descargas ni likes: no hay evidencia de validacion por la comunidad.
- El rendimiento depende enteramente del backbone, del runner y de la correcta instalacion en `skillbank/`.
- Riesgo de que las skills queden desactualizadas respecto a versiones futuras de Earth-Bench o de Qwen3.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/XinRan-Tang/skillbank-eb
- Paper: https://arxiv.org/abs/2611.15481
- Pagina del proyecto: https://xinr-tang.github.io/SkillEarth-homepage/
- SkillBank para OpenEarth-Bench: https://huggingface.co/XinRan-Tang/skillbank-oea
