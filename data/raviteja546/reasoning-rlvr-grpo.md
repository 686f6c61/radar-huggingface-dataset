# Raviteja546/reasoning-rlvr-grpo

## Resumen

reasoning-rlvr-grpo es un checkpoint de investigación publicado por el usuario Raviteja546 dentro del estudio reasoning-rlvr, orientado a mejorar el razonamiento matemático de un modelo pequeño mediante aprendizaje por refuerzo con recompensas verificables (RLVR). Se construye a partir de un fine-tune supervisado previo (reasoning-rlvr-rft) sobre una base de la familia Qwen3, con 1.720.574.976 parámetros totales en formato safetensors, y aplica GRPO (Group Relative Policy Optimization) con una recompensa binaria que exige formato correcto y respuesta correcta.

El modelo no es un lanzamiento de producción, sino un artefacto reproducible de un experimento académico: el autor documenta con detalle la configuración de entrenamiento (32 prompts por paso, 8 muestras por prompt, 200 pasos, 3,13 horas de GPU en una H100 80GB), los conjuntos de evaluación y los intervalos de confianza bootstrap. Su relevancia radica en que cuantifica con rigor cuánto aporta GRPO sobre el checkpoint de partida en tareas de matemáticas (GSM8K, MATH-500, Countdown, AIME 2024) y en que identifica explícitamente que la mejora observada es fundamentalmente una ganancia de terminación: la política deja de entrar en bucles y responde.

