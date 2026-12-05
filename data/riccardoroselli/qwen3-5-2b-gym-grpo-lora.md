# riccardoroselli/qwen3.5-2b-gym-grpo-lora

## Resumen

`riccardoroselli/qwen3.5-2b-gym-grpo-lora` es un adaptador LoRA sobre el modelo base Qwen/Qwen3.5-2B, desarrollado por riccardoroselli, que convierte peticiones de entrenamiento de gimnasio en inglés a JSON estructurado. El adaptador incorpora todo el entrenamiento realizado sobre el modelo base: primero un ajuste supervisado (SFT) y después un entrenamiento con GRPO (Group Relative Policy Optimization), una técnica de aprendizaje por refuerzo. El resultado es un modelo especializado de 2.000 millones de parámetros que genera objetos JSON con nombres de ejercicios extraídos de un catálogo concreto.

El modelo resuelve un problema muy acotado: dada una petición como "chest workout, medium difficulty, free weights, 4 exercises", devuelve una estructura `{"workout": [{"name", "sets", "reps"}, ...]}` o un objeto `{"error": "..."}` cuando no hay suficientes ejercicios que encajen. Es relevante como ejemplo práctico de pipeline SFT + GRPO aplicado a una tarea de generación estructurada con verificación automática, y porque demuestra cómo un modelo pequeño (2B) puede alcanzar una precisión alta en un dominio restringido cuando se le entrena con recompensas bien definidas.

El adaptador tiene 44 MB, usa rango LoRA 16 y alpha 16 sobre las proyecciones q/k/v/o/gate/up/down, y se aplica directamente sobre Qwen/Qwen3.5-2B, no sobre el modelo SFT intermedio. La licencia es Apache-2.0, la misma del modelo base. El autor advierte que no ha probado la carga del adaptador con PEFT ni con mlx-lm: todas las evaluaciones se hicieron con el modelo fusionado o con sus ficheros GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador PEFT) sobre transformer Qwen/Qwen3.5-2B |
| Parametros totales | 2B (modelo base); adaptador LoRA de 44 MB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | adaptador en safetensors (bf16); versiones GGUF del modelo fusionado (Q8_0 evaluada) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); GGUF disponible en repo separado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-2B, un transformer decoder-only de 2.000 millones de parámetros. La configuración LoRA usa r=16, alpha=16, dropout 0, sobre las proyecciones q/k/v/o/gate/up/down. El entrenamiento consta de dos fases: primero un ajuste supervisado (SFT) sobre pares petición-JSON, y después un entrenamiento con GRPO en el que la recompensa proviene de un verificador del proyecto (`src/verifier.py`) que comprueba que los nombres de ejercicios estén en el catálogo, que no haya duplicados, que el JSON tenga la forma correcta y que las peticiones imposibles se rechacen con un error. El adaptador resultante contiene el cambio acumulado de ambas fases, por lo que debe aplicarse sobre el modelo base y no sobre el modelo SFT.

El autor documenta que el entrenamiento usó las librerías Unsloth y TRL. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo DPO u otras fases adicionales. La innovación técnica principal es el uso de GRPO con una función de recompensa verificable y multi-criterio, que empuja al modelo hacia salidas válidas estructuralmente y con nombres de ejercicios reales del catálogo.

## Capacidades

- Generación de JSON estructurado a partir de peticiones de entrenamiento en inglés.
- Selección de nombres de ejercicios de un catálogo externo (hasaneyldrm/exercises-dataset).
- Detección de peticiones imposibles y emisión de un objeto `{"error": "..."}` (aunque solo acierta en 6 de 16 casos).
- Generación de rutinas con nombre de ejercicio, series y repeticiones.
- Modo thinking desactivado en todas las evaluaciones (el autor indica "thinking off").
- No se documentan capacidades de tool calling, agentes, visión, audio ni multilingüismo más allá del inglés.
- Tarea única: no es un modelo de propósito general, sino un especialista en conversión petición-JSON para fitness.

## Casos de uso

- Backend de una app de fitness: el modelo recibe la petición del usuario en lenguaje natural y devuelve JSON listo para renderizar en la interfaz, con nombres de ejercicios validados contra el catálogo.
- Generación automática de rutinas personalizadas: integrado en un pipeline que recibe parámetros (grupo muscular, dificultad, equipamiento, número de ejercicios) y produce la estructura de la sesión.
- Envoltorio tipo GymLeader: el modelo se combina con un parser de peticiones, un guard que responde a peticiones imposibles y un verificador con reintentos (hasta 3) para elevar la precisión del 0,55 al 0,82 en all_correct.
- Prototipado rápido de asistentes de dominio: sirve como ejemplo de cómo un modelo de 2B con SFT + GRPO puede sustituir a un modelo grande en una tarea estructurada y acotada.
- Generación de datos sintéticos de entrenamiento: las salidas JSON pueden usarse para aumentar datasets de fitness, siempre que se filtren con el verificador.
- Despliegue en local o en dispositivos con recursos limitados: la versión GGUF Q8_0 corre con llama.cpp en Metal (probado en Apple M4), lo que permite ejecución en portátiles sin GPU dedicada.
- Evaluación de técnicas de RL: útil como caso de estudio reproducible de GRPO con recompensa verificable para investigadores.

