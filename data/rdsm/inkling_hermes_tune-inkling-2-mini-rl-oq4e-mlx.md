# rdsm/inkling_hermes_tune-inkling-2-mini-rl-oQ4e-mlx

## Resumen

Inkling Hermes Tune es un ajuste fino por refuerzo del modelo `thinkingmachines/Inkling-2-Mini` (26.400 millones de parametros totales, 3.400 millones activos en una arquitectura MoE con bucles), desarrollado por el usuario `rdsm`. El objetivo concreto es convertir un modelo de codigo competente pero con habitos fragiles de terminal en un agente disciplinado que use las herramientas nativas de Nous Research Hermes Agent (`read_file`, `search_files`, `patch`, `write_file`) en lugar de recurrir a `cat`, `sed`, `grep` o heredocs en mas del 80% de las operaciones de fichero.

La innovacion principal es metodologica: el ajuste se ha realizado con RL puro en linea (GSPO con recompensas verificables en sandboxes Docker), sin demostraciones SFT y sin jueces LLM externos. El entrenamiento modifica unicamente las capas de atencion mediante LoRA (17,5 millones de parametros entrenables, el 0,066% del total), manteniendo congelados los 128 expertos MoE enrutados, el router y los pesos MTP. Esto preserva el conocimiento de codigo del modelo base y su precision nativa.

El repositorio publicado es una version cuantizada `oQ4e-mtp` para Apple Silicon con MLX, lista para ejecutar, con un tamano de 16,9 GB. Existe tambien una version fusionada en pesos nativos (20,19 GB) para vLLM y cuantizaciones personalizadas, y un adaptador LoRA BF16 (33,41 MiB). La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucles (Looped MoE), atencion estandar, con Lightning MTP |
| Parametros totales | 26.388.646.400 (26,4B) |
| Parametros activos | 3,4B (MoE con 128 expertos enrutados) |
| Parametros entrenables (LoRA) | 17.498.112 (0,066% del total, 0,51% de los activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ4e (4 bits, sin doble cuantizacion de los 144 expertos MoE); adaptador BF16 disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), adaptador LoRA PEFT BF16, pesos fusionados nativos |

## Arquitectura y entrenamiento

El modelo base es un MoE con 26,4B de parametros totales y 3,4B activos, organizado en 24 capas con 128 expertos enrutados y un mecanismo de bucles (`inkling2_loop`). El ajuste aplica LoRA con `r=32`, `alpha=64` en BF16 sobre las 120 proyecciones de atencion de las 24 capas (`q_proj.linear`, `k_proj.linear`, `v_proj.linear`, `o_proj.linear` y `o_proj.gate_proj`). Los expertos MoE, el router y los pesos MTP permanecen congelados, lo que actua como regularizador estructural: se modifica el modo en que el modelo planifica e invoca herramientas sin alterar su conocimiento de codigo subyacente.

El entrenamiento usa GSPO (Group Sequence Policy Optimization) con recorte de importancia a nivel de secuencia (`eps_low=0.004`, `eps_high=0.006`), que en ablaciones controladas supero a DAPO a nivel de token (75% frente a 26% de disciplina nativa en comprobaciones retenidas). Se aplica enmascaramiento estricto de las observaciones de herramientas: la perdida y el KL se calculan solo sobre tokens del asistente. El KL de referencia se obtiene con `peft.disable_adapter()` (`beta=0.001-0.0025`) con filtrado dinamico por desviacion estandar de recompensa (`min_reward_std=0.025-0.05`). La infraestructura usa un servidor vLLM colocalizado que despierta, carga en caliente el LoRA de 33 MiB en menos de un segundo, genera 64 rollouts multi-turno en Docker (`max_turns=10`, 896 tokens por turno) y se duerme para liberar VRAM mientras PyTorch aplica el paso GSPO.

Las recompensas son cinco componentes verificables sin jueces LLM: ejecucion de tests en Docker aislado con verificacion SHA-256 antimanipulacion; disciplina de herramientas nativas de Hermes con penalizacion de antipatrones de shell; validez de esquema y formato JSON por llamada; recuperacion limpia de errores; y pulido de eficiencia condicionado a ejecucion correcta (Pass-Gated Efficiency Polish). El checkpoint publicado corresponde a `stage4b_eff/checkpoint-10`.

## Capacidades

- Generacion de texto y razonamiento general heredados del modelo base.
- Generacion de codigo y edicion de ficheros mediante herramientas estructuradas (`read_file`, `search_files`, `patch`, `write_file`).
- Uso nativo y preferente de herramientas de Hermes Agent frente a comandos de shell.
- Llamadas a herramientas en paralelo cuando son independientes, con reduccion de latencia de ida y vuelta del 21-50%.
- Recuperacion limpia de errores de test y de herramienta, sin bucles ni correcciones alucinadas.
- Respuestas concisas en tareas resueltas, con reduccion de tokens de salida del 25-56%.
- Soporte de tool calling con validacion de esquema JSON en las llamadas.
- Capacidades de agente multi-paso en entornos Docker.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision, audio o modo thinking explicito: no disponibles en la informacion proporcionada.

