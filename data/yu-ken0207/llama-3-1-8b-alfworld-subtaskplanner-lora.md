# yu-ken0207/Llama-3.1-8B-ALFWorld-SubTaskPlanner-LoRA

## Resumen

Llama-3.1-8B-ALFWorld-SubTaskPlanner-LoRA es un adaptador LoRA desarrollado por yu-ken0207 sobre el modelo base unsloth/Meta-Llama-3.1-8B-Instruct-bnb-4bit. Su proposito es actuar como planificador de subtareas para entornos de robotica domestica simulada, concretamente el benchmark ALFWorld derivado de ALFRED. Dada una descripcion de paso en ingles (por ejemplo, "Pick up the clock from the back of the desk."), el adaptador genera el comando textual de ALFWorld correspondiente, como `take alarmclock 1 from desk 2`.

El modelo forma parte de un conjunto de tres pequenos agentes de planificacion entrenados sobre datos de ALFRED/ALFWorld. El adaptador no recibe informacion del estado de la habitacion: solo ve la descripcion del paso, por lo que debe inferir nombres de objetos, receptaculos y numeros de instancia. Esto lo convierte en un componente de un pipeline mayor de planificacion, no en un agente autonomo completo.

Es relevante como ejemplo de ajuste fino eficiente (LoRA r=16) sobre un modelo de 8B con cuantizacion de 4 bits, aplicado a una tarea de traduccion de lenguaje natural a comandos estructurados en un dominio cerrado. El repositorio es pequeno (0,1 GB) y la licencia es la Llama 3.1 Community License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1 8B Instruct) con adaptador LoRA |
| Parametros totales | 8B en el modelo base; el adaptador LoRA es de rango 16 sobre proyecciones q/k/v/o |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Llama 3.1, no confirmada en la ficha) |
| Tipos de cuantizacion | modelo base en bnb-4bit; el adaptador se distribuye en safetensors |
| Idiomas soportados | en, zh (instruccion en chino, entradas en ingles) |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Llama 3.1 8B Instruct, un transformer decoder-only. El ajuste fino emplea LoRA con rango 16, alpha 16 y dropout 0, aplicado sobre las proyecciones q/k/v/o. El entrenamiento consistio en 100 pasos con batch size 2 y acumulacion de gradiente 4 (aproximadamente 800 ejemplos vistos), tasa de aprendizaje 2e-4, AdamW de 8 bits y semilla 3407. Se realizo en enero de 2025 con Unsloth 2024.12, transformers 4.47.1 y torch 2.5.1.

Los datos de entrenamiento provienen del dataset yu-ken0207/output_high_descs_with_policy_commands, con 7.536 ejemplos extraidos del split `json_2.1.1/train` de ALFRED (licencia MIT). No se menciona RLHF ni DPO; es un ajuste supervisado directo sobre pares instruccion-respuesta. El prompt de entrenamiento tiene un formato muy especifico (indentacion de 8 espacios y terminacion con 7 espacios) que debe reproducirse caracter por caracter en inferencia.

## Capacidades

- Generacion de comandos ALFWorld a partir de descripciones de pasos en lenguaje natural.
- Traduccion de instrucciones en ingles a comandos estructurados del tipo `take <objeto> <n> from <receptaculo> <n>`.
- Inferencia de nombres de objetos, receptaculos y numeros de instancia a partir de la descripcion del paso.
- Generacion de texto conversacional (heredada del modelo base Llama 3.1 Instruct).
- Soporte de instrucciones en chino (la instruccion del sistema esta en chino) con entradas en ingles.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni audio en la informacion disponible.

## Casos de uso

