# YashDT/ministral-3b-toolrl-grpo-seed0

## Resumen

`YashDT/ministral-3b-toolrl-grpo-seed0` es un adaptador LoRA entrenado sobre el modelo base `mistralai/Ministral-3-3B-Instruct-2512-BF16` (revisión `ef287ce`) para especializarlo en tool calling y function calling. Lo desarrolla YashDT (Yash D. Thapliyal) como parte de un estudio comparativo entre ajuste supervisado (SFT) y optimización por política con recompensa (GRPO) aplicados a la tarea de invocar herramientas. El adaptador se publica bajo licencia Apache 2.0 y ocupa 0,2 GB en el repositorio, lo que corresponde únicamente a los pesos LoRA y no al modelo completo.

El modelo base Ministral 3 3B es un transformer denso de aproximadamente 3.000 millones de parámetros de Mistral AI, en su variante Instruct de diciembre de 2025 y precisión BF16. Sobre él se aplica un LoRA de rango 32 y alpha 64 con dropout 0,05, cubriendo proyecciones de atención y MLP, entrenado en BF16. El adaptador no modifica la arquitectura subyacente ni la ventana de contexto del modelo base, sino que redirige el comportamiento de generación hacia el formato nativo de llamadas a herramientas `[TOOL_CALLS]name[ARGS]{...}`.

La relevancia de esta ficha es doble: por un lado, ofrece un artefacto listo para usar en pipelines de agentes que necesiten invocación de funciones con un modelo de 3B parámetros; por otro, documenta de forma reproducible (código, curvas de entrenamiento y ficheros de evaluación públicos) el rendimiento de una única semilla de GRPO, lo que permite contrastar la metodología con alternativas SFT. El entrenamiento se realizó sobre la mezcla de ToolRL (ToolACE, xLAM y Hammer, 3.276 filas) durante 819 pasos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Ministral 3 3B Instruct) con adaptador LoRA (PEFT) |
| Parametros totales | ~3.000 millones en el modelo base; adaptador LoRA de rango 32 (tamano de repo 0,2 GB) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | no disponible; el adaptador se publica en safetensors BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA PEFT); requiere el modelo base en BF16 |
| Modelo base | mistralai/Ministral-3-3B-Instruct-2512-BF16 (revision ef287ce) |
| Libreria | peft |
| Rango LoRA / alpha / dropout | 32 / 64 / 0,05 |
| Modulos adaptados | proyecciones de atencion y MLP |
| Precisión de entrenamiento | BF16 |
| Dataset de entrenamiento | ToolRL mix: ToolACE, xLAM, Hammer (3.276 filas) |
| Pasos de entrenamiento | 819 |
| Algoritmo | GRPO (cold start), semilla 0 |
| Funcion de recompensa | fine_grained (formato + correccion, estilo ToolRL) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Ministral 3 3B Instruct, un transformer denso de Mistral AI. La intervencion consiste en un LoRA de rango 32 con alpha 64 y dropout 0,05 insertado en las proyecciones de atención y de las capas MLP, entrenado en BF16. No se altera la tokenizacion, el tokenizador de herramientas ni el esquema de atención del modelo base; el adaptador solo modifica los pesos de esas proyecciones para sesgar la generacion hacia el formato de llamada a herramientas.

El entrenamiento sigue el paradigma GRPO (Group Relative Policy Optimization) con arranque en frio (cold start), implementado con la libreria TRL. La recompensa es `fine_grained`, que combina una senal de formato (que la salida respete la estructura `[TOOL_CALLS]name[ARGS]{...}`) con una senal de correccion (que los argumentos coincidan con la respuesta esperada), siguiendo el diseno de ToolRL. Se realizaron 819 pasos sobre 3.276 filas de la mezcla ToolACE, xLAM y Hammer. El estudio forma parte de una comparacion mas amplia entre SFT y GRPO para tool calling, con curvas de entrenamiento publicadas en W&B y codigo en GitHub. No se documentan innovaciones de decodificacion especulativa ni cambios en el mecanismo de atencion.

## Capacidades

- Generacion de llamadas a herramientas en el formato nativo `[TOOL_CALLS]name[ARGS]{...}`, con nombre de funcion y argumentos estructurados.
- Function calling en modo single-turn, evaluado sobre BFCL v4 y API-Bank.
- Razonamiento multi-paso orientado a agentes, ya que el formato permite encadenar invocaciones sucesivas dentro de una conversacion.
- Generacion de texto general y razonamiento heredados del modelo base Instruct de 3B parametros.
- Soporte multilingue: no disponible en la informacion proporcionada; depende del modelo base.
- Capacidad de vision: el modelo base se carga con `Mistral3ForConditionalGeneration`, pero no se documenta si el adaptador conserva o degrada capacidades multimodales.
- No se documenta modo thinking explicito ni etiquetas think en la model card.

## Casos de uso

