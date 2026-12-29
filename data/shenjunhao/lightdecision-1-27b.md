# shenjunhao/lightdecision-1-27b

## Resumen

LightDecision-1 27B es un modelo multimodal de decision de vocabulario abierto desarrollado por el usuario de Hugging Face shenjunhao, con proyecto asociado en GitHub y pagina web propios. Su interfaz toma un estado visual o textual, una consulta y un conjunto de opciones escritas en lenguaje natural, y devuelve una probabilidad para cada opcion en un unico forward pass. Esa misma interfaz sirve para elegir una accion, comparar respuestas y aplicar una rubrica de evaluacion.

El modelo parte de Qwen/Qwen3.5-27B como base y se afina para la tarea de decision probabilistica multimodal, con pipeline image-text-to-text. Con 27.000 millones de parametros y pesos en safetensors (52,2 GB de repositorio), se posiciona como alternativa open source (licencia MIT) a modelos propietarios de decision como GPT-6 Luna Decision en tareas de entornos interactivos y embodied.

Su relevancia actual radica en que sustituye el paradigma de "generar la respuesta" por el de "puntuar las alternativas de forma conjunta", lo que reduce el coste de evaluacion cuando el espacio de acciones es conocido y permite obtener distribuciones calibradas de probabilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (derivado de Qwen/Qwen3.5-27B, finetune); detalles de la capa visual no disponibles |
| Parametros totales | 27B |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La informacion disponible indica que LightDecision-1 27B es un finetune de Qwen/Qwen3.5-27B orientado a decision probabilistica sobre opciones en lenguaje natural, con entrada de imagen y texto. La model card no detalla la arquitectura interna del adaptador multimodal, la estrategia de fusion visual ni el numero de tokens de entrenamiento.

El punto diferencial del modelo es su interfaz: en lugar de generar texto libre, puntua conjuntamente un conjunto de opciones en un solo forward pass y devuelve una probabilidad por opcion. El articulo asociado (arXiv:2611.37375) y el repositorio de GitHub deberian contener los detalles de datos de entrenamiento, objetivos de perdida y posibles fases de RLHF o DPO, pero esos datos no estan incluidos en la informacion proporcionada y por tanto se marcan como no disponibles.

## Capacidades

- Decision probabilistica de vocabulario abierto: recibe estado (visual o textual), consulta y opciones en lenguaje natural, y devuelve una probabilidad por opcion.
- Seleccion de acciones en entornos interactivos: evaluado en GameWorld (progress y success rate).
- Razonamiento encarnado (embodied): evaluado en EmbodiedBench-ALFRED.
- Comparacion de respuestas y aplicacion de rubricas mediante la misma interfaz de puntuacion.
- Procesamiento multimodal image-text-to-text heredado de la base Qwen3.5-27B.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes multi-paso: no documentado explicitamente, aunque los benchmarks de entornos interactivos sugieren uso en bucles de decision.
- Capacidades multilingues: no disponible.
- Modo thinking o etiquetas think: no disponible.

## Casos de uso

- Seleccion de acciones en agentes de videojuegos o simuladores: dado el estado renderizado de la pantalla y el conjunto de acciones legales, el modelo puntua cada accion y elige la de mayor probabilidad; su resultado en GameWorld (41,33 de progress y 17,65 de success rate) lo respalda para este escenario.
- Roboting domestico y manipulacion de objetos: en tareas del estilo ALFRED, el modelo evalua opciones de accion a partir de la observacion visual y la instruccion linguistica, tal como se mide en EmbodiedBench-ALFRED.
- Sistemas de recomendacion con restricciones: presentando al modelo un estado de usuario y un conjunto finito de items, devuelve probabilidades que pueden ordenarse para priorizar.
- Evaluacion automatica por rubrica: dada una respuesta candidata y una rubrica explicita, el modelo asigna probabilidad de cumplimiento, util como filtro de calidad en pipelines de datos.
- Enrutamiento de peticiones en entornos LLM: puntuando en un solo forward pass las opciones de modelo, herramienta o flujo, se puede construir un router probabilista sin generacion de texto.
- Comparacion A/B de respuestas generadas: en lugar de pedir al modelo que genere una preferencia, se puntuan las dos alternativas conjuntamente y se obtiene una probabilidad calibrada comparable entre pares.
- Toma de decisiones en entornos simulados de investigadores: evaluacion rapida de politicas candidatas con probabilidad por accion, util en laboratorios de aprendizaje por refuerzo.

## Benchmarks y rendimiento