## Benchmarks y rendimiento

Resultados sobre 300 peticiones de test (combinaciones y formulaciones no vistas en entrenamiento, 16 imposibles), decodificación greedy, thinking off, evaluadas con el verificador del proyecto:

| Modelo | Nombres en catálogo | Sin duplicados | Imposibles rechazadas | all_correct | reward |
|---|---|---|---|---|---|
| Qwen3.5-2B zero-shot | – | – | 0/16 | 0,00 | 0,000 |
| Qwen3.5-2B con 3 ejemplos en prompt | 0,161 | 0,943 | 0/16 | 0,00 | 0,415 |
| SFT (gym-sft) | 0,750 | 0,405 | 4/16 | 0,24 | 0,785 |
| SFT + GRPO (este adaptador fusionado, MLX bf16) | 0,948 | 0,663 | 6/16 | 0,55 | 0,915 |
| GGUF Q8_0 (llama.cpp) | 0,955 | 0,660 | 6/16 | 0,55 | 0,918 |
| Sistema GymLeader (Q8_0 + parser + guard + verifier con reintentos) | no disponible | no disponible | 16/16 | 0,82 | 0,985 |

El autor aclara que el valor 0,943 en "sin duplicados" del modelo con 3 ejemplos en prompt es alto solo porque pocos de sus nombres son reales del catálogo. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para el modelo fusionado en bf16: en torno a 4-5 GB para 2B parámetros; en Q8_0 aproximadamente 2,5-3 GB; en Q4 alrededor de 1,5 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: cualquier GPU con 6 GB o más de VRAM para bf16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes. Cabe en GPUs de consumo.
- El autor probó la versión GGUF Q8_0 con llama.cpp b12360 en Metal sobre Apple M4, lo que confirma ejecución en hardware de consumo sin GPU dedicada.
- Opciones de despliegue: llama.cpp (probado), Ollama (previa conversión a GGUF), vLLM o TGI con el modelo fusionado. El adaptador PEFT no ha sido probado por el autor con PEFT ni con mlx-lm.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3.5-2b-gym-grpo-lora (este) | 2B | no disponible | Petición fitness a JSON | Apache-2.0 | Hugging Face, GGUF, Docker |
| qwen3.5-2b-gym-sft | 2B | no disponible | Petición fitness a JSON (solo SFT) | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-2B (base) | 2B | no disponible | Propósito general | Apache-2.0 | Hugging Face |
| Modelos generalistas tipo Llama 3.2 3B o Gemma 2 2B | 2-3B | 8K-128K según modelo | Propósito general | licencias variables | Hugging Face |

No se dispone de comparaciones con benchmarks estándar frente a otras alternativas en la información proporcionada. La comparación más directa es contra el modelo SFT del mismo autor, donde la fase GRPO mejora all_correct de 0,24 a 0,55 y reward de 0,785 a 0,915.

## Limitaciones y advertencias

- Solo rechaza correctamente 6 de 16 peticiones imposibles, por lo que puede generar rutinas para solicitudes que no deberían resolverse.
- Alrededor de un tercio de las rutinas repiten algún ejercicio.
- Aproximadamente el 5% de los nombres generados no son nombres exactos del catálogo.
- Solo funciona con peticiones en inglés y para una única tarea (generación de rutinas de gimnasio).
- Evaluado con un único conjunto de test y solo con decodificación greedy.
- Riesgo de alucinación: puede inventar nombres de ejercicios o estructuras JSON ligeramente incorrectas.
- No es consejo médico: el modelo sugiere rutinas, no sustituye a un profesional sanitario.
- El adaptador no ha sido probado por el autor con PEFT ni con mlx-lm; debe aplicarse sobre Qwen/Qwen3.5-2B y no sobre el modelo SFT, o se aplicaría el SFT dos veces.
- Licencia Apache-2.0 permite uso comercial, pero los nombres de ejercicios provienen de hasaneyldrm/exercises-dataset (MIT), cuyos términos deben respetarse.
- El sistema GymLeader mejora mucho las métricas (0,82 all_correct, 16/16 imposibles), pero requiere envolver el modelo con parser, guard y verificador con reintentos; el modelo solo rinde 0,55.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/riccardoroselli/qwen3.5-2b-gym-grpo-lora
- Modelo fusionado: https://huggingface.co/riccardoroselli/qwen3.5-2b-gym-grpo
- Modelo SFT: https://huggingface.co/riccardoroselli/qwen3.5-2b-gym-sft
- Adaptador SFT: https://huggingface.co/riccardoroselli/qwen3.5-2b-gym-sft-lora
- GGUF: https://huggingface.co/riccardoroselli/qwen3.5-2b-gym-grpo-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Código, datos y evaluación: https://github.com/riccardoroselli/SFT-Gym-Workout-Program
- Catálogo de ejercicios: https://github.com/hasaneyldrm/exercises-dataset
- Imagen Docker: ghcr.io/riccardoroselli/gymleader
