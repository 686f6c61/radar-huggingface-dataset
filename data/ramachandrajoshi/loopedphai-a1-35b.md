# ramachandrajoshi/LoopedPhai-A1-35B

## Resumen

LoopedPhai-A1-35B es una modificación experimental del modelo Phai-A1-35B-1M-FP8 (a su vez un post-entrenamiento de Qwen3.6-35B-A3B, arquitectura `qwen3_5_moe`), publicada por el desarrollador independiente ramachandrajoshi. La innovación consiste en un adaptador de unos 6,5 millones de parámetros (26 MB) que hace que las capas centrales del modelo se ejecuten T veces por token (por defecto T=3) dentro de vLLM, siguiendo el esquema de "looped transformer" o "recurrent depth" portado del proyecto jasontitus/loopedqwen.

El modelo mantiene intactos los pesos base en FP8 (38 GB) y añade un plugin de vLLM que registra la arquitectura `LoopedQwen3_5MoeForConditionalGeneration`. El autor reporta una mejora de +11 puntos en LiveCodeBench v6 (de 33,5% a 44,5%) en una prueba A/B con thinking activado sobre 2× L40S, aunque reconoce que no ha aislado si la ganancia proviene del bucle o del propio fine-tuning del adaptador.

Es relevante ahora porque explora una vía poco habitual para aumentar la capacidad de razonamiento sin escalar parámetros: reutilizar cómputo sobre las mismas capas mediante recurrencia, con un coste extra de cómputo de aproximadamente 1,6× por token y sin pesos adicionales significativos. El modelo tiene 35.951.822.704 parámetros totales según safetensors y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso (`qwen3_5_moe`) con núcleo recurrente ("looped") y adaptador; incluye torre de visión en la arquitectura conditional generation |
| Parametros totales | 35.951.822.704 |
| Parametros activos | no disponible (el modelo base es Qwen3.6-35B-A3B, pero no se detalla el recuento activo en la información) |
| Longitud de contexto | 131.072 tokens (según el ejemplo de despliegue con `--max-model-len 131072`); el modelo base se denomina "1M" |
| Tipos de cuantizacion | FP8 (pesos base); adaptador en precisión estándar (26 MB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, más plugin y wheel de vLLM (`looped_qwen_moe-0.2.1-py3-none-any.whl`) |

## Arquitectura y entrenamiento

La arquitectura divide el modelo en tres tramos: un "prelude" (capas 0-15), un "core" recurrente (capas 16-27) y una "coda" (capas 28-39). El core se ejecuta una primera vez sin adaptador y luego T-1 veces adicionales con el adaptador activo, que incorpora un mezclador entre pasadas, adaptadores por bloque y LoRA en el router MoE, además de una anclaje desde el prelude. De las 40 capas, 12 se ejecutan dos veces más y 3 de las 10 capas de atención completa repiten su KV cache, lo que supone aproximadamente 1,6× de cómputo y de KV cache extra por token. Los pesos base se comparten por referencia, por lo que el coste en pesos adicionales es de 0 GB más 26 MB del adaptador.

El adaptador se entrenó durante una época (401 pasos × 4 ejemplos) con profundidad T muestreada de {2, 3, 4} por ejemplo. La pérdida combina entropía cruzada con un anclaje KL top-K al modelo base (λ = 0,05). Solo se entrenó el adaptador, con la base congelada, en una única RTX 5060 Ti de 16 GB con expertos FP8 transmitidos desde RAM de CPU, en unas 11 horas. El conjunto de datos tiene 1.603 ejemplos: 600 de código Python verificado por ejecución (self-oss-instruct-sc2), 300 de trazas de razonamiento de código de Nemotron, 300 de instrucciones de tulu-3, 150 de STEM de Nemotron, 150 de GSM8K verificados por profesor y 103 verificados por profesor (KodCode, RLVR-IFeval, UltraChat).

## Capacidades

- Generación de texto y conversación multi-turno.
- Razonamiento con modo thinking (el autor reporta que la mayor parte de la mejora en LiveCodeBench proviene de thinking que finaliza dentro del presupuesto de 32k tokens).
- Generación de código, con evaluación en HumanEval y KodCode.
- Matemáticas (GSM8K incluido en el entrenamiento para retención).
- Seguimiento de instrucciones con restricciones verificables.
- Soporte de tool calling y function calling (parsers `qwen3_coder` y `--enable-auto-tool-choice` en vLLM).
- Capacidades de visión por herencia del modelo base (la arquitectura conditional generation mantiene la torre de visión; existe un pequeño conjunto visual de evaluación).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Profundidad de bucle configurable (T=1 equivale al modelo base; T=2-4 es el rango entrenado; T=4 permite más "thinking" por token).

## Casos de uso

- Generación de código en producción: el modelo puede integrarse en pipelines de CI/CD con tool calling y ejecución de tests en sandbox, aprovechando la mejora reportada en LiveCodeBench v6 para tareas de resolución de problemas algorítmicos.
- Razonamiento de varios pasos con presupuesto de tokens: el modo thinking con T=3 permite que el modelo complete razonamientos dentro de 32k tokens, útil en agentes que necesitan planificar antes de actuar.
- Atención al cliente automatizada: la ventana de 131k tokens permite gestionar conversaciones multi-turno con contexto largo, aunque la falta de datos multilingües limita su uso fuera del inglés.
- Asistentes de código en IDE: el soporte de tool calling y los parsers de Qwen en vLLM facilitan la integración en entornos de desarrollo con function calling.
- Investigación en arquitecturas recurrentes: sirve como banco de pruebas para estudiar si el bucle aporta ganancias frente al fine-tuning convencional, dado que el autor publica el entrenador, los scripts de evaluación y el control sin bucle.
- Evaluación comparativa de adaptadores: el adaptador puede intercambiarse en caliente sin reiniciar vLLM, lo que permite comparar T=1, T=3 y T=4 sobre el mismo despliegue para medir latencia y calidad.
- Procesamiento de documentos con visión: la torre de visión heredada permite tareas multimodales, aunque el autor advierte que el conjunto visual de evaluación está dentro del ruido.

## Benchmarks y rendimiento

Datos publicados por el autor (evaluación local, decodificación greedy, thinking off salvo donde se indique):

| Benchmark | T=1 (base) | T=3 (looped) |
|---|---|---|
| LiveCodeBench v6 (thinking on) | 33,5% | 44,5% (IC 95% +6,5 a +16) |
| HumanEval (20) | 20/20 | 19/20 |
| KodCode held-out (10) | 7 | (dato truncado en la información) |
| Pérdida held-out (37 ejemplos, paso 401) | 0,680 | 0,580 |

Evolución de la pérdida held-out durante el entrenamiento:

| Paso | T=1 | T=2 | T=3 |
|---|---|---|---|
| 0 | 0,680 | 0,680 | 0,680 |
| 100 | 0,680 | 0,619 | 0,616 |
| 200 | 0,680 | 0,600 | 0,597 |
| 401 | 0,680 | 0,582 | 0,580 |

El autor advierte que KodCode y el conjunto visual apuntan en la misma dirección pero están dentro del ruido, y que no hay afirmación de igualar a Qwen3.8-27B.

## Requisitos de hardware

- VRAM: los pesos FP8 ocupan 38 GB y deben caber en GPU cuando T>1 (`--cpu-offload-gb` no está soportado en ese caso). El adaptador añade solo 26 MB.
- GPU recomendadas: el autor valida el despliegue en 2× L40S con tensor parallelism 2; también cabría en A100 80 GB o H100 80 GB en una sola GPU, aunque no se confirma en la información.
- GPU de consumo: no cabe en GPU de consumo para inferencia completa en FP8; el entrenamiento del adaptador sí se realizó en una RTX 5060 Ti de 16 GB con expertos transmitidos desde CPU.
- Opciones de despliegue: vLLM >= 0.34.0 con el plugin `looped_qwen_moe-0.2.1`; no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma numérica; el coste extra es de aproximadamente 1,6× de cómputo y 1,6× de KV cache por token a T=3. Se soportan continuous batching, prefix caching, CUDA graphs, torch.compile y tensor parallel.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| LoopedPhai-A1-35B | 35,9B | 131k | Apache 2.0 | MoE con núcleo recurrente y adaptador de 6,5M |
| Phai-A1-35B-1M-FP8 (base) | 35,9B | 1M (según nombre) | Apache 2.0 | Sin bucle; T=1 equivale a este modelo |
| Qwen3.6-35B-A3B | 35B (A3B activos) | no disponible | no disponible | Arquitectura original sobre la que se construye |
| jasontitus/loopedqwen | 27B (denso) | no disponible | no disponible | Diseño original del bucle, adaptado aquí a MoE |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El adaptador se entrenó y evaluó solo sobre Phai-A1-35B-1M-FP8; carga en otros fine-tunes de Qwen3.6-35B-A3B pero no está probado y puede perjudicar el rendimiento. El autor recomienda medir antes de usarlo.
- No se ha aislado si la mejora proviene del bucle o del fine-tuning: existe un adaptador de control sin bucle entrenado cuya evaluación está pendiente.
- No hay afirmación de igualar a Qwen3.8-27B.
- El conjunto de evaluación es pequeño (20 HumanEval, 10 KodCode, 37 held-out), por lo que las conclusiones tienen intervalos de confianza amplios.
- La mejora en LiveCodeBench depende de thinking que finalice dentro de 32k tokens; razonamientos más largos pueden no beneficiarse.
- `--cpu-offload-gb` no está soportado con T>1, lo que limita despliegues con poca VRAM.
- Idiomas soportados no disponibles; el conjunto de entrenamiento es mayoritariamente en inglés.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y los datasets de entrenamiento tienen sus propias licencias (ODC-BY, CC-BY-4.0, MIT) que conviene revisar.

## Enlaces

- Hugging Face: https://huggingface.co/ramachandrajoshi/LoopedPhai-A1-35B
- Modelo base: https://huggingface.co/ramachandrajoshi/Phai-A1-35B-1M-FP8
- Repositorio del diseño original: https://github.com/jasontitus/loopedqwen
- Wheel del plugin: https://huggingface.co/ramachandrajoshi/LoopedPhai-A1-35B/resolve/main/dist/looped_qwen_moe-0.2.1-py3-none-any.whl
- Argumentos de entrenamiento: `adapter/train_args.json` (en el repositorio)
- Log de entrenamiento: `adapter/train_log.jsonl` (en el repositorio)
- Script de evaluación: `scripts/eval_local.py` (en el repositorio)
