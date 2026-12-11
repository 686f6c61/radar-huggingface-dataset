# yu-ken0207/Llama-3.1-8B-ALFWorld-TaskDecomposer-LoRA

## Resumen

Llama-3.1-8B-ALFWorld-TaskDecomposer-LoRA es un adaptador LoRA desarrollado por el usuario yu-ken0207 sobre el modelo base unsloth/Meta-Llama-3.1-8B-Instruct-bnb-4bit. Su proposito es descomponer tareas domesticas de alto nivel (por ejemplo, "Put a clean mug on the desk.") en la secuencia de pasos que ejecutaria un robot, siguiendo el estilo de las anotaciones humanas del dataset ALFRED. Forma parte de un conjunto de tres pequenos agentes de planificacion entrenados sobre datos de ALFRED / ALFWorld para tareas de robotica domestica simulada.

El adaptador se entrena sobre el split `train` de ALFRED y se evalua en `valid_unseen` (habitaciones nunca vistas en entrenamiento) y `valid_seen` (habitaciones vistas con tareas distintas). Con greedy decoding, mejora de forma notable al modelo base con prompting few-shot: ROUGE-L F1 de 0,528 frente a 0,421 en `valid_unseen`, y una tasa de acierto en el numero de pasos del 58,3 % frente al 24,2 %.

Es relevante como ejemplo de ajuste fino eficiente (LoRA r=16, 100 pasos, ~800 ejemplos vistos) para una tarea muy concreta de planificacion, con evaluacion honesta y reproducible. No es un modelo de proposito general ni esta pensado para robots reales, sino para experimentacion en entornos simulados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) con adaptador LoRA sobre proyecciones q/k/v/o |
| Parametros totales | 8 000 millones (modelo base); el adaptador LoRA es de rango 16 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 000 tokens (heredada de Llama 3.1 8B Instruct; no se especifica en la model card) |
| Tipos de cuantizacion | Base en 4 bits (bnb-4bit); el adaptador se aplica sobre esa base |
| Idiomas soportados | Ingles (entradas) y chino (instruccion del prompt); entrenado solo con entradas en ingles |
| Licencia | Llama 3.1 Community License (con Acceptable Use Policy) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Llama 3.1 8B Instruct cuantizado a 4 bits (bnb-4bit) mediante PEFT. La configuracion LoRA es r=16, alpha=16, dropout 0, sobre las proyecciones q/k/v/o. El entrenamiento consistio en 100 pasos con batch size 2 y acumulacion de gradiente de 4 (aproximadamente 800 ejemplos vistos), learning rate 2e-4, AdamW de 8 bits y semilla 3407. Se realizo en enero de 2025 con Unsloth 2024.12, transformers 4.47.1 y torch 2.5.1.

Los datos de entrenamiento provienen del dataset yu-ken0207/output_high_descs_with_high_descs (20 396 ejemplos), extraido del split `json_2.1.1/train` de ALFRED (licencia MIT). La tarea aprende a mapear una descripcion de tarea a la lista de pasos de alto nivel. Nota importante: la instruccion del prompt enuncia la direccion inversa (pasos a tarea), pero los datos mapean tarea a pasos, por lo que el adaptador hace esto ultimo. No se menciona RLHF ni DPO; es un ajuste supervisado.

## Capacidades

- Generacion de listas de pasos de alto nivel a partir de una descripcion de tarea domestica, en el estilo de las anotaciones de ALFRED.
- Planificacion de tareas para entornos simulados de robotica domestica (ALFWorld).
- Encadenamiento con otro adaptador (SubTaskPlanner) para convertir cada paso en un comando ejecutable en el juego ALFWorld.
- Generacion de texto conversacional (pipeline text-generation) heredada del modelo base.
- Soporte multilingue limitado: entradas en ingles, instruccion en chino.
- No se documenta soporte de tool calling, function calling, agentes multi-paso generales, vision, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Descomposicion de tareas en entornos simulados: dado un objetivo como "Put a clean mug on the desk.", el adaptador genera la secuencia de pasos que un agente simulado ejecutaria; es adecuado porque se entreno exactamente sobre ese formato de anotacion.
- Investigacion en planificacion robotica: sirve como componente de un pipeline de agentes (TaskDecomposer + SubTaskPlanner) para estudiar la viabilidad de descomponer y ejecutar tareas en ALFWorld.
- Evaluacion de tecnicas de ajuste fino eficiente: con solo 100 pasos y ~800 ejemplos vistos, mejora el ROUGE-L F1 del base con few-shot de 0,421 a 0,528 en `valid_unseen`, lo que lo hace util como referencia metodologica.
- Generacion de datos sinteticos de pasos: puede producir listas de pasos para aumentar datasets de planificacion en dominios simulados similares.
- Benchmarking de adaptadores LoRA: permite comparar estrategias de prompting (base con prompt de entrenamiento, base few-shot y adaptador) sobre las mismas metricas.
- Docencia y prototipado: ejemplo reproducible de entrenamiento LoRA con Unsloth y PEFT sobre un modelo de 8B en 4 bits, con codigo disponible en el repositorio llama-lora-finetuner.

