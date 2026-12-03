# ramachandrajoshi/LoopedPhai-A1-35B

## Resumen

LoopedPhai-A1-35B es un experimento de investigación publicado por el usuario independiente ramachandrajoshi que combina un modelo base de gran tamaño con una arquitectura de transformer con bucles (looped transformer). El punto de partida es Phai-A1-35B-1M-FP8, un post-entrenamiento de Qwen3.6-35B-A3B con arquitectura MoE dispersa (qwen3_5_moe) y pesos en FP8, que a su vez se apoya en la familia Qwen3.5. Sobre ese modelo se añade un adaptador de apenas 6,5 millones de parámetros (26 MB) que hace que las capas centrales del transformer se ejecuten varias veces por token (por defecto T = 3), manteniendo congelados los pesos originales.

La propuesta es portar la idea de recurrent-depth de jasontitus/loopedqwen (originalmente sobre un Qwen3.8-27B denso) a un modelo MoE disperso. El repositorio incluye los pesos base en FP8 sin modificar, un config.json que selecciona la arquitectura con bucles, el adaptador, el plugin de vLLM empaquetado como wheel, el entrenador y los scripts de datos y evaluación. El modelo suma 35.951.822.704 parámetros totales y un repositorio de 38,3 GB.

Es relevante ahora porque explora una vía poco habitual para aumentar la capacidad de razonamiento por token sin añadir parámetros: reutilizar las mismas capas varias veces con correcciones aprendidas. Sin embargo, el propio autor advierte que el adaptador v1 no muestra todavía ganancias de generación: la pérdida en datos retenidos baja un 15 % con T=3, pero en la primera evaluación de generación el modelo no escribe mejor código ni sigue mejor las instrucciones. La ficha debe leerse, por tanto, como una pieza de investigación en curso, no como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso (qwen3_5_moe) con núcleo recurrente (looped transformer, recurrent-depth) y torre de visión |
| Parametros totales | 35.951.822.704 |
| Parametros activos | no disponible (el nombre del base sugiere A3B, ~3B activos, pero no se confirma en la información proporcionada) |
| Longitud de contexto | hasta 131.072 tokens en el ejemplo de despliegue (--max-model-len 131072); el nombre del modelo base indica 1M, no confirmado |
| Tipos de cuantizacion | pesos base en FP8 (compressed-tensors); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP8), más adaptador de 26 MB; plugin de vLLM en wheel |
| Parametros del adaptador | ~6,5 M (26 MB) |
| Pasadas del núcleo (T) | 2–4 en entrenamiento; 3 por defecto; 1 equivale al modelo base |
| Capas | 40 en total: prelude L0-15, core L16-27 (12 capas), coda L28-39; 10 capas de atención completa, 3 de ellas dentro del núcleo |
| Coste extra a T=3 | ~1,6× cómputo por token y ~1,6× KV cache de atención completa; 0 GB de pesos extra |

## Arquitectura y entrenamiento

El modelo divide sus 40 capas en tres bloques: un prelude (L0-15), un núcleo central (L16-27) y una coda (L28-39). El núcleo se ejecuta T veces por token; la primera pasada usa los pesos base sin modificar y las siguientes aplican el adaptador. El adaptador incorpora un workspace de entrada, un mezclador entre pasadas (cross-pass mixer), adaptadores por bloque y un LoRA sobre el router MoE. Además, el plugin de vLLM permite la extrapolación LoopCD-Hidden mediante las variables LOOPED_CD_OMEGA (por defecto 0.0, se sugiere 0.1–0.2 con T≥3) y LOOPED_CD_REF (prev o first). El adaptador se puede intercambiar en caliente sin reiniciar el servidor.

