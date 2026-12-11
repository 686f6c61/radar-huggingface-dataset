# yu-ken0207/Llama-3.1-8B-ALFWorld-SubTaskPlanner-LoRA

## Resumen

Llama-3.1-8B-ALFWorld-SubTaskPlanner-LoRA es un adaptador LoRA de tipo PEFT construido sobre `unsloth/Meta-Llama-3.1-8B-Instruct-bnb-4bit`, una version cuantizada a 4 bits del modelo Llama 3.1 8B Instruct de Meta. Lo desarrolla el usuario yu-ken0207 y forma parte de un conjunto de tres pequenos agentes de planificacion para tareas de robotica domestica entrenados con datos de ALFRED y ALFWorld.

El adaptador resuelve un problema muy concreto: dado el texto de un paso de una tarea (por ejemplo, "Pick up the clock from the back of the desk."), genera el comando textual de ALFWorld correspondiente a ese paso, como `take alarmclock 1 from desk 2`. No recibe informacion sobre la habitacion ni sobre el estado del entorno, por lo que debe inferir nombres de objetos, receptaculos y numeros de instancia.

Es relevante como ejemplo de ajuste fino eficiente (LoRA r=16 sobre las proyecciones q/k/v/o) aplicado a un dominio estrecho de planificacion simbolica, con evaluacion comparativa frente al modelo base con y sin prompting few-shot. El repositorio es pequeno (0,1 GB) y solo contiene los pesos del adaptador, no el modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Llama 3.1 8B Instruct, base cuantizada a 4 bits |
| Parametros totales | 8 mil millones en el modelo base; el adaptador LoRA es de rango 16 sobre q/k/v/o |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Llama 3.1, no confirmada en la model card) |
| Tipos de cuantizacion | base en 4 bits (bnb-4bit); el adaptador se distribuye en safetensors |
| Idiomas soportados | en, zh (las entradas de entrenamiento son en ingles; la instruccion del prompt es en chino) |
| Licencia | Llama 3.1 Community License (con Acceptable Use Policy) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Llama 3.1 8B Instruct, un transformer decoder-only denso de 8 mil millones de parametros, en su version cuantizada a 4 bits de Unsloth. El ajuste fino usa LoRA con r=16, alpha=16, dropout 0, aplicado exclusivamente a las proyecciones q/k/v/o. El entrenamiento consistio en 100 pasos con batch size 2 y acumulacion de gradiente de 4 (unos 800 ejemplos vistos), learning rate 2e-4, AdamW de 8 bits y semilla 3407. Se realizo en enero de 2025 con Unsloth 2024.12, transformers 4.47.1 y torch 2.5.1.

Los datos de entrenamiento provienen del dataset `yu-ken0207/output_high_descs_with_policy_commands` (7.536 ejemplos), extraido del split `json_2.1.1/train` de ALFRED (licencia MIT). No se menciona uso de RLHF ni DPO. La innovacion principal no esta en la arquitectura sino en el enfoque: un agente de planificacion de subtareas que transforma descripciones en lenguaje natural a comandos simbolicos de ALFWorld, pensado para encadenarse con otro agente (TaskDecomposer) que descompone la tarea completa.

## Capacidades

- Generacion de comandos textuales de ALFWorld a partir de la descripcion de un paso de tarea.
- Inferencia de nombres de objetos, receptaculos y numeros de instancia (con incertidumbre, ya que no ve el entorno).
- Generacion de texto conversacional (heredada del modelo base Instruct).
- Soporte de tool calling / function calling: no documentado en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: si, como componente de un pipeline de dos agentes (TaskDecomposer + SubTaskPlanner).
- Capacidades multilingues: entradas en ingles, instruccion en chino; no se documentan otras lenguas.
- Capacidades especiales: no se documentan modo thinking, vision ni audio.

## Casos de uso

- Planificacion de subtareas en entornos simulados ALFWorld: el adaptador convierte cada descripcion de paso en un comando ejecutable, integrándose en el bucle de evaluacion estandar de ALFWorld.
- Investigacion en agentes de robotica domestica: sirve como componente de bajo coste para estudiar el encadenamiento de descomposicion de tareas y planificacion de subtareas.
- Generacion de comandos simbolicos para benchmarking: permite comparar estrategias de prompting few-shot frente a ajuste fino LoRA en tareas de mapeo texto-a-comando.
- Prototipado de pipelines de planificacion: al ser un adaptador pequeno (0,1 GB), se puede cargar y descargar rapidamente en experimentos con multiples agentes.
- Estudio de robustez ante entradas sin contexto de entorno: util para medir la tasa de acierto cuando el modelo debe adivinar objetos y receptaculos.
- Base para ajuste fino adicional: al ser un adaptador PEFT, se puede reentrenar o combinar con otros adaptadores sobre el mismo modelo base para dominios de planificacion similares.

