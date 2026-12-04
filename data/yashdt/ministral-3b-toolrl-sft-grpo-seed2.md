# YashDT/ministral-3b-toolrl-sft-grpo-seed2

## Resumen

Ministral 3 3B tool calling (SFT + GRPO, semilla 2) es un adaptador LoRA publicado por YashDT sobre el modelo base mistralai/Ministral-3-3B-Instruct-2512-BF16 (revision ef287ce). No es un modelo completo, sino un adaptador PEFT de 0,2 GB que se apila sobre el modelo base para especializarlo en tool calling y function calling. Forma parte de un estudio comparativo entre ajuste supervisado (SFT) y optimizacion por politica con recompensa (GRPO) aplicado a la tarea de invocar herramientas.

El adaptador se entrena sobre la mezcla de datos de ToolRL (ToolACE, xLAM y Hammer, 3.276 filas) y emplea una recompensa de tipo fine_grained que combina formato y correccion, al estilo de ToolRL. La configuracion LoRA es rango 32, alpha 64, dropout 0,05, aplicada a proyecciones de atencion y MLP en BF16, con 819 pasos de entrenamiento. El adaptador subido apila dos LoRA: el resultado de SFT (semilla 2) y el posterior refinamiento con GRPO.

Su relevancia es doble: por un lado, ofrece un adaptador ligero y de licencia Apache 2.0 para dotar a un modelo de 3B de capacidades fiables de invocacion de funciones; por otro, documenta de forma reproducible (codigo, curvas de entrenamiento y ficheros de evaluacion) el efecto de SFT frente a GRPO en esta tarea concreta, con resultados medidos en BFCL v4 y API-Bank.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso Mistral3ForConditionalGeneration |
| Parametros totales | Adaptador LoRA de 0,2 GB; parametros del modelo base no disponibles en la informacion proporcionada |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se entrena y publica en BF16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Rango y alpha LoRA | Rango 32, alpha 64, dropout 0,05 |
| Modulos objetivo | Proyecciones de atencion y MLP |
| Precision de entrenamiento | BF16 |
| Modelo base | mistralai/Ministral-3-3B-Instruct-2512-BF16 (revision ef287ce) |
| Pasos de entrenamiento | 819 |
| Filas de entrenamiento | 3.276 |
| Recompensa | fine_grained (formato + correccion, estilo ToolRL) |

## Arquitectura y entrenamiento

El adaptador se monta sobre un transformer denso Mistral3ForConditionalGeneration de 3B parametros en BF16. La especializacion se realiza mediante LoRA de rango 32 y alpha 64 con dropout 0,05, aplicada a las proyecciones de atencion y de las capas MLP. El entrenamiento consta de dos fases encadenadas: primero un ajuste supervisado (SFT) sobre la mezcla de ToolRL (ToolACE, xLAM y Hammer, 3.276 filas) y despues un refinamiento con GRPO usando una recompensa fine_grained que evalua tanto el formato de la llamada como la correccion del resultado. El adaptador publicado apila ambos LoRA, de modo que el punto de partida del GRPO es el adaptador SFT de la misma semilla.

La innovacion tecnica principal no esta en la arquitectura, sino en la metodologia: el autor publica el codigo, las curvas de entrenamiento por brazo y los ficheros de evaluacion, lo que permite reproducir la comparacion SFT frente a GRPO para tool calling sobre un modelo de 3B. El formato nativo de llamada a herramientas es `[TOOL_CALLS]name[ARGS]{...}`, que el adaptador aprende a generar de forma consistente. No se dispone de informacion sobre el volumen total de tokens vistos ni sobre la composicion detallada del dataset mas alla de las tres fuentes citadas.

## Capacidades

- Generacion de llamadas a herramientas y funciones en el formato nativo `[TOOL_CALLS]name[ARGS]{...}`.
- Tool calling de un solo turno con argumentos estructurados en JSON.
- Function calling con seleccion de herramienta y rellenado de parametros.
- Razonamiento multi-paso orientado a la invocacion secuencial de herramientas (entrenado con recompensa de correccion, no solo de formato).
- Generacion de texto general heredada del modelo base Ministral 3 3B Instruct.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision, audio o modo thinking explicito: no disponibles en la informacion proporcionada.

## Casos de uso

