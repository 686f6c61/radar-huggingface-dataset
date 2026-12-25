# sirfreeze/Nova-hf-SLM-1.0

## Resumen
Nova-hf-SLM-1.0 es un modelo de lenguaje pequeño (SLM) de tipo decoder-only, desarrollado desde cero por el usuario `sirfreeze`, pensado para ejecutarse íntegramente en la CPU de un portátil sin depender de APIs externas. Con 5,08 millones de parámetros y una arquitectura transformer personalizada compatible con Hugging Face, actúa como backend integrado del denominado LocalSLM Desktop Agent.

Se trata de un modelo experimental de escala muy reducida (vocabulario de 1.024 tokens y contexto de 384 tokens) que prioriza la ligereza y la portabilidad sobre el rendimiento general. Su interés reside en que es un ejemplo autocontenido de pipeline completo —tokenizer, entrenamiento SFT y código de modelo con `custom_code`— reproducible en local.

El modelo se publicó en diciembre de 2026 con licencia MIT y se ha actualizado a una versión v2 que corrige errores críticos de tokenizer y de código, además de volver a entrenar los pesos. No dispone de datos de benchmarks públicos en el model-index.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (custom, HF-compatible) |
| Parámetros totales | 5.082.368 (embeddings atados contados una vez) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 384 tokens (block size) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
Nova es un transformer decoder-only con 6 capas, dimensión oculta 256, 4 cabezas de atención de dimensión 64, normalización RMSNorm (epsilon 1e-6), RoPE con theta 10.000, activación SwiGLU y embeddings atados. El vocabulario es de 1.024 tokens con BPE a nivel de bytes. Incluye soporte de caché de atención y máscaras de atención/posición.

El entrenamiento consta de una fase de preentrenamiento sobre un corpus semilla técnico (incidentes, explicaciones de conceptos, pares Q&A) y una posterior fine-tuning supervisada en diciembre de 2026 con ~1.300 pares generados de instrucción/respuesta, 1.100 pasos, batch 16, AdamW y LR coseno con pico 6e-4, con pérdida solo sobre tokens del asistente. El formato de prompt requerido es `<|user|>{prompt}<|assistant|>\n{response}<|eos|>`. La evaluación interna del autor (171 prompts con formulaciones no vistas en entrenamiento) reporta un 91,2% en v2 frente al 6,9% de v1, si bien el propio autor advierte que el número es optimista.

## Capacidades
- Generación de texto en inglés de dominio técnico muy acotado.
- Respuestas de Q&A sobre conceptos y de explicación de conceptos dentro del corpus de entrenamiento.
- Seguimiento del formato de chat `<|user|>` / `<|assistant|>` / `<|eos|>`.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (el agente que lo respalda lo gestiona externamente).
- Capacidades multilingües: solo inglés.
- Token especial `<|memory|>` (ID 1023) definido en el tokenizer, sin uso documentado.
- Capacidades de visión, audio o thinking mode: no disponibles.

## Casos de uso
- Pruebas y experimentación local en CPU: ejecutar generación en un portátil sin GPU ni API permite arrancar prototipos de interfaces conversacionales en minutos, con un repo de 0,1 GB.
- Base para fine-tuning educativo: al ser un transformer pequeño con codebase propio (`training/train_sft.py`, `build_data.py`, `build_tokenizer.py`), sirve para aprender el flujo completo de entrenamiento de un LLM desde cero.
- Backend de un agente de escritorio local: integrado en LocalSLM Desktop Agent para demos de asistentes sin conexión, con el aviso de que los nombres de fichero y comandos deben parsearse en código y no del modelo.
- Evaluación de infraestructura de inferencia: modelo mínimo para validar integraciones con `transformers` (con `trust_remote_code=True`) y probar pipelines de despliegue antes de escalar.
- Docencia de tokenizers BPE a nivel de bytes: el vocabulario de 1.024 tokens y el tokenizer reconstruido en v2 permiten inspeccionar el proceso de tokenización paso a paso.
- Pruebas unitarias de código de modelo personalizado: `modeling_nova.py` implementa `NovaConfig`, `GenerationMixin`, máscaras y caché, útil como referencia de un `custom_code` compatible con Hugging Face.

