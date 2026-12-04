# YashDT/ministral-3b-toolrl-grpo-filtered-seed1

## Resumen

Ministral 3 3B tool calling: GRPO cold start, filtered prompts, seed 1 es un adaptador LoRA para el modelo base `mistralai/Ministral-3-3B-Instruct-2512-BF16` (revision `ef287ce`), desarrollado por YashDT (Yash D. Thapliyal) como parte de un estudio comparativo entre ajuste supervisado (SFT) y optimizacion por politica con GRPO para la tarea de tool calling. El adaptador se entrena sobre la mezcla de datos de ToolRL (ToolACE, xLAM y Hammer, 3.276 filas) y no constituye un modelo independiente: requiere cargar el modelo base de Mistral AI y aplicar los pesos LoRA encima.

La relevancia de esta publicacion es metodologica mas que de producto: documenta un brazo concreto (`grpo_filtered`, semilla 1) de un experimento reproducible con codigo, curvas de entrenamiento y resultados de evaluacion publicados. El adaptador tiene rango LoRA 32, alpha 64 y dropout 0,05 sobre las proyecciones de atencion y MLP, en precision BF16, y emplea una recompensa `fine_grained` de estilo ToolRL que combina formato y correccion.

El modelo base Ministral 3 3B es un transformer denso de 3.000 millones de parametros de Mistral AI, ajustado para instrucciones y orientado a despliegue en entornos con recursos limitados. El adaptador hereda la licencia Apache 2.0 y esta pensado para flujos de function calling con el formato nativo `[TOOL_CALLS]name[ARGS]{...}`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Mistral 3) con adaptador LoRA (PEFT) |
| Parametros totales | 3B en el modelo base; el adaptador LoRA anade un subconjunto no cuantificado en la ficha (repo de 0,2 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se entrena y publica en BF16; el modelo base admite cuantizacion estandar, no documentada en la ficha) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA compatible con PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un transformer denso de 3B parametros. Los pesos LoRA tienen rango 32, alpha 64 y dropout 0,05, e intervienen en las proyecciones de atencion y de las capas MLP, en BF16. El entrenamiento se realizo con TRL y GRPO (Group Relative Policy Optimization) durante 369 pasos sobre 1.478 prompts o filas de entrenamiento, partiendo de la mezcla de ToolRL (ToolACE, xLAM y Hammer; 3.276 filas en total, de las que se filtro un subconjunto para este brazo).

La funcion de recompensa es `fine_grained`, de estilo ToolRL: combina una componente de formato (estructura correcta de la llamada) con una componente de correccion (valores y nombres de argumentos). El experimento forma parte de una comparacion SFT frente a GRPO con varias semillas y brazos; esta publicacion corresponde al brazo `grpo_filtered` con semilla 1. La model card no detalla la composicion exacta del dataset filtrado ni hiperparametros adicionales como tasa de aprendizaje o tamano de batch.

## Capacidades

- Generacion de llamadas a herramientas en el formato nativo del modelo: `[TOOL_CALLS]name[ARGS]{...}`.
- Function calling con argumentos estructurados en JSON.
- Tool calling multi-turno dentro del paradigma de ToolRL.
- Razonamiento orientado a la seleccion de herramienta y cumplimiento de restricciones de esquema.
- Generacion de texto e instrucciones heredada del modelo base Ministral 3 3B Instruct.
- Capacidades multilingues: no disponibles en la ficha (dependen del modelo base).
- No se documentan modos de razonamiento extendido, vision ni audio en la informacion disponible.

## Casos de uso

- Evaluacion comparativa de metodos de alineacion: el adaptador sirve como brazo de referencia en experimentos que comparan SFT y GRPO para tool calling, con curvas y resultados publicados en W&B y en el repositorio del autor.
- Investigacion de recompensas para RL: permite reproducir el efecto de una recompensa `fine_grained` (formato mas correccion) sobre la precision de llamadas, usando el codigo publicado en GitHub.
- Prototipado de agentes con function calling en local: al partir de un modelo de 3B, puede ejecutarse en hardware modesto para validar esquemas de herramientas antes de escalar a modelos mayores.
- Generacion de llamadas a APIs en pipelines de automatizacion: el formato nativo `[TOOL_CALLS]` facilita el parseo determinista de la salida en integraciones internas.
- Benchmarking de tool calling: util para contrastar resultados en API-Bank y BFCL v4 frente a otros adaptadores o al modelo base sin ajustar.
- Docencia y experimentacion reproducible: el repositorio incluye ficheros de evaluacion en `results/`, lo que permite replicar las metricas con decodificacion greedy.

