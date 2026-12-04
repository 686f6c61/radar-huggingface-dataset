# YashDT/ministral-3b-toolrl-sft-grpo-seed0

## Resumen

Ministral 3B toolrl SFT+GRPO seed 0 es un adaptador LoRA de tipo PEFT sobre el modelo base `mistralai/Ministral-3-3B-Instruct-2512-BF16` (revision `ef287ce`), publicado por el usuario YashDT en Hugging Face. Su proposito es especializar un modelo pequeno de 3 mil millones de parametros en la tarea de tool calling y function calling, es decir, la generacion de llamadas estructuradas a herramientas externas en formato nativo `[TOOL_CALLS]name[ARGS]{...}`.

El adaptador forma parte de un estudio comparativo entre ajuste supervisado (SFT) y optimizacion por preferencias con Group Relative Policy Optimization (GRPO) para la tarea de tool calling. Se entreno sobre la mezcla de datos de ToolRL (ToolACE, xLAM y Hammer, un total de 3.276 filas) y se inicializo desde un adaptador SFT previo, apilando ambos LoRA en el repositorio publicado.

El modelo es relevante porque demuestra que un modelo de 3B con un adaptador LoRA de rango 32 puede alcanzar resultados competitivos en benchmarks de tool calling como BFCL v4 single-turn (80,80 % pooled) o API-Bank (67,50 % estricto), con un coste de entrenamiento e inferencia muy reducido. El repositorio ocupa solo 0,2 GB y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Mistral 3 3B) con adaptador LoRA |
| Parametros totales | ~3 mil millones (modelo base); adaptador LoRA de rango 32 sobre proyecciones de atencion y MLP |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en BF16; el modelo base admite cuantizacion estandar de transformers/PEFT) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Mistral 3 3B, un transformer denso de aproximadamente 3 mil millones de parametros en formato BF16. El LoRA tiene rango 32, alpha 64 y dropout 0,05, y se aplica sobre las proyecciones de atencion y de MLP. El entrenamiento consta de 819 pasos sobre 3.276 filas de la mezcla de ToolRL (ToolACE, xLAM y Hammer).

El proceso es en dos etapas: primero un ajuste supervisado (SFT) y despues un refinamiento con GRPO (Group Relative Policy Optimization) usando una recompensa `fine_grained` al estilo ToolRL que combina formato y correccion de la llamada. El adaptador publicado apila el LoRA resultante del SFT y el del GRPO. Se trata de una unica semilla (seed 0), por lo que los resultados reflejan una sola ejecucion de entrenamiento.

## Capacidades

- Generacion de llamadas a herramientas en el formato nativo `[TOOL_CALLS]name[ARGS]{...}`.
- Function calling con argumentos estructurados en JSON.
- Tool calling multi-turno y encadenamiento de llamadas dentro de una conversacion.
- Razonamiento orientado a la seleccion de la herramienta correcta y a la construccion de argumentos validos.
- Generacion de texto general y seguimiento de instrucciones heredados del modelo base Instruct.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No se documentan modos de razonamiento extendido, vision ni audio en la informacion disponible.

## Casos de uso

- Agentes de automatizacion de tareas: el adaptador permite que un modelo de 3B decida que herramienta invocar y con que parametros, lo que lo hace adecuado para orquestadores ligeros en produccion con coste reducido.
- Integracion en pipelines de CI/CD: puede generar llamadas a APIs internas (despliegues, consultas de estado, creacion de tickets) en formato estructurado verificable.
- Asistentes de atencion al cliente con acceso a herramientas: consulta de pedidos, gestion de devoluciones o comprobacion de stock mediante function calling, con el modelo base gestionando el dialogo.
- Automatizacion de tareas de back-office: rellenado de formularios, consultas a bases de datos y ejecucion de acciones administrativas a partir de lenguaje natural.
- Evaluacion e investigacion en tool calling: al ser un adaptador reproducible con codigo y curvas de entrenamiento publicadas, sirve como punto de partida para comparar SFT frente a GRPO en modelos pequenos.
- Prototipado en hardware de consumo: al partir de un modelo de 3B, se puede desplegar en una unica GPU consumer para pruebas de agentes antes de escalar a modelos mayores.
- Enrutamiento de herramientas en sistemas multiagente: el modelo puede actuar como clasificador y generador de llamadas para delegar en subsistemas especializados.

## Benchmarks y rendimiento

Resultados de la unica ejecucion de entrenamiento (seed 0), decodificacion greedy, precision en porcentaje:

| Benchmark | Puntuacion |
|---|---|
| Validacion local exact match (363 items) | 79,89 |
| API-Bank estricto (597 items) | 67,50 |
| API-Bank valores normalizados | 68,34 |
| BFCL v4 single-turn pooled (3.641 items) | 80,80 |
| BFCL Non-Live AST | 87,46 |
| BFCL Live | 75,72 |

No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6-7 GB en BF16 para el modelo base de 3B; unos 2-3 GB en cuantizacion de 4 bits (estimacion orientativa, no confirmada en la informacion disponible).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para BF16; A100, H100 o RTX 4090 para mayor throughput.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090, especialmente con cuantizacion.
- Opciones de despliegue: transformers + PEFT (metodo documentado en la model card); no se documentan instrucciones para vLLM, llama.cpp, Ollama o TGI con este adaptador.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada. Como referencia estructural, el adaptador se apoya en Mistral 3 3B Instruct, por lo que su rendimiento base y su licencia (Apache 2.0) coinciden con los del modelo subyacente; las alternativas de la misma categoria serian otros modelos de 3B orientados a tool calling, pero no se aportan cifras comparativas.

| Modelo | Parametros | Contexto | Licencia | Tool calling especializado |
|---|---|---|---|---|
| Ministral 3B toolrl SFT+GRPO | ~3B + LoRA | no disponible | Apache 2.0 | Si (adaptador especifico) |
| Mistral 3 3B Instruct (base) | ~3B | no disponible | Apache 2.0 | Parcial (soporte nativo de formato) |
| Alternativas de 3B para tool calling | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los resultados provienen de una unica semilla de entrenamiento (seed 0); no hay estimacion de varianza entre ejecuciones.
- El adaptador debe cargarse junto con el modelo base en la revision exacta `ef287ce`; otras revisiones pueden romper la compatibilidad.
- No se documentan sesgos conocidos, pero al derivar de un modelo base Instruct hereda los sesgos de sus datos de preentrenamiento y ajuste.
- Riesgo de alucinacion en la generacion de nombres de herramientas o argumentos; se recomienda validacion estricta del JSON y del esquema de la herramienta en produccion.
- La longitud de contexto y los idiomas soportados no estan documentados en la informacion disponible.
- El entrenamiento se limita a 3.276 filas de ToolACE, xLAM y Hammer, lo que puede reducir la cobertura frente a dominios de herramientas muy especificos.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base y de los datasets de entrenamiento.
- El repositorio tiene muy pocas descargas (18) y ningun like, por lo que no cuenta con validacion amplia de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/YashDT/ministral-3b-toolrl-sft-grpo-seed0
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512-BF16
- Codigo, resultados e informe: https://github.com/YashDThapliyal/ministral-toolrl
- Blog del autor: https://yashdthapliyal.com/blog/ministral-toolrl.html
- Informe W&B con curvas de entrenamiento: https://forge.coreweave.com/wandb/yashdt4321-university-of-california-berkeley/ministral-toolrl/reports/ministral-toolrl-SFT-vs-GRPO-for-tool-calling--VmlldzoxODM5MzkxNw