## Benchmarks y rendimiento

Resultados de evaluacion con decodificacion greedy, comparando el modelo base con prompt de entrenamiento, el base con prompting few-shot y el adaptador LoRA:

| Split | Metrica | Base, prompt de entrenamiento | Base, prompted (few-shot) | Con LoRA |
|---|---|---:|---:|---:|
| valid_unseen (n = 1612) | Coincidencia de comando, ignorando numeros de instancia | 0,0% | 57,0% | **65,3%** |
| valid_unseen (n = 1612) | Coincidencia exacta, incluyendo numeros | 0,0% | 31,9% | **38,6%** |
| valid_seen (n = 2058) | Coincidencia de comando, ignorando numeros de instancia | 0,0% | 51,6% | **55,2%** |
| valid_seen (n = 2058) | Coincidencia exacta, incluyendo numeros | 0,0% | 31,6% | **35,9%** |

Resultados encadenados con el otro agente en partidas de ALFWorld:

| Split | Metrica | Base prompted | Con LoRA (mapeo a comando aceptado mas cercano) | Con LoRA (comandos tal cual) |
|---|---|---:|---:|---:|
| valid_unseen (134 partidas) | Partidas completadas | 2/134 | 13/134 | 6/134 |
| valid_seen (140 partidas) | Partidas completadas | 7/140 | 17/140 | 3/140 |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base en 4 bits ocupa aproximadamente 5-6 GB de VRAM; el adaptador anade una cantidad minima (rango 16 sobre q/k/v/o).
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060, 3070, 4060, 4070, 4080, 4090); en datacenter, A100 o H100 sobran para este tamano.
- Cabe en GPU consumer: si, en tarjetas con al menos 8 GB de VRAM en configuracion 4 bits.
- Opciones de despliegue: transformers + PEFT (metodo documentado en la model card); vLLM, llama.cpp, Ollama o TGI no estan documentados para este adaptador en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros adaptadores de planificacion en la informacion proporcionada. Como referencia, la model card compara contra el mismo modelo base con y sin prompting few-shot (ver seccion de benchmarks). Alternativas como otros adaptadores ALFWorld o modelos de planificacion especificos no estan documentadas aqui.

## Limitaciones y advertencias

- Entrenado sobre una porcion pequena de ALFRED para un entorno domestico simulado; no esta pensado para robots reales ni para otros dominios tal cual.
- Solo vio entradas en ingles durante el entrenamiento (la instruccion del prompt es en chino).
- No ve la habitacion ni el estado del entorno, por lo que adivina nombres de objetos, receptaculos y numeros de instancia; esto limita la tasa de partidas completadas.
- El prompt debe coincidir caracter por caracter con la plantilla de entrenamiento (indentacion de 8 espacios; el prompt termina con 7 espacios); pequeñas variaciones degradan el rendimiento.
- Riesgo de alucinacion en nombres de objetos o receptaculos no presentes en el entorno.
- Licencia Llama 3.1 Community License: el uso comercial esta sujeto a la Acceptable Use Policy de Meta; revisar los terminos antes de produccion.
- No se documentan sesgos especificos en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yu-ken0207/Llama-3.1-8B-ALFWorld-SubTaskPlanner-LoRA
- Dataset de entrenamiento: https://huggingface.co/datasets/yu-ken0207/output_high_descs_with_policy_commands
- Modelo base: https://huggingface.co/unsloth/Meta-Llama-3.1-8B-Instruct-bnb-4bit
- Codigo de entrenamiento y evaluacion: https://github.com/yu-ken0207/llama-lora-finetuner
- Resultados detallados: https://github.com/yu-ken0207/llama-lora-finetuner#scores-per-step-for-the-first-three-agents
- Resultados encadenados en ALFWorld: https://github.com/yu-ken0207/llama-lora-finetuner#chained-together-in-the-alfworld-game
