# YashDT/ministral-3b-toolrl-grpo-filtered-seed2

## Resumen

Ministral 3B tool calling (GRPO cold start, filtered prompts, seed 2) es un adaptador LoRA entrenado sobre el modelo base `mistralai/Ministral-3-3B-Instruct-2512-BF16`, desarrollado por YashDT (Yash D. Thapliyal) como parte de un estudio comparativo entre fine-tuning supervisado (SFT) y aprendizaje por refuerzo con GRPO para la tarea de tool calling. El adaptador no es un modelo completo: se carga sobre el modelo base de Mistral AI mediante PEFT y modifica los pesos de las proyecciones de atencion y MLP para especializar al modelo en la generacion de llamadas a funciones con el formato nativo de Mistral.

El problema que aborda es la fiabilidad en la generacion de llamadas a herramientas (function calling), un cuello de botella habitual en pipelines de agentes. El entrenamiento se realizo sobre la mezcla de datos de ToolRL (ToolACE, xLAM y Hammer, 3.276 filas), con una recompensa de grano fino que combina formato y correccion. El adaptador tiene rango 32 y se distribuye en safetensors con licencia Apache 2.0, lo que facilita su uso comercial.

Es relevante ahora porque documenta de forma reproducible (codigo, curvas de entrenamiento y resultados por semilla) una receta de RL aplicada a un modelo pequeno de 3B, y publica metricas en benchmarks de tool calling como BFCL v4 y API-Bank. Aun asi, se trata de un artefacto de investigacion con muy poca adopcion (15 descargas, 0 likes) y resultados de una unica semilla.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Mistral 3 3B Instruct) con adaptador LoRA (PEFT) |
| Parametros totales | no disponible (modelo base de 3B; el adaptador LoRA anade un subconjunto, no cuantificado en la informacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (adaptador en BF16; el modelo base se distribuye en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA cargable con PEFT); repo de 0,2 GB |
| Modelo base | mistralai/Ministral-3-3B-Instruct-2512-BF16 (revision ef287ce) |
| Libreria | peft (compatible con transformers, Mistral3ForConditionalGeneration) |
| Rango LoRA | 32, alpha 64, dropout 0,05, proyecciones de atencion y MLP, BF16 |
| Formato de tool call | `[TOOL_CALLS]name[ARGS]{...}` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un transformer decoder-only del modelo Ministral 3 3B Instruct. El entrenamiento emplea LoRA de rango 32 y alpha 64 con dropout de 0,05 sobre las proyecciones de atencion y MLP, en precision BF16. La rama concreta de esta ficha es `grpo_filtered`, semilla 2: 369 pasos de entrenamiento sobre 1.478 prompts o filas, partiendo de la mezcla de entrenamiento de ToolRL (ToolACE, xLAM y Hammer, 3.276 filas en total). La recompensa es de tipo `fine_grained`, que combina la correccion del formato de la llamada con la exactitud de los argumentos, al estilo de ToolRL.

La innovacion principal es metodologica: el autor compara SFT frente a GRPO (con arranque en frio y filtrado de prompts) bajo un protocolo reproducible con codigo, curvas en W&B y ficheros de evaluacion en el repositorio. No se documentan en la informacion disponible detalles sobre la composicion exacta de tokens, el uso de RLHF/DPO adicional ni innovaciones de inferencia como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de llamadas a herramientas (tool calling / function calling) en el formato nativo de Mistral: `[TOOL_CALLS]name[ARGS]{...}`.
- Produccion de argumentos estructurados en JSON dentro de la llamada, con recompensa orientada a la correccion de valores.
- Razonamiento de un solo turno orientado a seleccionar la funcion adecuada y rellenar sus parametros (evaluado en BFCL v4 single-turn y API-Bank).
- Capacidades generales heredadas del modelo base Ministral 3 3B Instruct (generacion de texto, instrucciones), aunque no se detallan en la informacion.
- Soporte multilingue: no disponible en la informacion (depende del modelo base).
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Agentes de automatizacion de tareas: el adaptador puede integrarse en un bucle de agente para traducir intenciones en lenguaje natural a llamadas de API concretas, aprovechando su especializacion en el formato nativo de Mistral y su buena puntuacion en BFCL Non-Live AST (86,56).
- Enrutamiento de peticiones a microservicios: dado un catalogo de funciones, el modelo selecciona el endpoint y construye los parametros, lo que encaja en pasarelas internas que necesitan llamadas estructuradas y verificables.
- Asistentes de operaciones con herramientas internas: consulta de bases de datos, creacion de tickets o envio de correos mediante funciones declaradas, con la ventaja de que el adaptador es ligero (0,2 GB) y se superpone a un base de 3B desplegable en hardware modesto.
- Evaluacion y benchmarking de pipelines de function calling: al publicar ficheros de evaluacion y resultados por semilla, sirve como referencia reproducible para comparar estrategias SFT frente a GRPO en un equipo de investigacion.
- Prototipado de asistentes sobre modelos pequenos: permite experimentar con tool calling en entornos con VRAM limitada sin recurrir a modelos de decenas de miles de millones de parametros.
- Extraccion estructurada de datos hacia APIs: convertir texto libre en llamadas de escritura (por ejemplo, alta de registros) donde el formato estricto y la validacion de argumentos son criticos.
- Base para fine-tuning posterior: al ser un adaptador LoRA Apache 2.0 sobre un base abierto, un equipo puede continuar el entrenamiento con su propio catalogo de herramientas.

## Benchmarks y rendimiento

Resultados de la unica ejecucion de entrenamiento reportada (decodificacion greedy, exactitud en %):

| Benchmark | Resultado |
|---|---|
| Validacion local, exact match (363 items) | 77,69 |
| API-Bank, estricto (597 items) | 63,82 |
| API-Bank, valores normalizados | 68,84 |
| BFCL v4 single-turn, agrupado (3.641 items) | 77,45 |
| BFCL Non-Live AST | 86,56 |
| BFCL Live | 71,13 |

Estos numeros provienen de una sola semilla; el autor advierte explicitamente de ello. No se aportan comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El adaptador ocupa 0,2 GB; el modelo base de 3B en BF16 requiere aproximadamente 6-7 GB de VRAM solo para pesos, mas la memoria de activaciones y cache KV.
- GPU recomendadas: no especificadas en la informacion. Por tamano del base, una GPU consumer de 8-12 GB (por ejemplo, RTX 3060 12 GB, RTX 4070) seria suficiente en BF16 con contexto moderado; A100/H100 no son necesarias.
- Cabe en GPU consumer: si, segun el tamano del modelo base (3B), aunque el dato no lo confirma el autor.
- Opciones de despliegue: carga mediante `peft.PeftModel` y `transformers` (`Mistral3ForConditionalGeneration`); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone en la informacion de resultados de modelos comparables. Como referencia estructural, el adaptador se compara implicitamente con las otras ramas del mismo estudio (SFT y otras semillas de GRPO), pero no se aportan sus cifras en esta ficha.

| Modelo | Parametros | Contexto | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (GRPO filtered, seed 2) | 3B (base) + LoRA r32 | no disponible | Si, formato Mistral | Apache 2.0 | Hugging Face (15 descargas) |
| Modelo base Ministral 3 3B Instruct | 3B | no disponible | Capacidad general | Apache 2.0 (segun el autor) | Hugging Face |
| Otras ramas del estudio (SFT, otras semillas) | 3B (base) + LoRA | no disponible | Si | Apache 2.0 | Repositorio del autor |

## Limitaciones y advertencias

- Resultados de una unica semilla: el propio autor advierte que las cifras provienen de un solo entrenamiento, por lo que la varianza entre semillas no esta cuantificada en esta ficha.
- Es un adaptador LoRA, no un modelo autonomo: requiere cargar el base `mistralai/Ministral-3-3B-Instruct-2512-BF16` en la revision `ef287ce`; un cambio de revision puede alterar el comportamiento.
- Adopcion muy baja (15 descargas, 0 likes) y sin pipeline declarado: no hay evidencia de uso en produccion ni validacion externa.
- Riesgo de alucinacion en nombres de funciones o argumentos: aunque el entrenamiento penaliza errores de formato y valores, no se documentan tasas de fallo en produccion ni mecanismos de validacion adicionales.
- Sesgos: no documentados en la informacion; heredables del modelo base y de los datasets ToolACE, xLAM y Hammer.
- Idiomas y contexto: no disponibles; no se confirma el soporte multilingue ni la ventana de contexto efectiva.
- Licencia Apache 2.0 favorable a uso comercial, pero conviene verificar las condiciones del modelo base y de los datasets de entrenamiento antes de desplegar.
- Formato de tool call especifico de Mistral: la integracion con frameworks de agentes requiere adaptar el parser a `[TOOL_CALLS]name[ARGS]{...}`.

## Enlaces

- Hugging Face: https://huggingface.co/YashDT/ministral-3b-toolrl-grpo-filtered-seed2
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512-BF16
- Codigo, resultados e informe: https://github.com/YashDThapliyal/ministral-toolrl
- Blog del autor: https://yashdthapliyal.com/blog/ministral-toolrl.html
- Informe W&B: https://forge.coreweave.com/wandb/yashdt4321-university-of-california-berkeley/ministral-toolrl/reports/ministral-toolrl-SFT-vs-GRPO-for-tool-calling--VmlldzoxODM5MzkxNw
