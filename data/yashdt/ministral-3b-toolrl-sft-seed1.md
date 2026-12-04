# YashDT/ministral-3b-toolrl-sft-seed1

## Resumen

Ministral 3 3B toolrl sft seed1 es un adaptador LoRA publicado por el usuario YashDT sobre el modelo base mistralai/Ministral-3-3B-Instruct-2512-BF16, un transformer denso de 3.000 millones de parametros desarrollado por Mistral AI. El adaptador se ha entrenado especificamente para tool calling y function calling, y forma parte de un estudio comparativo entre ajuste supervisado (SFT) y aprendizaje por refuerzo con GRPO sobre el mismo conjunto de datos de entrenamiento.

El objetivo del trabajo es evaluar hasta que punto un ajuste fino ligero (LoRA de rango 32) mejora la capacidad nativa de invocacion de herramientas del modelo base en benchmarks estandarizados como API-Bank y BFCL v4. El repositorio es pequeno (0,2 GB), contiene unicamente los pesos del adaptador en safetensors y no redistribuye el modelo base.

Es relevante para desarrolladores que quieran incorporar tool calling fiable en un modelo de 3B parametros desplegable en hardware modesto, y para investigadores interesados en recetas de entrenamiento recientes (TRL, GRPO, LoRA) aplicadas a un modelo Instruct de finales de 2025. La licencia Apache 2.0 del adaptador facilita su reutilizacion comercial, sujeta a la licencia del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Mistral3ForConditionalGeneration) con adaptador LoRA |
| Parametros totales | 3.000 millones (modelo base); adaptador LoRA de rango 32 sobre proyecciones de atencion y MLP |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en BF16; el modelo base admite cuantizacion estandar, no confirmada en la ficha) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el modelo base en BF16 |
| Libreria | peft (compatible con transformers) |
| Rank / alpha / dropout LoRA | 32 / 64 / 0,05 |
| Revision del modelo base | ef287ce |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un transformer denso de 3B parametros de la familia Ministral 3 de Mistral AI. El entrenamiento utiliza LoRA de rango 32 y alpha 64, con dropout 0,05, sobre las proyecciones de atencion y de las capas MLP, en precision BF16. Se trata de la rama SFT (ajuste supervisado) con semilla 1, ejecutada durante 410 pasos sobre 3.276 filas de entrenamiento.

El conjunto de datos procede de la mezcla de entrenamiento de ToolRL e incluye datos de ToolACE, xLAM y Hammer. El trabajo forma parte de una comparacion sistematica entre SFT y GRPO para tool calling, con curvas de entrenamiento publicadas en W&B y codigo en GitHub. No se especifica en la informacion disponible el numero total de tokens vistos ni si hubo etapas adicionales de RLHF o DPO mas alla del propio SFT.

## Capacidades

- Generacion de texto e instrucciones en el modelo base Ministral 3 3B Instruct.
- Tool calling y function calling en el formato nativo del modelo: `[TOOL_CALLS]name[ARGS]{...}`.
- Seleccion de herramientas y generacion de argumentos estructurados en JSON para APIs.
- Razonamiento multi-paso orientado a la invocacion encadenada de funciones.
- Integracion con el ecosistema transformers y peft mediante `PeftModel.from_pretrained`.
- Capacidades multilingues: no confirmadas en la informacion disponible para este adaptador.
- Vision, audio o modo thinking explicito: no disponibles en la informacion proporcionada.

## Casos de uso

- Agentes de atencion al cliente: el adaptador permite que un modelo de 3B parametros decodifique llamadas a funciones (consultar pedidos, abrir tickets, escalar a humano) con formato estructurado, reduciendo coste de inferencia frente a modelos mayores.
- Orquestacion de APIs internas: integrado en un backend con transformers, el modelo traduce lenguaje natural a invocaciones `[TOOL_CALLS]` sobre endpoints REST documentados, adecuado para prototipos y entornos con presupuesto de GPU limitado.
- Automatizacion de tareas en asistentes de escritorio: al caber en GPUs de consumo, puede desplegarse localmente para invocar herramientas del sistema (calendario, correo, ficheros) sin enviar datos a la nube.
- Evaluacion comparativa de recetas de entrenamiento: util como referencia reproducible (semilla 1, SFT) frente a la variante GRPO del mismo estudio para medir el impacto del algoritmo en exactitud de tool calling.
- Investigacion en ajuste eficiente: sirve como punto de partida para experimentos de LoRA sobre modelos Instruct de 3B en tareas de function calling, con hiperparametros y curvas publicadas.
- Pipelines de extraccion estructurada: el modelo puede mapear texto libre a argumentos JSON de una funcion, util para normalizar formularios o clasificar solicitudes en un flujo automatizado.
- Base para fine-tuning adicional: al ser un adaptador PEFT, puede combinarse o continuar entrenandose con datos propios sin tocar los pesos del modelo base.

