# yu-ken0207/Llama-3.1-8B-ALFWorld-TaskDecomposer-LoRA

## Resumen

Llama-3.1-8B-ALFWorld-TaskDecomposer-LoRA es un adaptador LoRA (Low-Rank Adaptation) desarrollado por el usuario yu-ken0207 sobre el modelo base unsloth/Meta-Llama-3.1-8B-Instruct-bnb-4bit. Su proposito es la descomposicion de tareas de robotica domestica: dado un objetivo de alto nivel en ingles (por ejemplo, "Put a clean mug on the desk."), genera la secuencia de pasos que un robot ejecutaria, siguiendo el estilo de las anotaciones humanas del dataset ALFRED (Action Learning From Realistic Environments and Directives).

El modelo forma parte de un conjunto de tres pequenos agentes de planificacion entrenados con datos de ALFRED y ALFWorld, un entorno simulado de tareas del hogar. El adaptador se entreno en enero de 2025 con Unsloth y la libreria PEFT, y su relevancia radica en que demuestra como un ajuste fino muy economico (100 pasos, alrededor de 800 ejemplos vistos) puede transformar radicalmente el comportamiento de un LLM generalista de 8.000 millones de parametros en una tarea estructurada y acotada.

La arquitectura subyacente es la de Llama 3.1 8B Instruct (transformer decoder-only), con una ventana de contexto de 128.000 tokens. El adaptador ocupa aproximadamente 0,1 GB y se distribuye bajo la licencia Llama 3.1 Community License. El modelo esta pensado exclusivamente para entornos simulados y no para robots reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1 8B Instruct) con adaptador LoRA |
| Parametros totales | 8.030 millones (modelo base) + adaptador LoRA (r=16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens (heredada del modelo base) |
| Tipos de cuantizacion | Modelo base en 4 bits (bnb-4bit); el adaptador se aplica sobre esa cuantizacion |
| Idiomas soportados | en, zh (instruccion en chino, entradas en ingles) |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Meta-Llama-3.1-8B-Instruct, un transformer decoder-only denso de 8.000 millones de parametros con atencion por grupos (GQA) y 128.000 tokens de contexto. La configuracion LoRA utiliza rango r=16, alpha=16, dropout 0, aplicada unicamente a las proyecciones q/k/v/o. El entrenamiento consistio en 100 pasos con tamano de lote 2 y acumulacion de gradiente de 4 (aproximadamente 800 ejemplos vistos), tasa de aprendizaje 2e-4, optimizador AdamW de 8 bits y semilla 3407. Se utilizo Unsloth 2024.12, transformers 4.47.1 y torch 2.5.1.

Los datos de entrenamiento provienen del dataset yu-ken0207/output_high_descs_with_high_descs (20.396 ejemplos), extraido del split `json_2.1.1/train` de ALFRED (licencia MIT). La tarea aprendida es la generacion de pasos de alto nivel a partir de una descripcion de tarea, en el estilo de las anotaciones humanas de ALFRED. Cabe destacar una inconsistencia documentada por el autor: la instruccion del prompt indica la direccion inversa (de pasos a tarea), pero los datos de entrenamiento mapean tarea a pasos, por lo que el adaptador hace esto ultimo. No se menciona el uso de RLHF ni DPO.

## Capacidades

- Generacion de planes de tareas de robotica domestica: convierte un objetivo de alto nivel en una lista de pasos secuenciales estilo ALFRED.
- Formato de salida estructurado: produce listas de cadenas de texto (pasos) con una longitud y estructura que imitan las anotaciones humanas.
- Comprension de instrucciones en chino (el prompt de instruccion esta en chino) con entradas de tarea en ingles.
- Generacion de texto autoregresiva con decodificacion greedy.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte explicito de agentes multi-paso mas alla de la descomposicion de tareas.
- No se documenta modo thinking, vision ni audio.

## Casos de uso

- Planificacion de tareas en entornos simulados de robotica domestica: el modelo recibe una instruccion como "Put a clean mug on the desk." y genera la secuencia de pasos que un agente simulado ejecutaria, adecuado porque fue entrenado especificamente con datos de ALFWorld/ALFRED.
- Investigacion en descomposicion de tareas: sirve como componente de planificacion de alto nivel dentro de pipelines de agentes que combinan un planificador con un ejecutor de bajo nivel, gracias a su salida estructurada en pasos.
- Generacion de datos sinteticos de planes: puede producir secuencias de pasos plausibles para aumentar datasets de entrenamiento en tareas de planificacion domestica, dado su ajuste al estilo de las anotaciones ALFRED.
- Evaluacion comparativa de metodos de ajuste fino: al ser un adaptador LoRA pequeno y reproducible, resulta util como referencia para estudiar el efecto de un ajuste fino minimo sobre un LLM generalista.
- Prototipado rapido de asistentes de planificacion: para experimentos academicos donde se necesita un planificador ligero que quepa en una sola GPU consumer, el adaptador anade capacidad especifica sin requerir un modelo mayor.
- Educacion y demostraciones: permite ilustrar en docencia como un LLM de 8B puede especializarse en una tarea concreta mediante PEFT y datos de un dominio acotado.

## Benchmarks y rendimiento

Los unicos datos publicados son la evaluacion antes y despues del ajuste fino, con decodificacion greedy y el mismo prompt de entrenamiento:

| Metrica | valid_unseen (n=821): base → LoRA | valid_seen (n=820): base → LoRA |
|---|---:|---:|
| ROUGE-L F1 (mejor de 3 anotaciones humanas) | 0,207 → 0,528 | 0,211 → 0,552 |
| Mismo numero de pasos que la anotacion | 0,4% → 58,3% | 0,2% → 55,4% |

El autor advierte que la puntuacion baja del modelo base se debe en gran medida a que no responde en el formato esperado, ya que la instruccion en chino no especifica el formato de respuesta. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base en 4 bits ocupa aproximadamente 5-6 GB; con el adaptador LoRA el consumo total ronda los 6-8 GB en bfloat16 para las activaciones.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM; RTX 3060/4060 Ti (8-16 GB), RTX 4090, A100 o H100.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas (por ejemplo, RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090).
- Opciones de despliegue: transformers + PEFT (metodo documentado), llama.cpp u Ollama si se fusiona el adaptador con el modelo base y se convierte a GGUF; vLLM y TGI requeririan fusion previa del adaptador.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-ALFWorld-TaskDecomposer-LoRA | 8B + LoRA r=16 | 128k | Descomposicion de tareas ALFRED | Llama 3.1 Community | Hugging Face |
| Llama-3.1-8B-Instruct (base) | 8B | 128k | Uso general | Llama 3.1 Community | Hugging Face |
| Otros adaptadores ALFWorld/ALFRED del mismo autor | 8B + LoRA | 128k | Planificacion de agentes (2 modelos adicionales no detallados) | Llama 3.1 Community | Hugging Face |

No se dispone de datos de benchmarks comparativos con modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado con una porcion pequena de ALFRED para un entorno simulado; no esta pensado para robots reales ni para otros dominios tal cual.
- Solo se vieron entradas en ingles durante el entrenamiento (la instruccion esta en chino); no se garantiza el rendimiento con entradas en otros idiomas.
- El prompt debe coincidir caracter por caracter con la plantilla de entrenamiento (indentacion de 8 espacios, termina con 7 espacios); pequenas variaciones pueden degradar la salida.
- Inconsistencia documentada entre la instruccion del prompt (pasos a tarea) y el comportamiento real (tarea a pasos).
- Riesgo de alucinacion en pasos no plausibles o fuera del vocabulario de acciones de ALFRED.
- Restricciones de licencia: uso sujeto a la Llama 3.1 Community License y a la Acceptable Use Policy de Meta; revisar condiciones para uso comercial.
- Evaluacion limitada a ROUGE-L y coincidencia del numero de pasos; no hay evaluacion de ejecucion real en el simulador.

## Enlaces

- Hugging Face: https://huggingface.co/yu-ken0207/Llama-3.1-8B-ALFWorld-TaskDecomposer-LoRA
- Modelo base: https://huggingface.co/unsloth/Meta-Llama-3.1-8B-Instruct-bnb-4bit
- Dataset de entrenamiento: https://huggingface.co/datasets/yu-ken0207/output_high_descs_with_high_descs
- Codigo de entrenamiento y evaluacion: https://github.com/yu-ken0207/LlamaLoRAFinetuner
- Evaluacion detallada: https://github.com/yu-ken0207/LlamaLoRAFinetuner#evaluation-before-and-after-fine-tuning