## Benchmarks y rendimiento
El model-index del autor declara el nombre "Nova" con `results: []`, es decir, sin resultados publicados. La única métrica declarada en la model card es la evaluación interna del autor (`training/eval_nova.py`), con decodificación greedy sobre 171 prompts con formulaciones no vistas en entrenamiento:

| Evaluación | v1 | v2 |
|---|---|---|
| Tasa de acierto (prompts no vistos) | 6,9% (conjunto anterior de 125 prompts) | 91,2% (conjunto de 171 prompts) |

El autor advierte explícitamente que las plantillas de entrenamiento se ajustaron tras observar los fallos de evaluación, por lo que la cifra de v2 debe considerarse optimista. No hay resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estándar.

## Requisitos de hardware
- VRAM estimada para inferencia: inferior a 0,1 GB en float32 (5,08 M de parámetros ≈ 20 MB de pesos), lo que permite inferencia en CPU sin GPU.
- GPU recomendadas: ninguna; el modelo está diseñado para CPU y no requiere aceleración.
- Cabe en cualquier GPU de consumo e incluso en dispositivos sin GPU; el repo pesa 0,1 GB.
- Opciones de despliegue: `transformers` (`AutoModelForCausalLM` y `AutoTokenizer` con `trust_remote_code=True`); no hay datos sobre soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.
- Compatibilidad probada: solo `transformers` 5.27.1 (el código apunta a >=4.50).

## Comparativa con modelos similares
No hay datos de benchmarks que permitan una comparativa de rendimiento con alternativas. Se comparan únicamente características estructurales de referencia:

| Modelo | Parámetros | Contexto | Licencia | Idiomas |
|---|---|---|---|---|
| Nova-hf-SLM-1.0 (sirfreeze) | 5,08 M | 384 | MIT | inglés |
| SmolLM-135M (Hugging Face) | 135 M | 2.048 | Apache 2.0 | inglés (multi en variantes) |
| TinyStories-1M | ~1 M | 256 | MIT (variantes) | inglés |
| Qwen2.5-0.5B | 494 M | 32.768 | Apache 2.0 | multilingüe |

Los datos de SmolLM-135M, TinyStories-1M y Qwen2.5-0.5B proceden de conocimiento general; no se han extraído de la información proporcionada en esta búsqueda y sus cifras deben verificarse en sus respectivas fichas.

## Limitaciones y advertencias
- Tamaño experimental: el autor indica que es un modelo de 4,8 M de parámetros "no apto para producción", limitado a pruebas, fine-tuning y experimentación local.
- El propio aviso del autor señala que la calidad de salida es limitada; riesgo de alucinación elevado fuera del dominio de entrenamiento.
- No copia de forma fiable argumentos que no vio en entrenamiento (por ejemplo, nombres de fichero nuevos); los parámetros deben validarse en el código del agente.
- `service_hosts` y la respuesta de lanzamiento de aplicaciones en `training/facts.json` son marcadores de posición: deben editarse y reentrenarse antes de usarse.
- Formulaciones poco frecuentes pueden enrutarse a la categoría equivocada (por ejemplo, "Please describe X").
- Contexto limitado a 384 tokens y vocabulario de 1.024 tokens: inadecuado para tareas de contexto largo.
- Lenguaje natural solo en inglés; sesgos concretos no documentados en la información disponible.
- Licencia MIT, sin restricciones de uso comercial explícitas, aunque el autor desaconseja producción.
- Comportamiento verificado solo en `transformers` 5.27.1.

## Enlaces
- Hugging Face: https://huggingface.co/sirfreeze/Nova-hf-SLM-1.0
