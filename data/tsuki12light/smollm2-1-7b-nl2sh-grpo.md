# tsuki12light/SmolLM2-1.7B-NL2SH-GRPO

## Resumen

SmolLM2-1.7B-NL2SH-GRPO es un modelo de lenguaje especializado en la traduccion de lenguaje natural a comandos de shell de Linux (NL2SH, natural language to shell). Lo desarrolla el usuario tsuki12light y parte de SmolLM2-1.7B-Instruct, el modelo pequeno de Hugging Face TB. El problema que resuelve es concreto: dado un enunciado en ingles que describe una tarea de sistema, devolver un unico comando Bash que la cumpla, sin explicaciones ni Markdown.

La relevancia tecnica esta en el proceso de entrenamiento en dos etapas. Primero un ajuste supervisado con LoRA sobre 40.639 pares NL-Bash del split de entrenamiento de NL2SH-ALFA, y despues un refinamiento con GRPO (Group Relative Policy Optimization) cuyo reward es la ejecucion real del comando en un sandbox Docker, comparando stdout y efectos en el sistema de ficheros con los del comando de referencia. El adaptador LoRA queda fusionado en los pesos, de modo que el modelo se carga con transformers estandar.

Con 1.711.376.384 parametros y un peso de repositorio de 3,4 GB en fp16, es un modelo compacto pensado para integrarse en herramientas de asistencia de terminal, agentes de operaciones o interfaces de linea de comandos. Su rendimiento en InterCode-ALFA (300 tareas) alcanza el 48,0% en modo embed, frente al 38,3% del modelo base, lo que situa a un modelo de 1,7B cerca de referencias de 3B ajustadas especificamente para la misma tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (SmolLM2), adaptador LoRA fusionado en los pesos |
| Parametros totales | 1.711.376.384 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; pesos publicados en fp16 (safetensors) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura decoder-only de SmolLM2-1.7B-Instruct y anade dos etapas de ajuste. La primera es un SFT con LoRA de rango 16 y alpha 32 aplicado a las proyecciones q/k/v/o, entrenado durante 2 epocas en fp16 sobre el split completo de entrenamiento de NL2SH-ALFA (40.639 pares de lenguaje natural a Bash). La segunda es un GRPO de 800 pasos que parte del adaptador SFT, con 4 prompts por paso y un tamano de grupo de 8.

La innovacion principal es el diseno del reward: en lugar de una recompensa basada en similitud textual, cada comando muestreado se ejecuta en un sandbox Docker y su stdout y su efecto sobre el sistema de ficheros se comparan con los del comando de referencia. El pool de tareas se restringe a aquellas cuyo comando de referencia produce un resultado determinista, lo que reduce el ruido del reward. No se usaron tareas del split de test de InterCode-ALFA durante el entrenamiento. El adaptador LoRA final se fusiona en los pesos base, por lo que no se requiere cargar un adaptador aparte.

## Capacidades

- Generacion de comandos Bash a partir de una peticion en lenguaje natural, devolviendo un unico comando sin explicacion.
- Traduccion de intenciones de administracion de sistema (busqueda de ficheros, filtrado de texto, manipulacion de permisos, operaciones sobre procesos) a comandos de shell.
- Salida restringida a texto plano: el modelo esta entrenado para no usar Markdown ni anadir comentarios.
- Uso con plantilla de chat y un system prompt especifico que define el rol de generador de comandos.
- Capacidad multilingue limitada al ingles; no se documenta soporte de otros idiomas.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Asistente de terminal integrado: el modelo recibe la peticion del usuario y devuelve un comando listo para revisar, adecuado para herramientas tipo shell assistant gracias a su tamano reducido y su latencia baja en GPU consumer.
- Automatizacion de tareas de operaciones: generacion de comandos para busquedas de ficheros, limpieza de logs o filtrado de salidas, util en runbooks donde se parte de una descripcion en lenguaje natural.
- Generacion de scripts en pipelines de formacion: al producir comandos de una sola linea, sirve como componente de sugerencia en editores o notebooks sin necesidad de infraestructura grande.
- Educacion y documentacion: util para mostrar el comando equivalente a una tarea descrita, siempre con revision humana previa por el riesgo de comandos destructivos.
- Prototipado de interfaces NL2CLI: el modelo permite validar rapidamente la viabilidad de una interfaz de lenguaje natural sobre Bash antes de invertir en modelos mayores.
- Filtrado y preprocesado en pipelines de datos de terminal: puede generar comandos candidatos que luego se validan en un sandbox, aprovechando que fue entrenado con reward de ejecucion.
- Evaluacion comparativa de tecnicas de RL para code generation: su configuracion GRPO con reward de ejecucion sirve como referencia reproducible para experimentos de NL2SH.

