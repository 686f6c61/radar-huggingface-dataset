# satheesh18/nemotron-lightning-bugfix-grpo-v4

## Resumen

Nemotron-lightning-bugfix-grpo-v4 es un ajuste fino del modelo NVIDIA Nemotron 3.5 Lightning 30B-A3B, un transformer de tipo MoE con 31.577.940.288 parametros totales y aproximadamente 3.000 millones de parametros activos por token (la nomenclatura A3B del modelo base asi lo indica). Lo desarrolla el usuario satheesh18 y esta especializado en la correccion automatica de bugs en repositorios Python pequenos mediante el uso de herramientas (leer, listar, editar, escribir ficheros y ejecutar tests).

El modelo se ha post-entrenado con GRPO online (variante de RL con perdida DAPO) dentro del entorno Halo 1.3.0, usando LoRA de rango 32 que posteriormente se fusiono en los pesos bf16. Resuelve un problema concreto: que un agente de codigo corrija errores en codigo real con el minimo numero de llamadas a herramientas, algo critico en pipelines de CI/CD y en tareas de mantenimiento automatizado.

Es relevante porque demuestra que el RL online sobre entornos con recompensa verificable (tests ocultos en sandbox aislado) mejora de forma sustancial tanto la tasa de exito como la eficiencia de llamadas a herramientas en modelos MoE de tamano medio. Forma parte del track ft-nemotron de la competicion White Circle Halo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia Nemotron H, tag `nemotron_h`) |
| Parametros totales | 31.577.940.288 |
| Parametros activos | aproximadamente 3.000 millones (A3B, segun nomenclatura del modelo base) |
| Longitud de contexto | 40.960 tokens (configurado en el comando de servicio con `--max-model-len 40960`) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; el modelo base admite cuantizaciones estandar, pero no se documentan en la ficha) |
| Idiomas soportados | no disponibles (la model card no los especifica) |
| Licencia | openmdw-1.1 (Open Model Development Weight, enlace en la model card) |
| Formato de pesos | safetensors (transformers, bf16) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) de la familia Nemotron H, con 31.577 millones de parametros totales y unos 3.000 millones activos por token. Sobre esa base se aplico un post-entrenamiento con GRPO online (Group Relative Policy Optimization) con perdida DAPO, dentro del framework Halo 1.3.0. El entrenamiento consistio en 36 pasos de 32 episodios con LoRA r32, ejecutado sobre 4 GPU H200: el entrenador (con paralelismo de expertos EP2 en dos GPU) y dos servidores vLLM 0.32.0 que recibian actualizaciones de pesos en vivo. Un detalle tecnico destacable es que Halo rechazaba el RL online para Nemotron; el autor lo resolvio empujando tambien el parametro `gate.e_score_correction_bias` del router junto con los pesos, lo que permite que el enrutamiento de expertos se mantenga coherente durante las actualizaciones.

Los datos de entrenamiento son 900 tareas de correccion de bugs mutadas a partir de MBPP+, la mitad de ellas en un nivel "hard" con dos bugs simultaneos y un informe solo en prosa. La recompensa se calcula ejecutando los tests ocultos en un sandbox limpio que solo contiene los ficheros fuente del repositorio, de modo que editar los tests o plantar ficheros no aporta recompensa. Ademas, cada llamada a herramienta a partir de la tercera tiene un coste pequeno, lo que incentiva la eficiencia. No hay solapamiento exacto ni casi duplicado entre entrenamiento y evaluacion.

## Capacidades

- Generacion de codigo y correccion de bugs en Python con acceso a herramientas de fichero y ejecucion de tests.
- Razonamiento multi-paso con modo de pensamiento (etiquetas think) y presupuesto de razonamiento configurable (3072 tokens en la evaluacion).
- Tool calling / function calling: lectura, listado, edicion y escritura de ficheros, mas ejecucion de tests.
- Comportamiento de agente: planificacion, edicion iterativa y verificacion mediante tests en bucle.
- Eficiencia de herramientas: reduccion del numero de llamadas por episodio respecto al modelo base.
- Capacidades multilingues: no disponibles (no documentadas).
- Capacidades de vision o audio: no disponibles (no documentadas).

## Casos de uso

