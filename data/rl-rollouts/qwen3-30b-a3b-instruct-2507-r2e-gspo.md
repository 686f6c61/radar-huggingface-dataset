# rl-rollouts/Qwen3-30B-A3B-Instruct-2507-R2E-GSPO

## Resumen

`rl-rollouts/Qwen3-30B-A3B-Instruct-2507-R2E-GSPO` es el checkpoint final (paso 200) de una politica de reinforcement learning en linea con el algoritmo GSPO, obtenida a partir del modelo base `Qwen/Qwen3-30B-A3B-Instruct-2507` en el escenario R2E-Gym de agentes de ingenieria de software. El modelo lo publica la organizacion `rl-rollouts` como exportacion de los autores del articulo *Reinforcement Learning Can Be Recovered From Its Own Rollouts* (2027), copiando sin cambios el checkpoint de entrenamiento del paso 200.

Se trata de un modelo de mezcla de expertos (MoE) con 128 expertos, 8 activos por token, aproximadamente 30.532 millones de parametros almacenados, pesos en bf16 repartidos en 16 shards de safetensors (61,1 GB en el repositorio) y licencia Apache 2.0 heredada del modelo base. Su relevancia radica en que publica de forma abierta el resultado de un entrenamiento por refuerzo orientado a agentes de software, un escenario donde normalmente solo se liberan los modelos base y no los checkpoints de RL.