Resultados publicados en la model card (porcentajes; en negrita el mejor de cada fila en el original). Los modelos comparados son la base Qwen3.5-27B, WeMM-JEV-27B, Jev 1.14, Clef-Omni y GPT-6 Luna Decision.

| Benchmark · metrica | LightDecision-1 27B | Qwen3.5-27B | WeMM-JEV-27B | Jev 1.14 | Clef-Omni | GPT-6 Luna Decision |
|---|---|---|---|---|---|---|
| GameWorld · Progress ↑ | 41,33 | 24,62 | 33,91 | 30,51 | 22,13 | 36,03 |
| GameWorld · Success rate ↑ | 17,65 | 6,47 | 12,94 | 11,18 | 5,29 | 17,06 |
| EmbodiedBench-ALFRED · Success rate ↑ | no disponible (tabla truncada en la informacion proporcionada) | no disponible | no disponible | no disponible | no disponible | no disponible |

Nota: la model card tambien menciona metricas Soft Brier, Decision Index y latencia local, pero las filas correspondientes no estan incluidas en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 54-60 GB, teniendo en cuenta 27B de parametros y el repositorio de 52,2 GB en safetensors.
- GPU recomendadas para precision completa: NVIDIA H100 (80 GB), A100 80 GB, o configuraciones multi-GPU 2xA6000/2xRTX 4090.
- En cuantizacion de 8 bits: cabe en una GPU de 40-48 GB (A6000, L40S, A100 40 GB), con margen limitado.
- En cuantizacion de 4 bits: cabe en GPU de consumo como RTX 4090 (24 GB), aunque la rama visual y el overhead de cuantizacion deben verificarse caso por caso; no hay datos de soporte oficial publicados.
- Opciones de despliegue: vLLM, TGI y llama.cpp/GGUF son las vias habituales para un modelo de este tipo, pero la informacion proporcionada no documenta compatible concreta (no hay pesos GGUF publicados en el repositorio).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Sobre benchmarks disponibles | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LightDecision-1 27B | 27B | no disponible | GameWorld progress 41,33; success 17,65 | MIT | Hugging Face, GitHub |
| Qwen3.5-27B (base) | 27B | no disponible | GameWorld progress 24,62; success 6,47 | no disponible | Hugging Face |
| WeMM-JEV-27B | 27B | no disponible | GameWorld progress 33,91; success 12,94 | no disponible | no disponible |
| Jev 1.14 | no disponible | no disponible | GameWorld progress 30,51; success 11,18 | no disponible | no disponible |
| Clef-Omni | no disponible | no disponible | GameWorld progress 22,13; success 5,29 | no disponible | no disponible |
| GPT-6 Luna Decision | propietario | no disponible | GameWorld progress 36,03; success 17,06 | propietaria | API |

LightDecision-1 27B supera a todos los modelos comparados en GameWorld en las dos metricas reportadas, con una mejora de progress de 7,3 puntos sobre GPT-6 Luna Decision y de 16,71 puntos sobre su base Qwen3.5-27B.

## Limitaciones y advertencias

- La model card es vaga en detalles de entrenamiento: no se documentan datos, contexto, idiomas ni receta de RLHF/DPO, lo que dificulta auditar sesgos o reproducir el resultado.
- No hay informacion publicada sobre sesgos, tasa de alucinacion ni comportamiento fuera de los benchmarks de entornos interactivos.
- El modelo asume un conjunto de opciones finito y en lenguaje natural: no genera texto libre de alta calidad por si mismo (o al menos no esta documentado).
- La licencia MIT es permisiva y permite uso comercial, pero los terminos de la base Qwen3.5-27B deberian revisarse si el finetune hereda restricciones; la informacion proporcionada no lo aclara.
- El repositorio ocupa 52,2 GB y requiere infraestructura de inferencia significativa; no hay pesos cuantizados publicados, lo que limita su uso en hardware de consumo sin cuantizacion propia.
- La tabla de benchmarks esta parcialmente truncada en la informacion recibida; los resultados de EmbodiedBench-ALFRED y las metricas de calibracion (Soft Brier, Decision Index, latencia) no se han podido recoger.
- Conviene tratar los numeros de GameWorld como resultados del autor sin replicacion independiente disponible.

## Enlaces

- Hugging Face: https://huggingface.co/shenjunhao/lightdecision-1-27b
- Articulo (arXiv): https://arxiv.org/abs/2611.37375
- Pagina del proyecto: https://lightdecision.github.io/
- Repositorio GitHub: https://github.com/LightDecision/lightdecision-1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
