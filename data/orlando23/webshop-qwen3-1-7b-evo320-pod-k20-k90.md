# orlando23/webshop-qwen3-1.7b-evo320-pod-k20-k90

## Resumen

Repositorio de checkpoints de entrenamiento por refuerzo (RL) sobre el modelo base Qwen/Qwen3-1.7B, publicado por el usuario orlando23 bajo la identificacion orlando23/webshop-qwen3-1.7b-evo320-pod-k20-k90. No se trata de un modelo final fusionado, sino de los estados intermedios en crudo de una ejecucion de entrenamiento con verl y FSDP (checkpoints de los pasos 20 y 90, mas 150 ficheros de analisis de valor por paso en seed_value/).

El entrenamiento se realizo en el entorno WebShop, un benchmark de tareas de compra en linea mediante agentes, con un banco de semillas indexado por tarea (key_granularity=task, bank_env_prefix=webshop). La ejecucion es una replica en RunPod con 4 GPU del job de Slurm 17682 de ai2-01, brazo D320 evo, con WT_D_ANNEAL=320, WT_FLASH_STEPS=150 y WT_FLASH_SAVE_FREQ=10. El codigo utilizado es CO-HARNESS-SEED-RL en el commit 32f1843ff458805730045f988434494865c4477c, rama evo-d320-ckpt10.

Resulta relevante solo para investigadores que necesiten reanudar, analizar o fusionar esta ejecucion concreta de RL de agentes con verl; cualquier uso de inferencia directa exige previamente fusionar los shards FSDP en un modelo Hugging Face. El repositorio ocupa 43,85 GB y esta marcado como privado en la propia model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer (modelo base Qwen3-1.7B); los checkpoints son shards FSDP para world_size 4 |
| Parametros totales | approximately 1.7B (heredados de Qwen3-1.7B; no se detalla recuento exacto) |
| Parametros activos | no procede (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-1.7B) |
| Tipos de cuantizacion | no disponible; los checkpoints estan en formato PyTorch FSDP sin cuantizar |
| Idiomas soportados | no disponibles |
| Licencia | other (segun metadatos de Hugging Face) |
| Formato de pesos | PyTorch FSDP (.pt): model_world_size_4_rank_{0..3}.pt, optim_world_size_4_rank_{0..3}.pt, extra_state_world_size_4_rank_{0..3}.pt; config y tokenizer HF incluidos |

## Arquitectura y entrenamiento

Los checkpoints derivan del modelo Qwen3-1.7B y se obtuvieron mediante aprendizaje por refuerzo ejecutado con la libreria verl usando FSDP (Fully Sharded Data Parallel) sobre 4 ranks de GPU. El entorno de entrenamiento es WebShop, con un banco de semillas indexado por tarea (key_granularity=task, bank_env_prefix=webshop), lo que indica una configuracion de RL basada en valores de semillas para agentes. La ejecucion corresponde al brazo D320 evo de un experimento que replica el job 17682 de Slurm en RunPod con 4 GPU, con los hiperparametros WT_D_ANNEAL=320, WT_FLASH_STEPS=150 y WT_FLASH_SAVE_FREQ=10.

El repositorio contiene dos checkpoints (global_step_20 o K20 y global_step_90 o K90), cada uno con los shards de actor, estado del optimizador, estado extra (RNG y scheduler), configuracion y tokenizer de Hugging Face, ademas de controller.pt, data.pt y seed_bank_manifest.json, que apunta al snapshot del banco de semillas usado en ese paso. Asimismo se incluye la carpeta seed_value/ con 150 ficheros step_000000NN.jsonl de registros trajectory_value por paso. Para reanudar el entrenamiento se necesitan 4 ranks; para obtener un modelo Hugging Face directamente usable hay que fusionar los ficheros model_* con, por ejemplo, el fusionador de verl. No se documentan datos de preentrenamiento, composicion del dataset ni fases de RLHF o DPO, porque el foco del repositorio es exclusivamente la ejecucion de RL en WebShop.

## Capacidades

- Los checkpoints corresponden a una inicializacion Qwen3-1.7B afinada por RL en WebShop; no estan fusionados, por lo que su uso directo en inferencia Hugging Face requiere fusion previa.
- Generacion de texto y razonamiento en el dominio de este modelo base, supeditado al estado del checkpoint (pasos 20 y 90 de la ejecucion).
- Gestion de tareas de agente en entorno WebShop, orientada a acciones secuenciales de compra guiadas por el banco de semillas.
- Se registran trayectorias y valores por paso en seed_value/, utiles para analisis del comportamiento del agente y del entrenamiento.
- Soporte de tool calling, agentes multi-paso, capacidades multilingues, vision, audio o modo thinking: no disponibles o no documentados en la informacion proporcionada.