- Agentes de automatizacion de back-office: el adaptador permite que un modelo de 3B decida que herramienta invocar (consultas a bases de datos, APIs internas) y rellene los argumentos en JSON, con un coste de inferencia bajo al ejecutarse sobre un modelo pequeno.
- Asistentes de soporte tecnico con acceso a herramientas: el modelo puede encadenar llamadas a APIs de consulta de estado, tickets o inventario dentro de una conversacion, gracias al entrenamiento especifico en function calling.
- Pipelines de CI/CD con acciones automatizadas: integrado como capa de decision que traduce instrucciones en lenguaje natural a llamadas a scripts o endpoints, con el formato `[TOOL_CALLS]` parseable de forma determinista.
- Enrutamiento de consultas en sistemas RAG: el modelo selecciona la herramienta de busqueda adecuada (vectorial, SQL, API externa) y construye los parametros, reduciendo la necesidad de heuristicas manuales.
- Prototipado rapido de agentes en local: al ser un adaptador de 0,2 GB sobre un base de 3B, se puede desplegar en una sola GPU de consumo para experimentar con flujos de tool calling antes de escalar a modelos mayores.
- Evaluacion comparativa de tecnicas de alineamiento: sirve como referencia reproducible para equipos que quieran medir el impacto de SFT frente a GRPO en sus propias tareas de invocacion de herramientas.
- Automatizacion de tareas de extraccion estructurada: uso como function calling para convertir texto libre en llamadas a funciones de extraccion con esquema fijo.

## Benchmarks y rendimiento

Resultados de una unica semilla de entrenamiento, decodificacion greedy, precision en porcentaje:

| Benchmark | Elementos | Precision (%) |
|---|---|---|
| Validacion local, exact match | 363 | 79,34 |
| API-Bank, estricto | 597 | 71,52 |
| API-Bank, valores normalizados | 597 | 72,19 |
| BFCL v4 single-turn, agrupado | 3.641 | 79,46 |
| BFCL Non-Live AST | No disponible | 87,98 |
| BFCL Live | No disponible | 72,02 |

No se han publicado en la informacion disponible resultados frente a otros modelos ni intervalos de confianza entre semillas; el autor advierte que las cifras provienen de una sola ejecucion.

## Requisitos de hardware

- El adaptador ocupa 0,2 GB; el modelo base de 3B en BF16 requiere aproximadamente 6-7 GB de VRAM solo para pesos, mas overhead de activaciones y cache KV.
- Cabe en GPUs de consumo: RTX 3060 de 12 GB, RTX 4070, RTX 4080 y RTX 4090 en BF16 o FP16; en cuantizacion de 4 bits (si se aplica al base fusionado) podria ejecutarse en GPUs de 6-8 GB.
- GPUs de datacenter recomendadas para mayor throughput: A100, H100 o L40S.
- Despliegue: el adaptador se carga con `peft.PeftModel` sobre `Mistral3ForConditionalGeneration`; para servirlo en produccion conviene fusionar el LoRA con el base y exportar a vLLM, TGI o llama.cpp/Ollama (previa conversion a GGUF).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Ministral 3 3B + LoRA SFT+GRPO) | 3B (base) + LoRA | No disponible | Tool calling especializado | Apache 2.0 | Hugging Face (adaptador) |
| Ministral 3 3B Instruct (base) | 3B | No disponible | Instrucciones generales | Apache 2.0 | Hugging Face |
| Otros adaptadores del mismo estudio (SFT solo, otras semillas) | 3B (base) + LoRA | No disponible | Tool calling | Apache 2.0 | Repositorio del autor |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autonomo: requiere descargar y cargar el modelo base mistralai/Ministral-3-3B-Instruct-2512-BF16 (revision ef287ce) para funcionar.
- Los resultados provienen de una unica semilla de entrenamiento y decodificacion greedy; la varianza entre ejecuciones no esta documentada.
- El entrenamiento se limita a 3.276 filas de tres fuentes (ToolACE, xLAM, Hammer), lo que puede reducir la cobertura de esquemas de herramientas poco comunes.
- Riesgo de alucinacion en nombres de funciones o argumentos cuando el esquema de herramientas es ambiguo o muy extenso; conviene validar la salida contra un JSON Schema antes de ejecutarla.
- Idiomas soportados no documentados: el comportamiento fuera del ingles no esta garantizado.
- Longitud de contexto no documentada en la ficha del adaptador; depende del modelo base.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero debe verificarse tambien la licencia y condiciones del modelo base y de los datasets de entrenamiento (ToolACE, xLAM, Hammer) antes de un despliegue en produccion.
- El adaptador apila dos LoRA (SFT y GRPO); sustituirlo por uno solo de ellos cambia el comportamiento y los resultados reportados.

## Enlaces

- Hugging Face: https://huggingface.co/YashDT/ministral-3b-toolrl-sft-grpo-seed2
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512-BF16
- Codigo, resultados e informe: https://github.com/YashDThapliyal/ministral-toolrl
- Articulo del autor: https://yashdthapliyal.com/blog/ministral-toolrl.html
- Informe de W&B con curvas de entrenamiento: https://forge.coreweave.com/wandb/yashdt4321-university-of-california-berkeley/ministral-toolrl/reports/ministral-toolrl-SFT-vs-GRPO-for-tool-calling--VmlldzoxODM5MzkxNw
