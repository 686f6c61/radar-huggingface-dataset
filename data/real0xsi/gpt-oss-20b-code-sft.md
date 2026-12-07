# real0xSI/gpt-oss-20b-code-sft

## Resumen

gpt-oss-20b-code-sft es un ajuste fino supervisado (SFT) del modelo abierto de OpenAI gpt-oss-20b, desarrollado por el usuario real0xSI en el marco de la competición White Circle Halo (pista ft-gpt-oss). El modelo parte de la arquitectura MoE de gpt-oss-20b (20.914.757.184 parámetros totales según los pesos safetensors) y se ha entrenado durante una época sobre 300.000 instrucciones de código derivadas de nvidia/OpenCodeInstruct, con el objetivo de mejorar sustancialmente el rendimiento en generación de código respecto al modelo base.

La relevancia de esta ficha reside en dos aspectos. Por un lado, demuestra que un SFT relativamente barato (1 nodo de 8 H200, 257 pasos) puede producir una mejora enorme en benchmarks de código cuando se evalúa en el formato correcto (chat Harmony) en lugar del formato de completación cruda. Por otro, el autor documenta de forma explícita la metodología de evaluación, la contaminación detectada y sus limitaciones, lo que lo convierte en un caso interesante para quienes trabajan en ajuste fino de modelos abiertos y en evaluación reproducible.

El modelo se distribuye con licencia Apache 2.0, está orientado a inglés y código, y su repo ocupa 41,9 GB en formato safetensors. No se han publicado resultados de capacidades generales más allá de código, y el propio autor advierte que solo se ha medido una semilla (seed 1).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (heredada de openai/gpt-oss-20b) |
| Parametros totales | 20.914.757.184 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrenamiento con max length 8192) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente bf16) |
| Idiomas soportados | en, code |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de openai/gpt-oss-20b, un transformer con mezcla de expertos (MoE). El ajuste fino se realizó con el framework Halo 1.3.0 (whitecircle/halo) mediante el comando `halo launch sft project/configs/sft-gptoss-20b-code.yaml -n 8`, sobre 1 nodo con 8 GPU H200 en paralelo de expertos (EP8). Se entrenó 1 época con learning rate 5e-6 y schedule coseno, longitud máxima de 8192 tokens y packing activado. El entrenamiento constó de 257 pasos, con la pérdida bajando de 2,246 a 0,133.

La plantilla de chat utilizada fue `gpt-oss-multiturn.jinja` con `force_chat_template: true`, entrenando y terminando los turnos del asistente con el token `<|return|>` y con `reset_sinks: true`. El dataset es real0xSI/opencodeinstruct-sft (300.000 filas), construido a partir de nvidia/OpenCodeInstruct, filtrado, deduplicado y decontaminado. El repo incluye el `chat_template.jinja` del modelo base (Harmony), restaurado desde openai/gpt-oss-20b, lo que es clave para reproducir la evaluación en el formato correcto.

## Capacidades

- Generación de código en formato chat (Harmony), incluyendo funciones completas a partir de instrucciones en lenguaje natural.
- Resolución de problemas de programación tipo HumanEval y MBPP, con pass@1 medido de 73,78% y 62,36% respectivamente en formato correcto.
- Generación de texto conversacional multi-turno (pipeline text-generation, tag conversational).
- Entrenado específicamente para seguir instrucciones de código; no se ha medido su capacidad general fuera de código.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas a inglés y código según los tags del modelo.
- Modo thinking: no disponible en la información proporcionada (la model card no lo menciona).

## Casos de uso

- Generación de funciones y módulos en producción: el modelo puede completar funciones a partir de docstrings o instrucciones en inglés, integrándose en asistentes de IDE o pipelines de generación de código, gracias a su entrenamiento específico en formato chat Harmony.
- Resolución de problemas algorítmicos en entornos de evaluación: adecuado para tareas tipo HumanEval/MBPP, con un pass@1 medido de 73,78% y 62,36% respectivamente, lo que lo hace útil como referencia en investigación sobre evaluación de código.
- Asistente conversacional de programación: al estar entrenado en formato multi-turno con la plantilla Harmony, puede mantener diálogos de refactorización o depuración con contexto de hasta 8192 tokens.
- Generación de tests unitarios: a partir de una función o especificación, el modelo puede producir casos de prueba en inglés/código, útil en pipelines de CI/CD que requieran cobertura automatizada.
- Prototipado rápido de scripts: para tareas de scripting en Python u otros lenguajes, el modelo ofrece una alternativa abierta y con licencia Apache 2.0 que puede desplegarse en infraestructura propia.
- Investigación en ajuste fino y evaluación: el modelo sirve como caso de estudio reproducible (receta, comando, dataset y script de evaluación publicados) para estudiar el efecto del formato de evaluación en los resultados de benchmarks de código.