## Casos de uso

- Reanudar el entrenamiento RL con verl: el repositorio aporta los estados completos de actor, optimizador, RNG y dataloader de los pasos 20 y 90, por lo que puede retomarse la ejecucion exacta con 4 ranks FSDP sin recomputar.
- Fusion de shards para obtener un modelo Hugging Face evaluable: los ficheros model_world_size_4_rank_{0..3}.pt permiten reconstruir el modelo Qwen3-1.7B ajustado con RL (usando el fusionador de verl) y desplegarlo en pipelines estandar de Hugging Face.
- Analisis de la curva de entrenamiento: los 150 ficheros trajectory_value permiten estudiar la evolucion por paso del valor de las trayectorias del agente en WebShop y ajustar hiperparametros como WT_D_ANNEAL o el numero de pasos flash.
- Experimentos de comparacion de brazos de RL: al tratarse del brazo D320 evo de una configuracion replicada, sirve como referencia para comparar otras configuraciones (diferentes D de anealing, semillas o bancos de tareas) en el mismo entorno.
- Investigacion en agentes para entornos de compra simulados: los checkpoints permiten evaluar politicas de accion multi-paso en WebShop y su dependencia del banco de semillas (key_granularity=task), ademas de reproducir los resultados del job 17682 de Slurm.
- Auditoria y reproducibilidad: el repositorio incluye SHA256SUMS sobre 198 ficheros y 43,85 GB, lo que permite verificar integridad de cada checkpoint y del analisis de valores antes de reutilizarlos en experimentos posteriores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al tratarse de checkpoints FSDP sin fusionar, el requisito de entrenamiento es de 4 ranks FSDP (4 GPU) para reanudar, y el de inferencia depende del modelo fusionado final (heredado de Qwen3-1.7B).
- GPU recomendadas para reanudar el entrenamiento: no documentadas especificamente; el entorno de origen fue RunPod con 4 GPU.
- GPU de consumo: no disponible; no se indica compatibilidad con GPU consumer para los checkpoints ni para el modelo fusionado.
- Opciones de despliegue: reanudacion con verl + FSDP a 4 ranks; inferencia tras fusion de shards con el fusionador de verl y despliegue posterior con herramientas compatibles con Hugging Face (no se indican vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| orlando23/webshop-qwen3-1.7b-evo320-pod-k20-k90 | ~1.7B | no disponible | no publicado | other | checkpoints FSDP, no fusionados (43,85 GB) |
| Qwen/Qwen3-1.7B | ~1.7B | no disponible en la informacion | no disponible en la informacion | no especificada en la informacion | modelo base publico en Hugging Face |
| Alternativas RL en WebShop de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los ficheros del repositorio no son un modelo Hugging Face fusionado: no se pueden cargar directamente con transformers en inferencia; es obligatorio fusionar previamente los shards FSDP.
- El repositorio se declara privado en la model card; la disponibilidad publica puede cambiar o restringirse.
- La licencia figura como other sin detalle de condiciones: no es posible asumir uso comercial sin revisar los terminos del modelo base Qwen3-1.7B y del repositorio.
- El seed_bank_manifest.json contiene rutas absolutas del host original, por lo que la reanudacion puede requerir ajustar rutas.
- La reanudacion exige exactamente 4 ranks FSDP; no se documenta compatibilidad con otros tamanos de mundo.
- Los benchmarks y evaluaciones de calidad del agente en WebShop no se han publicado en la informacion proporcionada.
- Idiomas soportados, contexto efectivo y sesgos no estan documentados en el repositorio; se heredan de Qwen3-1.7B pero no se verifican aqui.
- El entrenamiento se realizo sobre un entorno simulado (WebShop) con banco de semillas especifico, por lo que la generalizacion a otros dominios de agente no esta garantizada.

## Enlaces

- https://huggingface.co/orlando23/webshop-qwen3-1.7b-evo320-pod-k20-k90
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Repositorio de codigo citado en la model card: CO-HARNESS-SEED-RL (rama evo-d320-ckpt10, commit 32f1843ff458805730045f988434494865c4477c); no se proporciona URL en la informacion.
- Libreria verl (mencionada en la model card): no se proporciona URL en la informacion.
- No se han encontrado papers, blogs, repos adicionales ni demos en la informacion disponible.