- Agentes de automatizacion de tareas: el adaptador permite que un modelo de 3B parametros decida que funcion invocar y con que argumentos en flujos como reservas, consultas a bases de datos o gestion de incidencias, con un coste de inferencia bajo.
- Asistentes de atencion al cliente con acceso a APIs internas: el modelo puede emitir llamadas estructuradas a funciones de consulta de pedidos o de estado de cuenta, manteniendo el formato exigido por el orquestador.
- Pipelines de RAG con recuperacion como herramienta: se puede registrar el retriever como una funcion y dejar que el adaptador decida cuando invocarlo, aprovechando el entrenamiento especifico en tool calling.
- Automatizacion de CI/CD y operaciones: integrado en un agente que invoque funciones de despliegue, consulta de logs o reinicio de servicios, con salidas parseables por el sistema.
- Evaluacion y reproduccion de investigacion: sirve como brazo GRPO de referencia para comparar con variantes SFT del mismo modelo base, gracias a los ficheros de evaluacion y curvas publicados.
- Prototipado en hardware de consumo: al ser un adaptador sobre 3B parametros, cabe en GPUs de gama consumer y permite iterar en local antes de desplegar en produccion.
- Extraccion estructurada de datos: el modelo puede formatear la salida como llamada a funcion con argumentos JSON, util para convertir texto libre en registros estructurados.

## Benchmarks y rendimiento

Resultados publicados por el autor para esta unica ejecucion de entrenamiento (semilla 0), decodificacion greedy, precision en porcentaje:

| Benchmark | Elementos | Puntuacion |
|---|---|---|
| Validacion local, exact match | 363 | 76,58 |
| API-Bank, estricto | 597 | 58,29 |
| API-Bank, valores normalizados | 597 | 64,66 |
| BFCL v4 single-turn, agrupado | 3.641 | 76,49 |
| BFCL Non-Live AST | no disponible | 87,48 |
| BFCL Live | no disponible | 67,65 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos ni intervalos de confianza entre semillas; el autor advierte que las cifras provienen de una sola semilla.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 3B parametros en BF16 requiere aproximadamente 6-7 GB solo para pesos, mas overhead de activaciones y cache KV; en cuantizacion de 8 bits baja a unos 3,5-4 GB y en 4 bits a unos 2-2,5 GB.
- El adaptador LoRA anade un overhead marginal (0,2 GB en disco) y puede fusionarse con el modelo base para eliminar la latencia adicional de PEFT.
- GPU recomendadas: A100 o H100 para despliegues de alta concurrencia; RTX 4090, RTX 3090 o L40S para servicio de baja latencia; RTX 4060 Ti de 16 GB o superiores para inferencia en cuantizacion.
- Cabe en GPUs consumer: si, en modelos con 8 GB o mas de VRAM en BF16/FP16, y en 6 GB o mas con cuantizacion de 8 bits.
- Opciones de despliegue: vLLM y TGI para servicio con el adaptador fusionado; llama.cpp y Ollama si se exporta a GGUF; transformers con PEFT para experimentacion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ministral 3B toolrl GRPO (este) | ~3B + LoRA r32 | no disponible | Tool calling via GRPO sobre Ministral 3B | Apache 2.0 | Hugging Face (adaptador) |
| Ministral 3B Instruct (base) | ~3B | no disponible | Instruct generalista | Apache 2.0 | Hugging Face (Mistral AI) |
| Variantes SFT del mismo estudio | ~3B + LoRA | no disponible | Tool calling via SFT | Apache 2.0 | Repositorio del autor (segun model card) |
| Otros modelos de 3B para tool calling | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que no se puede establecer una comparacion cuantitativa de rendimiento.

## Limitaciones y advertencias

- Los resultados provienen de una unica semilla de entrenamiento; no hay intervalos de confianza ni medias entre semillas, por lo que la varianza del rendimiento es desconocida.
- El adaptador esta especializado en tool calling; puede degradar el rendimiento en generacion libre o conversacion general respecto al modelo base.
- Riesgo de alucinacion en nombres de funciones o argumentos cuando la herramienta solicitada no existe o el esquema es ambiguo; el formato puede ser sintacticamente correcto pero semanticamente erroneo.
- El rendimiento en BFCL Live (67,65) es notablemente inferior al de Non-Live AST (87,48), lo que sugiere menor robustez ante herramientas y esquemas no vistos en entrenamiento.
- Idiomas soportados no documentados; el adaptador se entreno sobre una mezcla (ToolACE, xLAM, Hammer) cuya composicion linguistica no se detalla.
- Longitud de contexto no documentada en la model card del adaptador; depende del modelo base y no se ha verificado que el entrenamiento LoRA preserve el comportamiento en contextos largos.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base tiene su propia licencia que debe verificarse por separado.
- El adaptador requiere cargar el modelo base en BF16 con `Mistral3ForConditionalGeneration`; no se distribuyen pesos fusionados ni versiones GGUF, lo que anade pasos de conversion para despliegues en llama.cpp u Ollama.
- No se documentan evaluaciones de sesgo, toxicidad ni seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/YashDT/ministral-3b-toolrl-grpo-seed0
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512-BF16
- Codigo y resultados: https://github.com/YashDThapliyal/ministral-toolrl
- Blog del autor: https://yashdthapliyal.com/blog/ministral-toolrl.html
- Informe W&B: https://forge.coreweave.com/wandb/yashdt4321-university-of-california-berkeley/ministral-toolrl/reports/ministral-toolrl-SFT-vs-GRPO-for-tool-calling--VmlldzoxODM5MzkxNw