## Benchmarks y rendimiento

Resultados publicados por el autor para esta unica ejecucion (semilla 1, decodificacion greedy, exactitud en %):

| Benchmark | Elementos | Puntuacion |
|---|---|---|
| Validacion local, exact match | 363 | 82,64 |
| API-Bank, estricto | 597 | 72,86 |
| API-Bank, valores normalizados | 597 | 74,04 |
| BFCL v4 single-turn, agrupado | 3.641 | 78,49 |
| BFCL Non-Live AST | no disponible | 89,48 |
| BFCL Live | no disponible | 77,72 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos ni del modelo base sin adaptador.

## Requisitos de hardware

- VRAM estimada para el modelo base en BF16: en torno a 6-7 GB solo para pesos; con cache KV y overhead de inferencia, aproximadamente 8-10 GB.
- VRAM estimada con cuantizacion de 8 bits: alrededor de 4-5 GB; con 4 bits, aproximadamente 2,5-3,5 GB (estimaciones orientativas, no verificadas en la informacion proporcionada).
- GPUs recomendadas: A100 o H100 para mayor throughput; RTX 4090, RTX 3090 o L40S para despliegue en una sola GPU.
- GPU de consumo: cabe en RTX 4090 (24 GB) con holgura y en RTX 3080/4070 (10-12 GB) con cuantizacion; en GPUs de 8 GB requiere cuantizacion agresiva.
- Opciones de despliegue: transformers + peft (ruta oficial), vLLM o TGI tras fusionar el adaptador con el modelo base, y llama.cpp/Ollama si se convierte a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ministral 3 3B toolrl sft seed1 (este) | 3B + LoRA r32 | no disponible | Tool calling via SFT | apache-2.0 | Hugging Face (14 descargas) |
| Ministral 3 3B Instruct (base) | 3B | no disponible | Instruct generalista | licencia Mistral (segun model card del base) | Hugging Face |
| Variante GRPO del mismo estudio | 3B + LoRA | no disponible | Tool calling via GRPO | apache-2.0 (presumible) | Referenciada en el repositorio del autor |
| Otros modelos de 3B orientados a function calling | 3B | no disponible | SFT/RL para tool use | variable | no disponible |

La comparacion cuantitativa con alternativas de la misma categoria no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Los resultados provienen de una unica semilla de entrenamiento; la varianza entre ejecuciones no se ha cuantificado en la informacion disponible.
- El adaptador depende del modelo base en revision `ef287ce`; usar otra revision puede degradar el rendimiento o romper la carga.
- No se documentan sesgos conocidos ni evaluaciones de seguridad; el modelo hereda los sesgos del base Ministral 3 3B Instruct y de los datos ToolACE, xLAM y Hammer.
- Riesgo de alucinacion en nombres de funciones o argumentos, especialmente fuera de la distribucion de entrenamiento (APIs no vistas).
- Cobertura idiomatica no confirmada: el entrenamiento se centra en tool calling y no se especifican idiomas soportados.
- Longitud de contexto del adaptador no documentada; conviene verificar el limite efectivo del modelo base antes de usarlo en conversaciones largas.
- Licencia Apache 2.0 en el adaptador, pero el uso comercial esta sujeto tambien a la licencia del modelo base de Mistral AI.
- Repositorio con muy pocas descargas (14) y sin pipeline declarado: no es un artefacto ampliamente validado por la comunidad.
- No se han publicado metricas de latencia ni de coste en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YashDT/ministral-3b-toolrl-sft-seed1
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512-BF16
- Codigo y resultados: https://github.com/YashDThapliyal/ministral-toolrl
- Blog del autor: https://yashdthapliyal.com/blog/ministral-toolrl.html
- Informe W&B: https://forge.coreweave.com/wandb/yashdt4321-university-of-california-berkeley/ministral-toolrl/reports/ministral-toolrl-SFT-vs-GRPO-for-tool-calling--VmlldzoxODM5MzkxNw