El entrenamiento del adaptador usó 1.603 ejemplos, todos con respuesta completa dentro de 2.048 tokens y sin truncar. La composición prioriza código e instrucciones: 600 ejemplos de bigcode/self-oss-instruct-sc2-exec-filter-50k (Python verificado por ejecución), 300 de Nemotron-Post-Training-Dataset-v1 en código con trazas de razonamiento, 300 de tulu-3-sft-personas-instruction-following, 150 de Nemotron STEM, 103 ejemplos verificados por profesor (tareas KodCode que pasan sus tests en sandbox, RLVR-IFeval con restricciones comprobadas y UltraChat) y 150 de GSM8K para retención matemática. Se hizo una época, 401 pasos con 4 ejemplos por paso, muestreando T de {2, 3, 4} por ejemplo. La pérdida combina entropía cruzada con un ancla KL top-K hacia el modelo base (λ = 0.05). Solo se entrena el adaptador, con la base congelada, y el proceso corrió en una única RTX 5060 Ti de 16 GB con expertos FP8 en streaming desde RAM, en unas 11 horas.

## Capacidades

- Generación de texto y conversación multi-turno, heredadas del modelo base Qwen3.6-35B-A3B post-entrenado.
- Razonamiento con modo thinking (el ejemplo de despliegue usa --reasoning-parser qwen3).
- Generación de código, con soporte de tool calling (--tool-call-parser qwen3_coder y --enable-auto-tool-choice).
- Capacidad de visión: el config.json mantiene la torre de visión (LoopedQwen3_5MoeForConditionalGeneration); existe una variante solo texto (LoopedQwen3_5MoeForCausalLM).
- Razonamiento multi-paso mediante la repetición del núcleo (T pasadas), con la idea de dar más «pensamiento» por token; el autor no confirma ganancia empírica en generación.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de agentes y function calling: heredado del base, con los parsers de Qwen3 en vLLM.

## Casos de uso

- Investigación sobre transformers recurrentes: el repositorio incluye entrenador, scripts de datos, evaluación y control sin bucle, lo que permite reproducir el experimento y comparar T=1 frente a T=3 en datos propios.
- Evaluación de pérdida y perplejidad: útil para estudiar si la reducción de pérdida observada (0,680 a 0,580 con T=3) se debe a las pasadas extra o a un ajuste fino convencional, mediante el control sin bucle que el autor tiene en marcha.
- Despliegue de referencia en vLLM con tensor parallelism: el ejemplo con 2× L40S y contexto de 131.072 tokens sirve como plantilla para servir modelos MoE FP8 de ~36B parámetros con plugin personalizado.
- Generación de código asistida con verificación automática: el adaptador se entrenó con Python verificado por ejecución y tareas KodCode, por lo que puede integrarse en pipelines que ejecutan tests en sandbox, aunque los resultados actuales (19/20 en HumanEval, 5/10 en KodCode) no superan al base.
- Seguimiento de instrucciones con restricciones comprobables: el entrenamiento incluye RLVR-IFeval con restricciones verificadas y la evaluación local comprueba restricciones por máquina; adecuado para experimentos de instruction following medibles.
- Estudio de eficiencia memoria-cómputo: con 0 GB de pesos extra y ~1,6× de cómputo y KV cache, es un banco de pruebas para comparar el coste de escalar en profundidad efectiva frente a escalar en parámetros.
- Prototipado de adaptadores intercambiables en caliente: el plugin permite cambiar el adaptador sin reiniciar, útil para experimentar con distintas correcciones sobre el mismo base.

## Benchmarks y rendimiento

Pérdida en datos retenidos (37 ejemplos de las mismas fuentes, nunca entrenados; menor es mejor; T=1 es el modelo base sin cambios):

| Paso | T=1 | T=2 | T=3 |
|---|---|---|---|
| 0 | 0.680 | 0.680 | 0.680 |
| 100 | 0.680 | 0.619 | 0.616 |
| 200 | 0.680 | 0.600 | 0.597 |
| 401 | 0.680 | 0.582 | 0.580 |

Evaluación de generación local (decodificación greedy, thinking desactivado, código ejecutado contra tests en sandbox y restricciones comprobadas por máquina):

| Prueba | T=1 (base) | T=3 (looped) |
|---|---|---|
| HumanEval (20) | 20/20 | 19/20 |
| KodCode held-out (10) | 7/10 | 5/10 |
| RLVR-IFeval (20) | 11/20 | 12/20 |