## Benchmarks y rendimiento

Resultados con greedy decoding sobre ALFRED (mejor de las 3 anotaciones humanas para ROUGE-L F1):

| Split | Metrica | Base, prompt de entrenamiento | Base, few-shot | Con LoRA |
|---|---|---:|---:|---:|
| valid_unseen (n = 821) | ROUGE-L F1 | 0,207 | 0,421 | **0,528** |
| valid_unseen | Mismo numero de pasos que la anotacion | 0,4 % | 24,2 % | **58,3 %** |
| valid_seen (n = 820) | ROUGE-L F1 | 0,211 | 0,436 | **0,552** |
| valid_seen | Mismo numero de pasos que la anotacion | 0,2 % | 25,1 % | **55,4 %** |

Resultados encadenados en el juego ALFWorld (TaskDecomposer + SubTaskPlanner), con mapeo de comandos no aceptados al mas cercano aceptado: 13/134 partidas completadas en `valid_unseen` y 17/140 en `valid_seen`, frente a 2/134 y 7/140 del base con prompting. Con comandos tal cual: 6/134 y 3/140, frente a 1/134 y 1/140.

## Requisitos de hardware

- VRAM estimada: el modelo base en 4 bits ocupa aproximadamente 5-6 GB; con el adaptador LoRA y overhead de inferencia, se estiman 8-12 GB en funcion de la longitud de contexto y el batch.
- GPU recomendadas: A100 o H100 para mayor throughput; RTX 4090, RTX 3090 o RTX 4080 para uso individual.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas (por ejemplo, RTX 3060 12 GB, RTX 4070 Ti, RTX 4090) usando la base en 4 bits.
- Opciones de despliegue: transformers + PEFT (metodo documentado), vLLM y TGI para servir el modelo fusionado; llama.cpp/Ollama requeririan fusionar el adaptador y convertir a GGUF (no documentado por el autor).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-ALFWorld-TaskDecomposer-LoRA | 8B (base) + LoRA | 128k (base) | Descomposicion de tareas ALFRED | Llama 3.1 Community | Hugging Face (adaptador) |
| Llama-3.1-8B-Instruct (base) | 8B | 128k | Proposito general | Llama 3.1 Community | Hugging Face |
| SubTaskPlanner (mismo autor) | 8B (base) + LoRA | 128k (base) | Conversion de pasos en comandos | Llama 3.1 Community | Hugging Face |
| Tercer agente de planificacion del autor | no disponible | no disponible | Planificacion ALFWorld | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros adaptadores de planificacion en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado sobre una porcion pequena de ALFRED para un entorno domestico simulado; no esta pensado para robots reales ni para otros dominios tal cual.
- Solo se vieron entradas en ingles en entrenamiento (la instruccion del prompt esta en chino).
- El prompt debe coincidir caracter por caracter con la plantilla de entrenamiento (indentacion de 8 espacios; termina con 7 espacios); pequenas variaciones pueden degradar la salida.
- La instruccion del prompt enuncia la direccion inversa (pasos a tarea), pero el adaptador hace tarea a pasos; hay que tenerlo en cuenta al integrarlo.
- En el encadenamiento con SubTaskPlanner, ninguno de los agentes ve las respuestas del juego, por lo que lugares y numeros de instancia son conjeturas y pocas tareas se completan (13/134 y 17/140).
- Riesgo de alucinacion en pasos o lugares no presentes en el entorno; no se documentan sesgos especificos.
- Uso comercial sujeto a la Llama 3.1 Community License y su Acceptable Use Policy.
- Para produccion, conviene validar el adaptador en el entorno concreto y considerar fusionarlo con la base para simplificar el despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/yu-ken0207/Llama-3.1-8B-ALFWorld-TaskDecomposer-LoRA
- Modelo base: https://huggingface.co/unsloth/Meta-Llama-3.1-8B-Instruct-bnb-4bit
- Dataset de entrenamiento: https://huggingface.co/datasets/yu-ken0207/output_high_descs_with_high_descs
- Codigo de entrenamiento y evaluacion: https://github.com/yu-ken0207/llama-lora-finetuner
- Resultados encadenados en ALFWorld: https://github.com/yu-ken0207/llama-lora-finetuner#chained-together-in-the-alfworld-game
- Resultados por paso: https://github.com/yu-ken0207/llama-lora-finetuner#scores-per-step-for-the-first-three-agents