## Benchmarks y rendimiento

Resultados publicados por el autor para esta unica ejecucion (decodificacion greedy, precision en %):

| Benchmark | Puntuacion |
|---|---|
| Validacion local, exact match (363 elementos) | 77,13 |
| API-Bank, estricto (597 elementos) | 61,14 |
| API-Bank, valores normalizados | 66,16 |
| BFCL v4 single-turn, agrupado (3.641 elementos) | 79,70 |
| BFCL Non-Live AST | 87,29 |
| BFCL Live | 72,54 |

No se proporcionan resultados del modelo base sin adaptador ni de los demas brazos del experimento en la informacion disponible, por lo que no es posible cuantificar la mejora atribuible al adaptador.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,2 GB; el modelo base de 3B parametros en BF16 requiere aproximadamente 6-7 GB de VRAM, y en cuantizacion de 4 bits alrededor de 2-3 GB (estimacion estandar para 3B, no verificada en la ficha).
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060 Ti, RTX 4060, RTX 4070) para BF16; A100 o H100 no son necesarias para este tamano.
- Cabe en GPU consumer: si, con margen amplio en 8-12 GB para BF16 y en 4-6 GB con cuantizacion.
- Opciones de despliegue: transformers con PEFT (metodo documentado en la model card), vLLM y TGI para servir el modelo fusionado, llama.cpp u Ollama si se convierte a GGUF (no documentado por el autor).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Ministral 3B + LoRA GRPO) | 3B | no disponible | Tool calling via GRPO | Apache 2.0 | Hugging Face (15 descargas) |
| Ministral 3 3B Instruct (base sin adaptador) | 3B | no disponible | Instrucciones generales | Apache 2.0 | Hugging Face (Mistral AI) |
| Otros adaptadores del mismo experimento (SFT, otras semillas) | 3B | no disponible | SFT o GRPO | Apache 2.0 | Repositorio del autor |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que la comparacion cuantitativa no esta disponible.

## Limitaciones y advertencias

- Los resultados provienen de una sola semilla de entrenamiento; el autor advierte explicitamente de que las cifras corresponden a una unica ejecucion y no deben interpretarse como medias.
- El adaptador no es un modelo autonomo: sin el modelo base `mistralai/Ministral-3-3B-Instruct-2512-BF16` en la revision `ef287ce` no funciona.
- Entrenado sobre 1.478 filas filtradas de ToolACE, xLAM y Hammer; la cobertura de dominios de herramientas es limitada y puede no generalizar a esquemas muy distintos.
- Riesgo de alucinacion en nombres de herramientas y argumentos fuera de la distribucion de entrenamiento; la recompensa de correccion reduce pero no elimina este fallo.
- Idiomas soportados no documentados; el comportamiento multilingue depende del modelo base y no se ha evaluado en la ficha.
- Sin datos publicados sobre sesgos; al ser un ajuste sobre un modelo de Mistral AI, hereda los sesgos del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene validar en el dominio propio antes de produccion.
- No se documentan limitaciones de contexto especificas del adaptador.

## Enlaces

- Hugging Face: https://huggingface.co/YashDT/ministral-3b-toolrl-grpo-filtered-seed1
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512-BF16
- Codigo, resultados e informe: https://github.com/YashDThapliyal/ministral-toolrl
- Articulo del autor: https://yashdthapliyal.com/blog/ministral-toolrl.html
- Informe W&B con curvas de entrenamiento: https://forge.coreweave.com/wandb/yashdt4321-university-of-california-berkeley/ministral-toolrl/reports/ministral-toolrl-SFT-vs-GRPO-for-tool-calling--VmlldzoxODM5MzkxNw?accessToken=pcw8jn2j1f4c2nd5ffa76tvnj0po14gkdcg1vvmyq0p23yjtag0rncgs3848l7me