El autor indica que estos resultados no muestran ganancia de generación y que hay en marcha un control sin bucle y una comparación A/B mayor con LiveCodeBench, KodCode y pruebas visuales (scripts/l40s_ab.sh). No se han publicado resultados de benchmarks estándar (MMLU, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM: el modelo FP8 ocupa 38 GB y debe caber entero en GPU cuando T>1; --cpu-offload-gb no está soportado en ese caso. El adaptador añade solo 26 MB.
- KV cache: aproximadamente 1,6× la de atención completa a T=3 (3 de las 10 capas de atención se repiten dos veces más).
- GPU recomendadas: el ejemplo oficial usa 2× NVIDIA L40S con tensor parallelism; también encajan A100 80 GB, H100 o configuraciones multi-GPU equivalentes que sumen al menos 38 GB útiles.
- GPU de consumo: el entrenamiento del adaptador cupo en una RTX 5060 Ti de 16 GB con expertos FP8 en streaming desde RAM, pero la inferencia a T>1 requiere los 38 GB en GPU, por lo que no cabe en una GPU de consumo única.
- Despliegue: vLLM >= 0.34.0 con el plugin looped_qwen_moe (wheel en dist/), parsers qwen3 y qwen3_coder. Soporta continuous batching, prefix caching, CUDA graphs, torch.compile y tensor parallel.
- Latencia y throughput: no disponibles; el autor solo cuantifica el coste relativo (~1,6× cómputo por token a T=3).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Estado |
|---|---|---|---|---|---|
| LoopedPhai-A1-35B | 35,95B totales (MoE) + 6,5M adaptador | hasta 131.072 en el ejemplo | MoE con núcleo recurrente (T=3) | Apache 2.0 | Adaptador v1 sin ganancia de generación |
| Phai-A1-35B-1M-FP8 (base) | 35,95B (MoE) | 1M según el nombre, no confirmado | MoE FP8 post-entrenado de Qwen3.6-35B-A3B | Apache 2.0 | Modelo base del experimento |
| jasontitus/loopedqwen | Qwen3.8-27B denso | no disponible | Transformer denso con bucle (origen del diseño) | no disponible | Proyecto de referencia del que se porta la idea |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada, más allá de las evaluaciones locales del propio LoopedPhai.

## Limitaciones y advertencias

- El adaptador v1 no mejora la generación: en la evaluación local empeora KodCode (5/10 frente a 7/10) y HumanEval (19/20 frente a 20/20); la menor pérdida puede deberse a ajuste fino convencional, no a las pasadas extra.
- El adaptador se entrenó y evaluó solo sobre Phai-A1-35B-1M-FP8; en otros fine-tunes de Qwen3.6-35B-A3B carga pero no está probado y puede perjudicar. El autor recomienda medir antes de usarlo.
- No hay afirmación de igualar a Qwen3.8-27B ni datos de benchmarks estándar.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; heredados del modelo base y de los datasets de entrenamiento (código, instrucciones, STEM, GSM8K).
- Idiomas soportados no disponibles; no se puede garantizar cobertura multilingüe más allá de la del base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las licencias de los datasets de entrenamiento (ODC-BY, CC-BY-4.0, MIT) y del modelo base.
- En producción: T>1 impide el offload a CPU y exige que los 38 GB FP8 quepan en GPU; el estado es de investigación, con evaluaciones pequeñas (20, 10 y 20 ejemplos) y sin datos de latencia o throughput.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ramachandrajoshi/LoopedPhai-A1-35B
- Modelo base: https://huggingface.co/ramachandrajoshi/Phai-A1-35B-1M-FP8
- Proyecto de referencia del diseño: https://github.com/jasontitus/loopedqwen
- Wheel del plugin vLLM: https://huggingface.co/ramachandrajoshi/LoopedPhai-A1-35B/resolve/main/dist/looped_qwen_moe-0.2.0-py3-none-any.whl
- Configuración de entrenamiento: adapter/train_args.json (en el repositorio)
- Registro de entrenamiento: adapter/train_log.jsonl (en el repositorio)
- Script de evaluación local: scripts/eval_local.py (en el repositorio)
- Script de comparación A/B: scripts/l40s_ab.sh (en el repositorio)