La ventana de contexto en evaluación es de 4.096 tokens, aunque el entrenamiento se hizo con un tope de finalización de 1.536 tokens. La licencia es Apache 2.0. El modelo está pensado para investigadores que quieran reproducir o extender estudios de RLVR, no para despliegues comerciales sin una evaluación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3, según tags del repo) |
| Parametros totales | 1.720.574.976 (dato real de safetensors) |
| Parametros activos | no disponible (no es MoE según los datos disponibles) |
| Longitud de contexto | 4.096 tokens en evaluación; 1.536 tokens de tope de finalización en entrenamiento |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en bf16) |
| Idiomas soportados | no disponible (la model card no los declara; los datasets son de matemáticas en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | Raviteja546/reasoning-rlvr-rft (fine-tune completo de una base Qwen3 de 1,7B) |
| Tamaño del repositorio | 34,4 GB |
| Entrenamiento | GRPO con TRL GRPOTrainer y vLLM colocado, bf16, flash_attention_2 |
| Datasets de entrenamiento | openai/gsm8k, EleutherAI/hendrycks_math |
| Precisión de entrenamiento | bf16 |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de la familia Qwen3 con aproximadamente 1,7 mil millones de parámetros, ajustado mediante un fine-tune completo (no LoRA) sobre el checkpoint reasoning-rlvr-rft. Sobre esa base se aplica GRPO con el `GRPOTrainer` de TRL y vLLM colocado para la generación de muestras. La recompensa es verificable y binaria: vale 1 solo cuando la finalización termina, respeta la plantilla de etiquetas think y answer y la respuesta es correcta; en caso contrario, 0.

La configuración concreta del entrenamiento incluye 32 prompts por paso con 8 muestras cada uno (256 finalizaciones por paso), un tope de 1.536 tokens, temperatura 1,0, 200 pasos, micro-batch de 16 y un paso de optimizador por lote de generación. El optimizador es AdamW (0,9, 0,99) con learning rate 1e-6 constante con warmup de 10 pasos, weight decay 0,0 y grad clip 1,0. La pérdida GRPO usa `scale_rewards=group`, KL beta 0,04, epsilon 0,2 y muestreo dinámico desactivado. Se dibujaron 2.735 de los 4.606 prompts disponibles (468 de gsm8k_train y 2.267 de math_train). La señal de entrenamiento evolucionó de una recompensa de 0,344 a 0,684, con una tasa de finalización del 35 % al 75 % y una longitud media de finalización de 1.406 a 1.201 tokens; el 30 % de los grupos presentaron varianza cero de media. El coste computacional fue de 3,13 horas de GPU en una NVIDIA H100 80GB HBM3, con un pico de memoria de 70,35 GB.

## Capacidades

- Generación de texto y razonamiento matemático paso a paso con la plantilla de etiquetas think y answer.
- Resolución de problemas aritméticos de enunciado (GSM8K) y de competición (MATH-500, AIME 2024).
- Tareas de tipo Countdown (composición de operaciones para alcanzar un objetivo), aunque con rendimiento bajo.
- Formato de respuesta estructurado y extraíble mediante el bloque answer o `\boxed{}`.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso más allá de la cadena de pensamiento interna.
- Capacidades multilingües no documentadas; los datos de entrenamiento y evaluación son en inglés.
- No se documentan capacidades de visión ni audio.

## Casos de uso

- Investigación en RLVR: el checkpoint sirve como referencia reproducible para comparar GRPO frente a fine-tune supervisado en un modelo de 1,7B, con intervalos de confianza bootstrap ya calculados por el autor.
- Reproducción de experimentos: el repositorio del estudio (github.com/rrtchaganti/reasoning-rlvr) incluye scripts de datos, evaluación y prompts, lo que permite repetir el pipeline con la misma semilla y configuración.
- Evaluación de robustez numérica: el conjunto gsm8k_perturbed, con números y nombres remuestreados y solución recalculada sin intervención de un LLM, permite medir si la mejora se debe a comprensión o a memorización.
- Estudio de modos de fallo en razonamiento: las tasas de truncamiento y de fallo de extracción documentadas por plantilla facilitan analizar bucles y terminación prematura en modelos pequeños.
- Generación de soluciones matemáticas con formato verificable: útil en entornos de investigación donde se necesite una respuesta extraíble automáticamente mediante el bloque answer o `\boxed{}` para su corrección programática.
- Base para experimentos de destilación o comparación de plantillas: el autor compara tres plantillas (think_tag, few_shot_cot y zero_shot) sobre los mismos problemas, lo que permite estudiar el efecto del formato de prompt en modelos pequeños.

## Benchmarks y rendimiento

Precisión (%) con decodificación greedy, vLLM con batch invariante e intervalos de confianza bootstrap del 95 % sobre problemas:

| Plantilla | GSM8K | GSM8K perturbado | MATH-500 | Countdown | AIME 2024 |
|---|---|---|---|---|---|
| think_tag | 82,3 [80,2; 84,2] | 73,9 [70,7; 77,0] | 63,4 [59,4; 67,6] | 14,0 [11,0; 17,0] | 3,3 [0,0; 10,0] |
| few_shot_cot | 79,3 [77,2; 81,6] | 71,4 [68,3; 74,5] | 57,4 [53,2; 61,6] | - | 0,0 [0,0; 0,0] |
| zero_shot | 84,3 [82,4; 86,3] | 74,7 [71,7; 77,7] | 64,4 [60,4; 68,6] | - | 6,7 [0,0; 16,7] |

Comparación pareada frente al checkpoint de partida (rft), ambos con plantilla think_tag y contexto de 4.096 tokens:

| Evaluación | Pares | RFT | GRPO | Diferencia [IC pareado] | Solo RFT / solo GRPO |
|---|---|---|---|---|---|
| GSM8K | 1319 | 78,2 [76,0; 80,3] | 82,3 [80,1; 84,3] | 4,1 [2,0; 6,1] | 66 / 120 |
| GSM8K perturbado | 830 | 69,0 [65,8; 72,2] | 73,9 [70,8; 76,7] | 4,8 [1,9; 7,6] | 46 / 86 |
| MATH-500 | 500 | 56,4 [52,0; 60,4] | 63,4 [59,0; 67,4] | 7,0 [2,8; 11,0] | 39 / 74 |
| Countdown | 500 | 7,0 [4,8; 9,4] | 14,0 [11,2; 17,2] | 7,0 [3,6; 10,4] | 22 / 57 |
| AIME 2024 | 30 | 0,0 [0,0; 0,0] | 3,3 [0,0; 10,0] | 3,3 [0,0; 10,0] | 0 / 1 |

MATH-500 por nivel de dificultad (GRPO menos RFT):

| Nivel | n | RFT | GRPO | Diferencia [IC pareado] |
|---|---|---|---|---|
| 1 | 43 | 81,4 [69,8; 90,7] | 93,0 [83,7; 100,0] | 11,6 [0,0; 23,3] |
| 2 | 90 | 75,6 [66,7; 84,4] | 82,2 [73,3; 90,0] | 6,7 [-2,2; 14,5] |
| 3 | 105 | 59,0 [49,5; 68,6] | 72,4 [63,8; 81,0] | 13,3 [3,8; 22,9] |
| 4 | 128 | 60,2 [51,6; 68,8] | 60,2 [51,6; 68,8] | 0,0 [-8,6; 9,4] |
| 5 | 134 | 29,9 [22,4; 38,1] | 37,3 [29,1; 45,5] | 7,5 [-0,7; 15,7] |

Tasas de truncamiento y de fallo de extracción (% de finalizaciones de cada conjunto):

| Plantilla | GSM8K | GSM8K perturbado | MATH-500 | Countdown | AIME 2024 |
|---|---|---|---|---|---|
| think_tag | 4,6 / 0,0 | 6,3 / 0,0 | 20,8 / 15,8 | 72,6 / 72,4 | 56,7 / 0,0 |
| few_shot_cot | 18,0 / 0,0 | 19,6 / 0,0 | 22,2 / 5,6 | - | 50,0 / 3,3 |
| zero_shot | 16,0 / 0,0 | 15,3 / 0,0 | 65,0 / 7,4 | - | 50,0 / 0,0 |

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 3,5 GB solo para pesos (1,72B parámetros a 2 bytes), más overhead de activaciones y caché KV; con contexto de 4.096 tokens el consumo total se sitúa típicamente entre 5 y 8 GB según el backend.
- GPU recomendadas para entrenamiento o evaluación a gran escala: NVIDIA H100 80GB HBM3 (el autor usó una sola unidad con un pico de 70,35 GB durante el entrenamiento GRPO).
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más (RTX 3060 12GB, RTX 4060 Ti 16GB, RTX 4070, RTX 4080, RTX 4090) usando cuantización o bf16 con contexto moderado.
- Opciones de despliegue: vLLM (usado por el autor para evaluación con batch invariante), llama.cpp y Ollama para cuantizaciones GGUF (no publicadas en el repo, requerirían conversión), TGI como alternativa.
- Latencia y throughput: no disponibles de forma sistemática; el autor reporta 3,13 horas de GPU para 200 pasos de entrenamiento con 256 finalizaciones por paso en H100, lo que da una referencia aproximada del coste de generación, pero no se publican métricas de inferencia en producción.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GSM8K | MATH-500 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| reasoning-rlvr-grpo (este) | 1,72B | 4.096 en evaluación | 82,3 | 63,4 | Apache 2.0 | Hugging Face, 12 descargas |
| reasoning-rlvr-rft (checkpoint de partida) | 1,72B | 4.096 en evaluación | 78,2 | 56,4 | Apache 2.0 | Hugging Face |
| Qwen3 base de 1,7B | no disponible en la información proporcionada | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de los modelos base Qwen3 en la información proporcionada, por lo que la comparación con alternativas comerciales o de otros autores queda limitada al par RFT/GRPO del propio estudio.

## Limitaciones y advertencias

- La mejora sobre el checkpoint de partida es fundamentalmente una ganancia de terminación: entre los problemas que ambos checkpoints terminan, la diferencia de precisión pareada queda dentro de su intervalo de confianza.
- Entrenado con un tope de finalización de 1.536 tokens y evaluado a 4.096; las finalizaciones que no caben en la ventana se truncan (4,6 % en GSM8K, 20,8 % en MATH-500, 72,6 % en Countdown, 56,7 % en AIME 2024 con la plantilla think_tag).
- Las respuestas se corrigen con math-verify sobre el bloque answer, con respaldo en el último `\boxed{}`, una frase final o el último número en conjuntos numéricos; lo que ninguna regla extrae se puntúa como incorrecto.
- El 30 % de los grupos presentaron varianza cero durante el entrenamiento, lo que reduce la señal efectiva de GRPO en esos pasos.
- El rendimiento en tareas fuera del dominio matemático (Countdown, AIME 2024) es bajo y los intervalos de confianza son amplios, especialmente con 30 problemas en AIME.
- No se documentan sesgos conocidos, pero al estar entrenado solo con GSM8K y MATH en inglés, el comportamiento en otros idiomas y dominios no está caracterizado.
- Licencia Apache 2.0 permite uso comercial, pero el modelo es un artefacto de investigación sin evaluación de seguridad ni de alineación más allá del formato matemático; no se recomienda su despliegue en producción sin validación adicional.
- Solo se publican pesos safetensors; no hay cuantizaciones GGUF oficiales en el repositorio, por lo que el despliegue en llama.cpp u Ollama requiere conversión propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Raviteja546/reasoning-rlvr-grpo
- Checkpoint de partida (RFT): https://huggingface.co/Raviteja546/reasoning-rlvr-rft
- Repositorio del estudio: https://github.com/rrtchaganti/reasoning-rlvr
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset Hendrycks MATH: https://huggingface.co/datasets/EleutherAI/hendrycks_math