## Benchmarks y rendimiento

Resultados publicados por el autor (pass@1, seed 1, n=5, temperatura 0,2, H200, formato chat Harmony, bigcode-evaluation-harness):

| Benchmark | Baseline (gpt-oss-20b) | Este modelo | Delta |
|---|---|---|---|
| HumanEval (164) | 14,02% | 73,78% | +59,76 pts |
| MBPP (500) | 3,20% | 62,36% | +59,16 pts |

El autor advierte que una primera evaluación en formato de completación cruda daba resultados peores que el baseline, y que la diferencia se debe a un artefacto de formato: el modelo fue entrenado solo en formato chat Harmony. Tras eliminar 11 problemas con solapamiento de misma tarea (1/164 en HumanEval, 10/500 en MBPP), los resultados se mantienen en HumanEval 73,62-74,23% y MBPP 61,59-63,63%. No se han publicado resultados de benchmarks generales (MMLU, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 20.914.757.184 parámetros en bf16 se requieren aproximadamente 42 GB solo para pesos, más overhead de activaciones y KV cache.
- GPU recomendadas: el autor usó 8x H200 para entrenamiento; para inferencia en bf16 se necesitan GPU con 80 GB (A100, H100, H200) o múltiples GPU.
- Cabe en consumer GPU: no en bf16; sería necesario cuantizar (no se han publicado cuantizaciones GGUF/AWQ/GPTQ en el repo).
- Opciones de despliegue: no se especifican en la model card; al ser un modelo gpt-oss con plantilla Harmony, es compatible con los runners habituales de gpt-oss (vLLM, llama.cpp, Ollama, TGI) siempre que se respete la plantilla de chat.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval | MBPP | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| gpt-oss-20b-code-sft | 20,9B | no disponible (entrenado a 8192) | 73,78% | 62,36% | Apache 2.0 | Hugging Face |
| openai/gpt-oss-20b (base) | 20,9B | no disponible | 14,02% | 3,20% | Apache 2.0 | Hugging Face |
| Alternativas de código de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base, ya que la información proporcionada no incluye datos de otros modelos comparables de la misma categoría.

## Limitaciones y advertencias

- Solo se han evaluado benchmarks públicos de código (HumanEval y MBPP); no se ha medido la capacidad general del modelo fuera de código.
- Los resultados se han medido con una única semilla (seed 1); no hay intervalos de confianza publicados más allá de las variaciones tras eliminar contaminación.
- El dataset de entrenamiento es público y preexistente (nvidia/OpenCodeInstruct), filtrado, deduplicado y decontaminado, pero no generado por el autor.
- Contaminación declarada: 0 solapamientos literales entre las 300k filas de entrenamiento y los 664 problemas de evaluación, pero 11/664 con solapamiento de misma tarea (parafraseados), que el autor documenta y cuyo impacto en las conclusiones considera nulo.
- Riesgo de alucinación: no evaluado en la información disponible; como modelo de código, puede generar APIs o funciones inexistentes.
- Idiomas: solo inglés y código; no se ha entrenado para otros idiomas.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en producción.
- El modelo está entrenado exclusivamente en formato chat Harmony; usarlo en formato de completación cruda produce resultados muy degradados, como documenta el propio autor.
- No se han publicado cuantizaciones ni instrucciones de despliegue específicas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/real0xSI/gpt-oss-20b-code-sft
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Dataset de entrenamiento: https://huggingface.co/datasets/real0xSI/opencodeinstruct-sft
- Dataset fuente: https://huggingface.co/datasets/nvidia/OpenCodeInstruct
- Repositorio del framework Halo (rama work): https://github.com/real0xSI/halo/tree/work
- Perfil del autor: https://github.com/real0xSI
- Framework whitecircle/halo: https://huggingface.co/whitecircle/halo
- bigcode-evaluation-harness: https://github.com/bigcode-project/bigcode-evaluation-harness
