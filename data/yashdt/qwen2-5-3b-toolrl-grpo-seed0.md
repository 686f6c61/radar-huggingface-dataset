# YashDT/qwen2.5-3b-toolrl-grpo-seed0

## Resumen

El modelo `YashDT/qwen2.5-3b-toolrl-grpo-seed0` es un adaptador LoRA sobre `Qwen/Qwen2.5-3B-Instruct` (revision `aa8e725`) entrenado especificamente para tool calling y function calling. Lo desarrolla YashDT (Yash D. Thapliyal) como parte de un estudio comparativo entre fine-tuning supervisado (SFT) y Group Relative Policy Optimization (GRPO) aplicado a la tarea de invocacion de herramientas. El adaptador se entrena sobre la mezcla de datos de ToolRL (ToolACE, xLAM y Hammer, con 3.276 filas) y emplea una recompensa `fine_grained` de estilo ToolRL que combina formato y correccion.

El modelo base Qwen2.5-3B-Instruct es un transformer decoder-only de 3.000 millones de parametros con 32.768 tokens de contexto nativo, desarrollado por Alibaba Cloud. Este adaptador no modifica la arquitectura: anade matrices LoRA de rango 32 y alpha 64 sobre las proyecciones de atencion y MLP, en precision BF16, con un total de 819 pasos de entrenamiento. El repositorio ocupa 0,3 GB, coherente con un adaptador PEFT y no con pesos completos.

Su relevancia es metodologica y practica: demuestra que un adaptador pequeno (3B) puede alcanzar un 78,93 % en BFCL v4 single-turn y un 81,46 % en BFCL Non-Live AST, resultados competitivos para su tamano en la tarea de tool calling. La licencia qwen-research restringe el uso a investigacion y evaluacion no comercial, lo que limita su adopcion en produccion sin acuerdos adicionales con Alibaba Cloud.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA (PEFT) |
| Parametros totales | 3.000 millones (modelo base) + adaptador LoRA de rango 32 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base Qwen2.5-3B-Instruct) |
| Tipos de cuantizacion | no disponible en el repositorio; el adaptador se publica en BF16 |
| Idiomas soportados | no disponible en la model card (el modelo base Qwen2.5 soporta multiples idiomas, pero el adaptador no declara lista explicita) |
| Licencia | qwen-research (Qwen Research License Agreement); uso limitado a investigacion y evaluacion no comercial |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base en safetensors o BF16 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-3B-Instruct, un transformer decoder-only con atencion causal estandar, RoPE y normalizacion RMSNorm. El entrenamiento usa LoRA con rango 32, alpha 64, dropout 0,05, aplicado a las proyecciones de atencion y MLP, en BF16. Se realizaron 819 pasos sobre 3.276 filas de la mezcla de ToolRL (ToolACE, xLAM, Hammer). El algoritmo es GRPO (Group Relative Policy Optimization) con arranque en frio (cold start), implementado con la libreria TRL, y una funcion de recompensa `fine_grained` que evalua formato y correccion de la llamada a herramienta al estilo ToolRL.

La innovacion principal es el uso de GRPO en lugar de SFT para una tarea estructurada como tool calling, con una recompensa descompuesta que penaliza formatos invalidos y premia la seleccion correcta de funcion y argumentos. El adaptador conserva el formato nativo de tool call de Qwen (`<tool_call>{...}</tool_call>`), lo que facilita su integracion con el ecosistema existente. No se especifican en la informacion disponible detalles sobre la composicion exacta del dataset, el numero de tokens de entrenamiento ni si hubo etapas adicionales de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento general, heredados del modelo base Qwen2.5-3B-Instruct.
- Tool calling y function calling en formato nativo `<tool_call>{...}</tool_call>`, entrenado especificamente para esta tarea.
- Seleccion de funcion y generacion de argumentos estructurados (JSON) a partir de una consulta en lenguaje natural y un esquema de herramientas.
- Razonamiento multi-paso orientado a la invocacion de herramientas, aunque no se declara un modo "thinking" explicito.
- Capacidades multilingues heredadas del modelo base (no declaradas de forma explicita en la model card del adaptador).
- No se declaran capacidades de vision, audio ni otras modalidades.

## Casos de uso

- Agentes de atencion al cliente con invocacion de APIs: el adaptador permite mapear consultas de usuario a funciones concretas (consultar pedido, cancelar reserva, abrir ticket) con argumentos estructurados, aprovechando el formato nativo de tool call de Qwen y los 32.768 tokens de contexto para conversaciones multi-turno con historial largo.
- Orquestacion de pipelines internos: integracion en flujos donde el modelo decide que herramienta invocar (consulta a base de datos, envio de correo, calculo) a partir de un catalogo de funciones, con un 78,93 % en BFCL v4 single-turn como referencia de fiabilidad en seleccion de funcion.
- Asistentes de desarrollo integrados en IDE: el modelo puede generar llamadas a funciones de compilacion, test o despliegue dentro de un pipeline de CI/CD, actuando como capa de decision sobre herramientas predefinidas.
- Automatizacion de back-office: extraccion de parametros de documentos o correos y traduccion a llamadas a APIs de gestion (ERP, CRM), donde la recompensa de formato del entrenamiento reduce llamadas mal formadas.
- Evaluacion comparativa de metodos de entrenamiento: el adaptador sirve como referencia reproducible (seed 0) para comparar SFT frente a GRPO en tool calling, con curvas de entrenamiento y resultados publicados en W&B y GitHub.
- Prototipado de agentes en investigacion: al ser un adaptador pequeno (0,3 GB) sobre un modelo de 3B, permite iterar rapidamente en entornos academicos con una sola GPU consumer, dentro de los limites de la licencia no comercial.
- Enrutamiento de consultas a herramientas en asistentes de voz o chat: el modelo clasifica la intencion y emite la llamada estructurada que un backend ejecuta, con latencia baja por el tamano reducido del modelo base.