- Planificacion de subtareas en simulacion ALFWorld: el adaptador convierte cada descripcion de paso en el comando textual que el entorno simulado espera, integrándose en un bucle de planificacion que recorre los pasos de una tarea.
- Evaluacion de pipelines de robotica simulada: sirve como modulo de traduccion lenguaje natural a accion dentro de un agente mayor que si dispone del estado de la habitacion.
- Generacion de datos sinteticos de comandos: puede producir comandos ALFWorld a partir de descripciones de pasos para aumentar datasets de entrenamiento en dominios de planificacion.
- Prototipado de asistentes de navegacion domestica: util para experimentar con arquitecturas de planificacion jerarquica antes de pasar a entornos reales.
- Investigacion en ajuste fino eficiente: ejemplo reproducible de LoRA sobre un modelo de 8B cuantizado a 4 bits para una tarea de dominio cerrado.
- Benchmarking de adaptadores de dominio: permite comparar estrategias de prompting y ajuste en tareas de mapeo estructurado con vocabulario restringido.

## Benchmarks y rendimiento

Resultados de evaluacion del autor (greedy decoding, mismo prompt de entrenamiento; base = Llama 3.1 8B Instruct 4-bit sin adaptador):

| Metrica | valid_unseen (n = 1612): base → LoRA | valid_seen (n = 2058): base → LoRA |
|---|---:|---:|
| Coincidencia de comando ignorando numeros de instancia | 0,0% → 65,3% | 0,0% → 55,2% |
| Coincidencia exacta incluyendo numeros | 0,0% → 38,6% | 0,0% → 35,9% |

El autor advierte que la puntuacion base de 0,0% se debe principalmente a que el modelo base no responde en el formato esperado, no a una incapacidad total de la tarea. No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo base en bnb-4bit ocupa aproximadamente 5-6 GB; con el adaptador y overhead de inferencia se estima un uso de 6-8 GB en bfloat16/4-bit, aunque no se proporciona una cifra oficial.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para el base cuantizado; A100/H100 para mayor throughput.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas (por ejemplo RTX 3060 Ti, RTX 4060, RTX 4090) usando el base en 4 bits.
- Opciones de despliegue: transformers + peft (segun el ejemplo de la model card); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-ALFWorld-SubTaskPlanner-LoRA | 8B + LoRA r=16 | no disponible | Planificacion ALFWorld | llama3.1 | Hugging Face |
| Llama 3.1 8B Instruct (base) | 8B | no disponible | Generacion general | llama3.1 | Hugging Face |
| Otros adaptadores del mismo autor (2 restantes del conjunto de tres) | 8B + LoRA | no disponible | Planificacion ALFWorld | llama3.1 | Hugging Face (segun model card) |

No se dispone de datos de rendimiento de los otros dos adaptadores del conjunto ni de modelos comparables especificos de planificacion ALFWorld en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado sobre una porcion pequena de ALFRED para un entorno domestico simulado; no esta pensado para robots reales ni otros dominios tal cual.
- Solo se vieron entradas en ingles durante el entrenamiento (la instruccion esta en chino).
- No recibe el estado de la habitacion: adivina nombres de objetos, receptaculos y numeros de instancia, lo que limita la precision exacta (38,6% y 35,9% en coincidencia exacta).
- El prompt debe coincidir caracter por caracter con la plantilla de entrenamiento (indentacion de 8 espacios, terminacion con 7 espacios); cualquier desviacion degrada el resultado.
- Riesgo de alucinacion de objetos o receptaculos no presentes en el entorno.
- La licencia Llama 3.1 Community License impone restricciones de uso comercial y obliga a cumplir la Acceptable Use Policy.
- No se documentan sesgos especificos, pero hereda los del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/yu-ken0207/Llama-3.1-8B-ALFWorld-SubTaskPlanner-LoRA
- Dataset: https://huggingface.co/datasets/yu-ken0207/output_high_descs_with_policy_commands
- Codigo de entrenamiento y evaluacion: https://github.com/yu-ken0207/LlamaLoRAFinetuner
- Modelo base: https://huggingface.co/unsloth/Meta-Llama-3.1-8B-Instruct-bnb-4bit
- Licencia Llama 3.1: LICENSE (en el repositorio)
- Acceptable Use Policy: USE_POLICY.md (en el repositorio)