## Benchmarks y rendimiento

Resultados en InterCode-ALFA (300 tareas), evaluador oficial `icalfa`, decodificacion greedy con un maximo de 64 tokens nuevos. El modo `embed` usa mxbai-embed-large con umbral 0.75, segun el paper NL2SH de NAACL 2025.

| Modelo | embed | tfidf |
|---|---|---|
| SmolLM2-1.7B-Instruct (base) | 38,3% | 23,7% |
| + SFT sobre NL2SH-ALFA gold | 45,7% | 33,0% |
| + GRPO, 800 pasos (este modelo) | 48,0% | no disponible |
| Qwen2.5-Coder-3B fine-tuned (referencia, westenfelder) | 51% | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,4 GB en fp16, mas overhead de activaciones y cache KV; en la practica cabe en GPUs consumer con 6-8 GB.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para fp16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 funcionan sin problema. En GPUs mas pequenas puede usarse cuantizacion a 8 o 4 bits, aunque la model card no publica variantes GGUF.
- Cabe en GPU consumer: si, en modelos con 6 GB o mas en fp16.
- Opciones de despliegue: transformers (referencia de la model card), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), y en principio vLLM o llama.cpp si se generan pesos compatibles, aunque no se documentan en la ficha.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El limite de 64 tokens nuevos en evaluacion sugiere respuestas de baja latencia en hardware modesto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | InterCode-ALFA (embed) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolLM2-1.7B-NL2SH-GRPO (este) | 1,71B | no disponible | 48,0% | apache-2.0 | Hugging Face |
| SmolLM2-1.7B-Instruct (base) | 1,71B | no disponible | 38,3% | apache-2.0 | Hugging Face |
| Qwen2.5-Coder-3B-Instruct-NL2SH (westenfelder) | 3B | no disponible | 51% | no disponible | Hugging Face |

La comparativa se limita a los modelos citados en la model card. No se dispone de datos de otros modelos NL2SH en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo devuelve un unico comando sin explicacion; puede generar comandos destructivos. Es obligatorio revisar el comando antes de ejecutarlo.
- El error mas frecuente en tareas fallidas es la eleccion incorrecta de herramienta: tiende a recurrir a `find` o `grep`, las herramientas mas frecuentes en sus datos de entrenamiento.
- Rendimiento debil en combinaciones de flags poco comunes y en pipelines largos; la evaluacion limita la salida a 64 tokens.
- Solo soporta ingles; no se documenta capacidad multilingue.
- No se documentan sesgos especificos, pero al derivar de SmolLM2-1.7B-Instruct puede heredar sesgos del modelo base.
- Riesgo de alucinacion de flags o rutas inexistentes; la validacion en sandbox es recomendable en produccion.
- Licencia apache-2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base SmolLM2-1.7B-Instruct.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tsuki12light/SmolLM2-1.7B-NL2SH-GRPO
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B-Instruct
- Modelo de referencia Qwen2.5-Coder-3B NL2SH: https://huggingface.co/westenfelder/Qwen2.5-Coder-3B-Instruct-NL2SH
