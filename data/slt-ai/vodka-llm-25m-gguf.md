# SLT-AI/vodka-llm-25M-GGUF

## Resumen

vodka-llm-25M-GGUF es la version cuantizada en formato GGUF de vodka-llm-25M, un modelo de lenguaje conversacional en ruso desarrollado por SLT-AI. Se trata de un transformer de arquitectura LlamaForCausalLM con 25.259.904 parametros entrenado desde cero integramente en CPU, pensado como experimento de bajo coste computacional para generacion de texto dialogado en ruso.

El modelo deriva de un entrenamiento sobre 2.039.553 dialogos procedentes de siete datasets publicos de Hugging Face, que incluyen conversaciones rusas, chistes, anecdotas y comentarios toxicos. El checkpoint publicado es explicitamente experimental: fue entrenado solo 255 pasos con 8.355.840 tokens, y el autor reconoce que esta infraentrenado y rinde peor que su modelo anterior de 15M parametros.

Su relevancia es fundamentalmente didactica e investigadora: sirve como caso de estudio de entrenamiento de LLM minimos en CPU, de empaquetado GGUF y de evaluacion de perplejidad en modelos de escala extrema. No es un modelo adecuado para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only) |
| Parametros totales | 25.259.904 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (max_position_embeddings) |
| Tipos de cuantizacion | F16, Q4_K_M, Q5_K_M, Q8_0 |
| Idiomas soportados | ruso (ru) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (modelo base) y GGUF (este repo) |

Detalles adicionales de arquitectura: 10 capas, hidden_size 384, intermediate_size 1280, 6 cabezas de atencion y 6 cabezas KV, vocabulario de 12.000 tokens, tie_word_embeddings activado, rms_norm_eps 1e-05 y rope_theta 10000.0.

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Llama clasica con normalizacion RMSNorm, RoPE y embeddings atados (tie_word_embeddings), sin mecanismos MoE ni hibridos. Con 10 capas y 384 dimensiones ocultas, es un transformer de escala muy reducida, entrenado desde cero sin inicializacion a partir de modelos preentrenados.

El corpus de entrenamiento suma 2.039.553 dialogos repartidos en: Den4ikAI/russian_dialogues (1.000.000), Den4ikAI/russian_dialogues_2 (500.000), d0rj/anekdot (200.000), IgorVolochay/russian_jokes (143.148), AlexSham/Toxic_Russian_Comments (100.000), igorktech/anekdots_dialogs (96.385) y kukunechka/russian-everyday-dialogues (20). Se prepararon 104.450.560 tokens de entrenamiento y 2.125.312 tokens de evaluacion retenida, pero el entrenamiento efectivo se detuvo en 255 pasos y 8.355.840 tokens. La funcion de perdida se calculo unicamente sobre las respuestas del asistente y sus tokens de fin, enmascarando las intervenciones del usuario. El checkpoint final en el paso 442 contenia exclusivamente pesos NaN (loss de evaluacion NaN), por lo que se publico el ultimo checkpoint finito, correspondiente al paso 255, con loss de evaluacion de 6,2272. No consta uso de RLHF ni DPO.

## Capacidades

- Generacion de texto conversacional basico en ruso, orientado a turnos de dialogo.
- Soporte de prompts con formato conversacional (biblioteca transformers y formato chat de llama.cpp).
- No dispone de tool calling ni function calling.
- No dispone de capacidades de agente ni razonamiento multi-paso.
- Capacidad multilingue limitada al ruso; no hay soporte documentado de espanol ni ingles.
- Sin modo de razonamiento, vision ni audio.
- Respuestas cortas (en los ejemplos reales del autor, entre 4 y 17 tokens) y frecuentemente incoherentes.

## Casos de uso

- Prototipado de pipelines de texto en ruso a coste cero: el modelo cabe en 20 MB cuantizado y puede servir para validar integraciones con llama.cpp u Ollama antes de pasar a modelos mayores.
- Investigacion sobre entrenamiento en CPU: sirve como referencia reproducible de un LLM de 25M parametros entrenado desde cero, con arquitectura y hiperparametros completamente documentados.
- Docencia sobre formatos GGUF y cuantizacion: el repositorio ofrece F16, Q4_K_M, Q5_K_M y Q8_0 para explicar el impacto de la cuantizacion en tamano y latencia.
- Evaluacion de perplejidad en modelos minimos: los datos de perplejidad publicados (583,97 solo en respuestas del asistente; 920,19 sobre todos los tokens) permiten comparar metodologias de evaluacion en modelos de juguete.
- Pruebas de infraestructura de inferencia: con 199,38 tokens por segundo en CPU de 8 hilos, es util para medir throughput y latencia de frameworks sin consumo de GPU.
- Generacion de respuestas de humor o anecdotas rusas a nivel experimental: el modelo se entreno con datasets de chistes y anecdotas, aunque los ejemplos publicados muestran respuestas sin sentido.

## Benchmarks y rendimiento