El modelo no esta orientado a generacion generica, sino a tareas de agente sobre repositorios: a partir de un problema de software, se espera que el modelo razone, inspeccione el codigo y emita acciones (llamadas a herramientas o ediciones) hasta llegar a una solucion evaluable. La model card no documenta un uso concreto mas alla del fragmento estandar de `transformers` para carga del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`qwen3_moe`), 128 expertos, 8 activos por token |
| Parametros totales | 30.532.122.624 (~30,5 B) |
| Parametros activos | 8 expertos de 128 por token (numero exacto de parametros activos no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponibles en la model card (pesos publicados en bf16) |
| Idiomas soportados | no disponibles en los metadatos del modelo (el modelo base Qwen3 soporta multiples idiomas, pero no se detalla aqui) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (16 shards, bf16, 61,1 GB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es `qwen3_moe`: un transformer de mezcla de expertos con 128 expertos y 8 activos por token, lo que combina una capacidad total de ~30,5 B de parametros con un coste de computo por token equivalente al de un modelo mucho mas pequeno. El punto de partida es `Qwen/Qwen3-30B-A3B-Instruct-2507`, un modelo ya instruido por Qwen.

Sobre ese base se aplica un entrenamiento de reinforcement learning en linea con el algoritmo GSPO (Group Sequence Policy Optimization) en el entorno R2E-Gym, un escenario de agente de ingenieria de software. El checkpoint publicado corresponde al paso 200, el ultimo paso que reporta el articulo. No se documentan en la model card el numero de tokens de entrenamiento, la composicion del dataset de RL ni premios o recompensas utilizados; la unica informacion tecnica del proceso es el algoritmo (GSPO en linea) y el numero de paso. Tambien se indica que el checkpoint es una copia sin cambios del export que hicieron los autores a Hugging Face.

## Capacidades

- Generacion de texto autoregresiva y razonamiento sobre el modelo base Qwen3-30B-A3B-Instruct-2507.
- Comportamiento de agente de ingenieria de software: el fine-tuning de RL se realizo en el escenario R2E-Gym, orientado a resolver tareas sobre repositorios de codigo.
- Generacion y edicion de codigo, con expectativa de ciclos de inspeccion y propuesta de parches.
- Razonamiento multi-paso orientado a acciones de agente, derivado del entrenamiento con GSPO.
- Capacidad de seguir el formato de instrucciones del modelo base.
- No se documenta en la model card soporte explicito de tool calling, function calling, vision ni audio para este checkpoint.
- No se documenta un modo de razonamiento especifico (etiquetas think) para este finetuning.

## Casos de uso

- Resolucion de incidencias de software sobre repositorios Git: el modelo se puede usar como politica de agente que, dado un issue y la estructura del repositorio, inspecciona ficheros y propone un parche; es el escenario exacto del RL (R2E-Gym).
- Evaluacion de metodos de RL: sirve como referencia publica (paso 200, GSPO) para reproducir o comparar experimentos de reinforcement learning en agentes.
- Generacion asistida de parches en pipelines de revision: integrar el modelo como generador de candidatos que luego pasan por tests unitarios y revision humana.
- Investigacion en agentes de codigo: punto de partida para fine-tuning adicional o para estudiar la dinamica de GSPO frente a PPO u otros algoritmos.
- Reproduccion de experimentos: al ser una copia exacta del checkpoint del articulo, permite replicar resultados del escenario R2E-Gym.
- Generacion de texto general: hereda la capacidad de instruccion del modelo base, aunque el RL puede haber desplazado la distribucion hacia comportamiento de agente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: ~61 GB de pesos mas estado de KV cache, por lo que hace falta un nodo con al menos 2 GPU de 80 GB (A100/H100) o una GPU de 80 GB con cuantizacion agresiva.
- GPU recomendadas: H100 SXM, A100 80 GB, o pares de GPU de 48-80 GB. En una unica RTX 4090 (24 GB) no cabe en bf16; seria necesaria cuantizacion a 4 bits (estimacion no disponible en la model card).
- Solo cabe en GPU de consumo si se cuantiza (por ejemplo, a 4 bits, con perdida de precision y sin datos de validacion publicados).
- Opciones de despliegue: `transformers` (fragmento documentado en la model card), y en principio vLLM, llama.cpp u Ollama si se dispone de cuantizaciones comunitarias; no se documentan configuraciones de despliegue ni cuantizaciones oficiales.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `rl-rollouts/Qwen3-30B-A3B-Instruct-2507-R2E-GSPO` | ~30,5 B / 8 de 128 expertos activos | no disponible | Apache 2.0 | Hugging Face, 61,1 GB |
| `Qwen/Qwen3-30B-A3B-Instruct-2507` (base) | ~30,5 B / MoE | no disponible | Apache 2.0 | Hugging Face |
| Otros fine-tunings de RL sobre Qwen3-30B-A3B | ~30,5 B / MoE | no disponible | depende del autor | no disponible |

La comparativa con modelos de otros laboratorios (por ejemplo, variantes MoE de 30 B de Mistral o Llama) no se incluye porque no hay datos de benchmarking publicados en la informacion proporcionada para este checkpoint.

## Limitaciones y advertencias

- No hay benchmarks publicados en la model card; no se puede afirmar que el modelo mejore al base en tareas generales.
- El RL esta orientado a un escenario concreto (R2E-Gym, agente de ingenieria de software); en usos genericos el comportamiento puede degradarse respecto al modelo base.
- La model card no detalla composicion de datos de entrenamiento de RL, por lo que no se pueden evaluar sesgos ni riesgos de contaminacion de benchmarks.
- Riesgo de alucinacion inherente a modelos de lenguaje, sin mitigaciones documentadas en esta card.
- Idiomas soportados no documentados en los metadatos; no se garantiza el comportamiento multilingue de este finetuning.
- Longitud de contexto no disponible, por lo que no se puede asumir un contexto largo en produccion sin verificarlo.
- Licencia Apache 2.0: permite uso comercial y modificaciones, pero se recomienda revisar las obligaciones de atribucion del modelo base Qwen.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validacion de la comunidad.
- El checkpoint corresponde al paso 200 (final del entrenamiento reportado) y no hay informacion sobre estabilidad o convergencia mas alla de ese paso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rl-rollouts/Qwen3-30B-A3B-Instruct-2507-R2E-GSPO
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B-Instruct-2507
- Articulo referenciado: *Reinforcement Learning Can Be Recovered From Its Own Rollouts* (2027), arXiv ID pendiente de anadir segun la model card.