- Reparacion automatica de bugs en CI/CD: el modelo recibe el fallo de un test en un repositorio Python pequeno, inspecciona los ficheros con las herramientas y aplica el parche, reduciendo las llamadas por episodio (6,78 frente a 8,21 del base en test_fresh), lo que abarata la ejecucion en pipelines.
- Agente de mantenimiento en repositorios de scripts: util para corregir funciones sueltas con errores reportados en prosa, escenario en el que el modelo alcanza 0,663 de tasa de exito en el nivel hard.
- Triaje y correccion de bugs en entornos de evaluacion tipo HumanEval+/QuixBugs: con 0,961 y 0,772 de exito respectivamente en datos fuera de distribucion, sirve como componente de un sistema de reparacion automatica de soluciones de programacion.
- Asistente de desarrollo integrado en IDE o bot de revision: puede leer el repositorio, localizar la funcion defectuosa, editarla y ejecutar los tests para validar el cambio antes de proponerlo.
- Generacion de parches con verificacion: el bucle agente con ejecucion de tests permite producir parches que ya han pasado la suite, reduciendo la carga de revision manual.
- Investigacion en RL para agentes de codigo: el modelo y su receta (rama `work` del repositorio Halo, directorio `competition/bugfix/`) sirven como referencia reproducible para experimentar con GRPO online y recompensas verificables.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 424 tareas retenidas, media de las semillas de evaluacion 0, 1 y 2, en bf16 con vLLM 0.32.0, maximo 12 turnos y presupuesto de pensamiento de 3072 tokens.

| Split | Exito base | Exito v4 | Llamadas base | Llamadas v4 |
|---|---|---|---|---|
| 424 tareas agrupadas | 0,683 | 0,848 | no disponible | no disponible |
| test_fresh (130) | 0,769 | 0,882 | 8,21 | 6,78 |
| hard: 2 bugs, informe en prosa (88) | 0,458 | 0,663 | 11,44 | 10,35 |
| Bugs HumanEval+, fuera de distribucion (146) | 0,813 | 0,961 | 8,33 | 6,63 |
| QuixBugs, fuera de distribucion (60) | 0,511 | 0,772 | 10,60 | 8,56 |

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: alrededor de 63 GB solo para pesos (el repositorio ocupa 63,2 GB), mas cache KV y cache SSM; se recomienda al menos 80 GB por GPU o tensor paralelismo en varias GPU.
- GPU recomendadas: H200 o H100 de 80 GB para bf16 sin cuantizar; A100 de 80 GB como alternativa; para cuantizaciones de 8 o 4 bits podria caber en GPU consumer de 24 GB, aunque no se documentan cuantizaciones oficiales.
- Cabe en GPU consumer: no en bf16; solo con cuantizacion agresiva y no verificada en la ficha.
- Opciones de despliegue: vLLM 0.32.0 es el runtime usado en la evaluacion, con `--mamba-ssm-cache-dtype float32`, `--enable-prefix-caching`, `--enable-auto-tool-choice`, `--tool-call-parser qwen3_coder`, `--reasoning-parser nemotron_v3` y `--max-model-len 40960`. Otros runtimes (llama.cpp, Ollama, TGI) no estan documentados para este modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Exito en bug-fix (referencia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nemotron-lightning-bugfix-grpo-v4 | 31,6 B totales / ~3 B activos | 40.960 | 0,848 en 424 tareas; 0,961 en HumanEval+ | openmdw-1.1 | Hugging Face |
| NVIDIA Nemotron 3.5 Lightning 30B-A3B (base) | 31,6 B totales / ~3 B activos | 40.960 (configurado) | 0,683 en 424 tareas; 0,813 en HumanEval+ | openmdw-1.1 (segun modelo base) | Hugging Face |
| Alternativas de agente de codigo de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa con otros agentes de correccion de bugs no esta disponible en la informacion proporcionada; la unica comparacion documentada es frente al modelo base.

## Limitaciones y advertencias

- Los bugs son mutaciones de funciones Python individuales en repositorios de pocas funciones; no se ha validado en proyectos reales de gran tamano.
- El nivel hard se queda en 0,663 de exito y presenta una dispersion amplia entre semillas.
- El modelo se entreno una sola vez (una semilla), por lo que la robustez estadistica de los resultados es limitada.
- Riesgo de alucinacion en la localizacion del bug y en la propuesta de parches cuando el repositorio es grande o el informe es ambiguo.
- Sesgos conocidos: no documentados en la model card.
- Idiomas soportados: no documentados; el entrenamiento se centra en codigo Python y probablemente en informes en ingles.
- Licencia openmdw-1.1: conviene revisar los terminos exactos antes de uso comercial, ya que la model card la marca como "other" con nombre openmdw-1.1.
- El despliegue requiere vLLM con soporte de cache SSM en float32 y parsers especificos; otros runtimes no estan validados.
- La eficiencia de llamadas solo se bonifica a partir de la tercera llamada; en tareas muy simples el beneficio es marginal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/satheesh18/nemotron-lightning-bugfix-grpo-v4
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Dataset de entrenamiento: https://huggingface.co/datasets/satheesh18/halo-bugfix-v4
- Dataset de evaluacion: https://huggingface.co/datasets/satheesh18/halo-bugfix-eval-v4
- Repositorio Halo (rama `work`, directorio `competition/bugfix/`): https://github.com/satheesh18/halo
- Framework Halo: https://github.com/whitecircle/halo
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
