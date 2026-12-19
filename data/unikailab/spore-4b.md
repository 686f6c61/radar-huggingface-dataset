# UnikAILab/Spore-4B

## Resumen

Spore-4B es un modelo de generacion de texto especializado en la produccion de datasets sinteticos en formato JSONL, desarrollado por UnikAILab y ajustado mediante QLoRA sobre `unsloth/Qwen3-4B-Base`. Su proposito no es el dialogo generalista, sino operar como generador de datos: a partir de una instruccion en lenguaje natural (modo A, zero-shot) o de un conjunto de filas semilla (modo B, few-shot), produce registros JSONL nuevos y diversos que respetan un esquema, un idioma y un registro determinados.

El modelo emplea delimitadores propios (`<|spore_prompt|>`, `<|spore_profile|>`, `<|spore_seeds|>`, `<|spore_delta|>`, `<|spore_target|>` y `<|spore_end|>`) y fue entrenado con enmascarado de perdida solo en la completion, es decir, unicamente sobre los tokens posteriores a `<|spore_target|>`. La version publica v1 se entreno sobre un subconjunto estratificado de 5.609 episodios del corpus Spore v2 (24.000 episodios totales), en una sola pasada sobre una Tesla T4.

Su relevancia actual radica en que cubre una tarea poco servida por los modelos base: la clonacion de distribuciones de datos con control de copia literal (anti-copy) y soporte de dominios estructurados como function calling, codigo, matematicas y conversaciones en ingles e hinglish. Se distribuye con pesos fusionados en safetensors, un GGUF Q4_K_M de aproximadamente 2,33 GB y el adaptador QLoRA separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3-4B-Base) |
| Parametros totales | 4B (segun el modelo base declarado; recuento no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de inferencia usa `n_ctx=8192`; el entrenamiento aplico `max_seq_length=3072`) |
| Tipos de cuantizacion | Q4_K_M (GGUF, ~2,33 GB); pesos fusionados en 16 bits; adaptador QLoRA |
| Idiomas soportados | Ingles (en) e hindi/hinglish (hi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (modelo fusionado 16-bit), GGUF (Q4_K_M), adaptador LoRA |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/Qwen3-4B-Base`, un transformer decoder-only de 4.000 millones de parametros, y se ajusta con QLoRA (`r=16`, `lora_alpha=32`, `adamw_8bit`, programacion de LR coseno con `warmup_ratio=0.05`). El enmascarado de perdida es completion-only mediante `train_on_responses_only` aplicado estrictamente despues de `<|spore_target|>\n`, de modo que el modelo aprende a generar la fila JSONL de destino y no a reconstruir el prompt ni el perfil de estilo.

El corpus de entrenamiento, Spore v2, comprende 24.000 episodios de entrenamiento, 1.200 de validacion y 400 de evaluacion retenida sin fuga verificada. La v1 publica uso un subconjunto estratificado de 6.400 episodios de entrenamiento y 160 de validacion, reducido a 5.609 y 137 tras aplicar `max_seq_length=3072`. El entrenamiento se ejecuto durante 1 epoca (351 pasos, batch efectivo 16) en una Tesla T4 de 14,6 GB de VRAM en 5 h 33 min 36 s, con perdida final de 0,6518, perdida de evaluacion de 0,6456 y exactitud de token en evaluacion de 0,8284.

Las fuentes de datos upstream abarcan ocho dominios equilibrados: `allenai/WildChat-1M` (multi_turn_chat), `Abhishekcr448/Hinglish-Everyday-Conversations-1M` y `DSMJ910/hinglish-instruct-10k` (hinglish_chat), `bitext/Bitext-customer-support-llm-chatbot-training-dataset` (customer_support), `EleutherAI/hendrycks_math` (competition_math), `open-r1/OpenR1-Math-220k` (math_reasoning), `openai/gsm8k` (arithmetic_word_problems), `bigcode/commitpack` (code_commits) y `glaiveai/glaive-function-calling` (function_calling). Como evaluacion retenida no vista se emplean `allenai/openbookqa` y `SWE-bench/SWE-bench`.

## Capacidades

- Generacion de datasets JSONL en dos modos: modo A (prompt en lenguaje natural + perfil de estilo, zero-shot) y modo B (clonacion de distribucion few-shot a partir de K filas semilla + perfil empirico + delta de tema ortogonal).
- Control de esquema: respeta las claves de esquema indicadas en el perfil (`schema_keys`) y produce filas con estructura consistente.
- Clonacion de estilo y registro: reproduce el idioma, el tono, la longitud media de caracteres, la proporcion de palabras en minuscula, el numero medio de saltos de linea y las lineas numeradas del perfil.
- Generacion anti-copia: el modo B incorpora un delta de conceptos ortogonales ausentes en las semillas para evitar duplicacion literal, con metricas de jaccard frente a semillas (`seed_jac`) e interna (`intra_jac`).
- Cobertura de dominios estructurados: function calling con esquemas JSON de herramientas, commits de codigo, matematicas de competicion, problemas aritmeticos y conversaciones multi-turno.
- Capacidad multilingue limitada a ingles e hindi/hinglish, con deteccion de script dominante (`dominant_script`) y pista de idioma (`language_hint`).
- Integracion con el envoltorio `spore_infer` de UnikAILab para validacion y reintentos, orientado a fiabilidad de JSON y de esquema.
- No dispone de tool calling nativo, modo thinking, vision ni audio: es un modelo de generacion de texto puro.

## Casos de uso

- Generacion de datasets de function calling: el modelo produce registros con las claves `functions`, `system` y `turns`, preservando esquemas JSON de herramientas validados y llamadas multi-turno, lo que permite alimentar pipelines de entrenamiento de agentes sin anotacion manual.
- Aumento de datos para atencion al cliente: a partir de un puñado de conversaciones reales de soporte (dominio `customer_support`), el modo B clona el registro y el idioma y genera filas nuevas desplazadas hacia temas concretos, ampliando la cobertura sin copiar las semillas.
- Creacion de corpus en hinglish: el modelo esta entrenado con conversaciones cotidianas en hinglish y puede generar filas con ese registro y mezcla de idiomas, util para sistemas de soporte tecnico dirigidos a usuarios indios.
- Datos para ajuste de modelos de codigo: con semillas de `commitpack`, el modelo genera pares de commit y mensaje que respetan el esquema, utiles para entrenar o evaluar modelos de asistencia a revisiones de codigo.
- Generacion de problemas matematicos y aritmeticos: a partir de un perfil de estilo, produce enunciados y soluciones en JSONL para aumentar datasets de razonamiento matematico o de problemas de palabras.
- Evaluacion de la calidad de datos sinteticos: al exponer metricas de similitud (`seed_jac`, `intra_jac`, `prim_sim`), sirve para probar pipelines de filtrado de duplicados y de control de fuga de URLs o imagenes.
- Prototipado rapido de conjuntos de datos estructurados: con el GGUF Q4_K_M y `llama.cpp` se puede generar JSONL en una GPU de consumo, lo que facilita experimentos de investigacion con presupuesto reducido.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible. Lo que si se reporta es una bateria de regresion de cuatro pruebas sobre el GGUF Q4_K_M en Tesla T4:

| Prueba | Resultado | Tiempo | Metricas clave |
|---|---|---|---|
| TEST 1: modo A, matematicas de competicion zero-shot | PASS (2/2 filas, 1 intento) | 8,92 s | `seed_jac=0.0`, `intra_jac=0.0`, `prim_sim=0.176`, `unseen_urls=0`, `img_leaks=0` |
| TEST 2: modo A, function calling zero-shot | PASS (2/2 filas, 1 intento) | 12,41 s | `seed_jac=0.0`, `intra_jac=0.004`, `prim_sim=0.385`, `unseen_urls=0`, `img_leaks=0` |
| TEST 3: modo B, clonacion de dominio no visto (soporte tecnico hinglish informal) | Datos truncados en la informacion proporcionada | No disponible | No disponible |
| TEST 4 | No disponible | No disponible | No disponible |

En entrenamiento se reportan perdida final de 0,6518, perdida de evaluacion de 0,6456 y exactitud de token en evaluacion de 0,8284.

## Requisitos de hardware

- VRAM estimada: el GGUF Q4_K_M (~2,33 GB) requiere aproximadamente 3-4 GB de VRAM para inferencia con contexto moderado; el modelo fusionado en 16 bits (tamano de repo de 10,7 GB) requiere del orden de 8-10 GB de VRAM.
- GPU recomendadas: el propio autor entreno en una Tesla T4 de 14,6 GB, por lo que una T4 es suficiente para la variante cuantizada. Para el modelo en 16 bits son adecuadas A100, H100, L40S o RTX 4090 (24 GB).
- GPU de consumo: el GGUF Q4_K_M cabe en GPUs de gama media con 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 4070). El modelo en 16 bits cabe en RTX 3090/4090 con cuantizacion parcial o en GPUs de 12 GB o mas.
- Opciones de despliegue: `llama.cpp`, Ollama y LM Studio para el GGUF; `transformers`, vLLM y SGLang para el modelo fusionado en safetensors. La model card incluye un ejemplo concreto con `llama_cpp.Llama`, `n_ctx=8192` y `n_gpu_layers=-1`.
- Latencia y throughput: en la bateria de regresion sobre T4, la generacion de 2 filas JSONL en modo A tardo 8,92 s (matematicas) y 12,41 s (function calling). No se reportan cifras de throughput en tokens por segundo.
- Ajustes de decodificacion recomendados: `temperature=0.70`, `top_p=0.92`, `top_k=50`, `repeat_penalty=1.03`, `presence_penalty=0.0`, `frequency_penalty=0.0` y secuencias de parada `["<|spore_end|>", "<|spore_prompt|>", "<|spore_target|>"]`. El autor advierte de que penalizaciones altas de repeticion rompen la sintaxis JSON.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada. A continuacion se compara con alternativas de la misma categoria (modelos base de ~4B y generadores de datos sinteticos) usando solo los datos disponibles:

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Spore-4B (UnikAILab) | 4B | No disponible (ejemplo con `n_ctx=8192`) | Generacion de datasets JSONL en dos modos, en e hi | Apache 2.0 | Hugging Face (safetensors + GGUF + LoRA) |
| Qwen3-4B-Base (unsloth) | 4B | No disponible en la informacion proporcionada | Modelo base generalista de texto | Apache 2.0 | Hugging Face |
| Alternativas de generacion de datos sinteticos de ~4B | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa de rendimiento frente a otros generadores de datos no puede establecerse porque no hay resultados de benchmarks publicados en la informacion disponible.

## Limitaciones y advertencias

- El modelo no es un asistente generalista: su formato de prompt con delimitadores propios es obligatorio y una entrada fuera de ese formato degrada la calidad de salida.
- La version v1 se entreno sobre el 23 % del corpus Spore v2 (5.609 episodios de 24.000), por lo que su cobertura de dominios y de estilos es parcial; el autor recomienda acompanarlo del envoltorio `spore_infer` para validacion y reintentos.
- Riesgo de alucinacion en campos estructurados: puede inventar URLs, marcas o valores de esquema no presentes en las semillas; la evaluacion reporta `unseen_urls=0` en las pruebas publicadas, pero el propio prompt del modo B instruye explicitamente a no inventar URLs de marca, lo que indica que el riesgo existe.
- Sesgos de idioma: solo se declaran ingles e hindi/hinglish; el castellano no esta soportado de forma explicita y su calidad no esta documentada.
- Restricciones de licencia: el modelo es Apache 2.0, pero los datasets upstream (WildChat, Bitext, Hendrycks Math, GSM8K, CommitPack, Glaive, entre otros) tienen sus propias licencias y terminos, que el usuario debe revisar antes de redistribuir datos derivados con fines comerciales.
- Caveat de produccion: las penalizaciones altas de repeticion o frecuencia rompen la sintaxis JSON; hay que usar los valores recomendados y validar la salida con un parser antes de consumirla.
- La informacion sobre contexto maximo efectivo, throughput y resultados de las pruebas 3 y 4 no esta disponible en la model card.
- El recuento de parametros de 4B proviene del modelo base declarado y no ha sido verificado de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/UnikAILab/Spore-4B
- Modelo base: https://huggingface.co/unsloth/Qwen3-4B-Base
- Datasets upstream mencionados:
  - https://huggingface.co/datasets/allenai/WildChat-1M
  - https://huggingface.co/datasets/Abhishekcr448/Hinglish-Everyday-Conversations-1M
  - https://huggingface.co/datasets/DSMJ910/hinglish-instruct-10k
  - https://huggingface.co/datasets/bitext/Bitext-customer-support-llm-chatbot-training-dataset
  - https://huggingface.co/datasets/EleutherAI/hendrycks_math
  - https://huggingface.co/datasets/open-r1/OpenR1-Math-220k
  - https://huggingface.co/datasets/openai/gsm8k
  - https://huggingface.co/datasets/bigcode/commitpack
  - https://huggingface.co/datasets/glaiveai/glaive-function-calling
- Splits de evaluacion retenida:
  - https://huggingface.co/datasets/allenai/openbookqa
  - https://huggingface.co/datasets/SWE-bench/SWE-bench