## Casos de uso

- Agente de codigo autonomo en Hermes Agent: el modelo puede leer, buscar, parchear y escribir ficheros con las herramientas nativas del framework, reservando `terminal` para tests, builds y git, lo que reduce errores de manipulacion de ficheros en produccion.
- Refactorizacion multi-fichero: al agrupar lecturas y busquedas independientes en paralelo, reduce el numero de turnos y el tiempo de reloj en tareas que tocan varios ficheros a la vez.
- Reparacion de tests fallidos en CI: el modelo diagnostica y corrige fallos de test con recompensas entrenadas especificamente para recuperacion limpia de errores, evitando bucles de comandos fallidos.
- Asistente de desarrollo en Apple Silicon: la version `oQ4e-mtp` de 16,9 GB esta lista para ejecutar en MLX, adecuada para estaciones de trabajo Mac con memoria unificada amplia.
- Despliegue en vLLM: la version fusionada en pesos nativos (20,19 GB) permite servir el modelo con vLLM y cuantizaciones personalizadas en GPUs de datacenter.
- Investigacion en RL autonomo: el adaptador LoRA BF16 de 33,41 MiB y el pipeline GSPO con recompensas verificables sirven como referencia reproducible para experimentos de RL sin SFT ni jueces LLM.
- Automatizacion de tareas de mantenimiento de repositorios: la disciplina de herramientas y la concision en tareas resueltas reducen el coste por tarea en pipelines de agentes con presupuesto de tokens limitado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card reporta metricas internas del entrenamiento (disciplina nativa del 75% frente al 26% de DAPO en comprobaciones retenidas, reduccion de latencia del 21-50% y de tokens de salida del 25-56%), pero no tablas de MMLU, HumanEval, GSM8K ni comparaciones numericas con otros modelos.

## Requisitos de hardware

- Version `oQ4e-mtp` (MLX): 16,9 GB de pesos en 4 bits; requiere Apple Silicon con memoria unificada suficiente para pesos mas cache KV (no disponible el detalle exacto).
- Version fusionada en pesos nativos: 20,19 GB, pensada para vLLM y GPUs de datacenter (A100, H100) o cuantizaciones personalizadas.
- Adaptador LoRA BF16: 33,41 MiB, cargable sobre el modelo base en cualquier hardware que soporte el base.
- Consumer GPU: no se especifica en la informacion proporcionada; el tamano de 16,9 GB en 4 bits sugiere que requiere GPUs con al menos 24 GB de VRAM si se porta fuera de MLX, aunque no hay confirmacion.
- Despliegue: MLX (Apple Silicon), vLLM (version fusionada) y PEFT para el adaptador.
- Latencia y throughput: no disponibles de forma absoluta; la model card reporta mejoras relativas del 21-50% en latencia de ida y vuelta por el batching paralelo de herramientas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling Hermes Tune (este) | 26,4B totales / 3,4B activos | no disponible | Apache 2.0 | MLX oQ4e, LoRA BF16, fusionado | RL puro sobre atencion para disciplina de herramientas Hermes |
| thinkingmachines/Inkling-2-Mini (base) | 26,4B totales / 3,4B activos | no disponible | no disponible | safetensors | Modelo de codigo sin ajuste de agente; usa terminal en >80% de operaciones de fichero |
| Alternativas de agente de codigo de tamano similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |

## Limitaciones y advertencias

- El ajuste esta especializado en Hermes Agent; fuera de ese framework las herramientas nativas (`read_file`, `search_files`, `patch`, `write_file`) pueden no estar disponibles y la ventaja de disciplina se pierde.
- Solo se han modificado las capas de atencion; los sesgos y limitaciones del modelo base en conocimiento factual, idiomas y contexto persisten sin cambios.
- Riesgo de alucinacion heredado del modelo base; las recompensas de error se centran en herramientas y tests, no en veracidad factual general.
- La longitud de contexto no esta documentada en la informacion disponible, lo que impide garantizar tareas de contexto largo.
- Idiomas soportados no documentados; no se puede confirmar calidad en castellano u otros idiomas distintos del ingles.
- La version publicada es una cuantizacion 4 bits para MLX; para produccion en GPU conviene usar la version fusionada o cuantizaciones propias.
- El modelo se entreno con recompensas verificables en sandboxes Docker; comportamientos fuera de ese dominio (APIs externas, entornos sin tests) no estan cubiertos por el entrenamiento.
- Licencia Apache 2.0 permite uso comercial, pero se debe verificar la licencia del modelo base `thinkingmachines/Inkling-2-Mini`, no disponible en la informacion proporcionada.
- Modelo con solo 110 descargas y 3 likes en el momento de la ficha; madurez y soporte comunitario limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rdsm/inkling_hermes_tune-inkling-2-mini-rl-oQ4e-mlx
- Pesos fusionados nativos: https://huggingface.co/rdsm/inkling_hermes_tune-inkling-2-mini-rl-merged
- Adaptador LoRA BF16: https://huggingface.co/rdsm/inkling_hermes_tune-inkling-2-mini-rl-lora
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Paper, blog o repositorio adicional: no disponible en la informacion proporcionada.