## Benchmarks y rendimiento

Resultados publicados por el autor (una sola semilla, decodificacion greedy, exactitud en %):

| Benchmark | Resultado |
|---|---|
| Validacion local, exact match (363 items) | 77,13 |
| API-Bank, estricto (597 items) | 53,43 |
| API-Bank, valores normalizados | 59,46 |
| BFCL v4 single-turn, agrupado (3.641 items) | 78,93 |
| BFCL Non-Live AST | 81,46 |
| BFCL Live | 68,99 |

No se han publicado en la informacion disponible comparaciones directas con otros adaptadores o modelos en la misma tabla. Los resultados corresponden a una unica ejecucion de entrenamiento (seed 0) y no incluyen intervalos de confianza ni medias sobre varias semillas.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 3B en BF16 requiere aproximadamente 6-7 GB solo para pesos, mas overhead de activaciones y cache KV; en cuantizacion de 8 bits baja a unos 3,5-4 GB y en 4 bits a unos 2-2,5 GB (estimaciones estandar para 3B, no publicadas por el autor).
- GPU recomendadas: A100, H100 o L40S para despliegue en BF16 con contexto largo; RTX 4090 o RTX 3090 para inferencia en BF16 con contexto moderado.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas en cuantizacion de 8 bits, y en 6 GB o mas en 4 bits; el adaptador LoRA anade un overhead minimo.
- Opciones de despliegue: transformers + PEFT (ruta oficial documentada), vLLM con soporte de adaptadores LoRA, TGI con LoRA, y llama.cpp/Ollama si se fusiona el adaptador con el modelo base y se convierte a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Qwen2.5-3B + LoRA GRPO) | 3B + LoRA r32 | 32.768 | Tool calling via GRPO | qwen-research (no comercial) | Hugging Face, 18 descargas |
| Qwen2.5-3B-Instruct (base) | 3B | 32.768 | Instruccion general, tool calling nativo | qwen-research | Hugging Face, ampliamente usado |
| Adaptadores SFT equivalentes del mismo estudio | 3B + LoRA | 32.768 | Tool calling via SFT | qwen-research | Repositorio del autor (resultados en GitHub) |
| Otros modelos 3B para tool calling | ~3B | variable | Variable | variable | no disponible en la informacion |

La comparacion cuantitativa con alternativas no esta disponible en la informacion proporcionada; el autor publica los resultados de las distintas ramas (SFT y GRPO) en el repositorio de GitHub y en el informe de W&B, pero no se incluyen en esta ficha.

## Limitaciones y advertencias

- Licencia qwen-research: uso limitado a investigacion y evaluacion no comercial; cualquier uso comercial requiere acuerdo con Alibaba Cloud.
- Entrenado con una sola semilla (seed 0) y una unica ejecucion; los resultados pueden no ser estables entre semillas y no se reportan intervalos de confianza.
- El adaptador esta especializado en tool calling; puede degradar el rendimiento en tareas generales de conversacion o razonamiento respecto al modelo base si se usa de forma indiscriminada.
- Riesgo de alucinacion en la generacion de argumentos o en la seleccion de funciones no presentes en el esquema proporcionado.
- API-Bank estricto (53,43 %) y BFCL Live (68,99 %) muestran margen de mejora en escenarios reales y de multiples turnos frente a benchmarks sinteticos.
- No se declara lista de idiomas soportados en la model card del adaptador; el comportamiento multilingue depende del modelo base y no ha sido evaluado especificamente.
- Requiere cargar el modelo base Qwen2.5-3B-Instruct (revision `aa8e725`) ademas del adaptador; no es un modelo autonomo.
- No se han publicado datos de latencia, throughput ni consumo de memoria en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/YashDT/qwen2.5-3b-toolrl-grpo-seed0
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Codigo y resultados: https://github.com/YashDThapliyal/ministral-toolrl
- Blog del autor: https://yashdthapliyal.com/blog/ministral-toolrl.html
- Informe de W&B: https://forge.coreweave.com/wandb/yashdt4321-university-of-california-berkeley/ministral-toolrl/reports/ministral-toolrl-SFT-vs-GRPO-for-tool-calling--VmlldzoxODM5MzkxNw
- Licencia Qwen Research: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