El autor publica unicamente perplejidad y velocidad de generacion, sin benchmarks estandar como MMLU, HumanEval o GSM8K.

Perplejidad sobre 300 dialogos de Den4ikAI/russian_dialogues_2 (posible solapamiento con el conjunto de entrenamiento):

| Subconjunto | Tokens | Loss | Perplejidad |
|---|---|---|---|
| Todos los tokens | 27.357 | 6,8246 | 920,19 |
| Solo respuestas del asistente | 12.086 | 6,3698 | 583,97 |

Comparacion con el modelo anterior de 15M del mismo autor:

| Modelo | Perplejidad (asistente) | Perplejidad (todos) | Tokens/s | Tokens de entrenamiento |
|---|---|---|---|---|
| 15M (anterior) | 65,44 | 137,18 | 261,32 | 39.064.064 |
| 25M (este modelo) | 583,97 | 920,19 | 199,38 | 8.355.840 |

Velocidad de generacion: 199,38 tokens por segundo, 145 tokens generados en 0,727 s, con temperature 0.8, top_p 0.9, repetition_penalty 1.1, max_new_tokens 80, seed 42 y batch 1, sobre CPU Intel Xeon de 8 hilos en float32, incluyendo prefill.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no requiere GPU. En F16 el peso ocupa 51,3 MB y cabe en memoria compartida de cualquier CPU; en Q4_K_M son 20,2 MB, en Q5_K_M 21,4 MB y en Q8_0 27,6 MB.
- GPU recomendada: ninguna en particular; el modelo es tan pequeno que cualquier GPU consumer, incluso integrada, lo ejecuta sin cuello de botella, aunque el despliegue previsto por el autor es en CPU.
- Cabe en cualquier GPU consumer y en CPU sin aceleracion dedicada.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el modelo base tambien es cargable con la libreria transformers (AutoModelForCausalLM).
- Throughput medido: 199,38 tokens/s en Intel Xeon de 8 hilos en float32; no hay datos publicados de latencia en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad publicada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vodka-llm-25M (este) | 25,26M | 512 | 583,97 (asistente) | apache-2.0 | HF, GGUF |
| vodka-llm-15M (mismo autor) | 15M | no disponible | 65,44 (asistente) | no disponible | HF |
| Multilingual TinyStories / SmolLM2-135M | 135M | 2.048 (SmolLM2) | no disponible | apache-2.0 (SmolLM2) | HF, GGUF |
| ruGPT-3 Small | ~125M | 2.048 | no disponible | no disponible | HF |

No se dispone de modelos comparables de escala 25M en ruso con benchmarks estandar publicados. Las perplejidades entre modelos no son directamente comparables porque usan tokenizadores distintos, segun advierte el propio autor.

## Limitaciones y advertencias

- Modelo marcadamente infraentrenado: los ejemplos reales del autor muestran respuestas incoherentes (por ejemplo, "не тоже." a "Как дела?").
- Rinde peor que el modelo anterior de 15M del mismo autor, tanto en perplejidad como en throughput.
- El checkpoint de 25M se entreno solo 255 pasos (8.355.840 tokens) frente a los 104.450.560 tokens preparados.
- El checkpoint final del paso 442 contenia pesos NaN; el publicado es el ultimo finito.
- Los datos de entrenamiento incluyen el dataset AlexSham/Toxic_Russian_Comments (100.000 registros), por lo que las respuestas pueden ser toxicas, groseras o insultantes.
- Riesgo alto de alucinacion y de texto sin sentido, esperable en un modelo de 25M parametros.
- Contexto de solo 512 tokens, insuficiente para conversaciones multi-turno largas o documentos.
- Solo apto para ruso; no hay soporte fiable de otros idiomas.
- La evaluacion de perplejidad puede contaminarse por solapamiento con el conjunto de entrenamiento, ya que se usa el split train de Den4ikAI/russian_dialogues_2.
- Licencia apache-2.0: permite uso comercial, pero el autor desaconseja implicitamente el uso en produccion por su calidad experimental.
- Tiene 0 descargas y 1 like en el momento de la consulta, lo que indica escasa validacion por parte de la comunidad.

## Enlaces

- Repositorio GGUF (este modelo): https://huggingface.co/SLT-AI/vodka-llm-25M-GGUF
- Repositorio del modelo base: https://huggingface.co/SLT-AI/vodka-llm-25M
- Datasets de entrenamiento:
  - https://huggingface.co/datasets/Den4ikAI/russian_dialogues
  - https://huggingface.co/datasets/Den4ikAI/russian_dialogues_2
  - https://huggingface.co/datasets/kukunechka/russian-everyday-dialogues
  - https://huggingface.co/datasets/IgorVolochay/russian_jokes
  - https://huggingface.co/datasets/igorktech/anekdots_dialogs
  - https://huggingface.co/datasets/d0rj/anekdot
  - https://huggingface.co/datasets/AlexSham/Toxic_Russian_Comments
