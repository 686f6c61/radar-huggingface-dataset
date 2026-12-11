# tekosML/GLM-5.3-Flash-EXL3-91GB

## Resumen

GLM-5.3-Flash-EXL3-91GB es una cuantizacion nativa en formato EXL3 del modelo zai-org/GLM-5.3-Flash, publicada por el usuario tekosML. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con capacidades de vision, comprimido 3,36 veces desde los 306 GiB del checkpoint original hasta 91,02 GiB, con el objetivo explicito de caber en una unica NVIDIA DGX Spark de 128 GB o en cualquier configuracion multi-GPU de 96-128 GB.

La cuantizacion emplea una estrategia mixta de precisiones: capas densas, atencion, shared_experts y lm_head en 6 bits; diez capas MoE criticas en 3 bits; y las 32 capas MoE restantes en 2 bits. Ademas, conserva sin perdida la torre de vision en FP16 y los embeddings en BF16, e incluye el modulo MTP (Multi-Token Prediction) en 3 bits para decodificacion especulativa.

El modelo es relevante para desarrolladores que necesitan desplegar un MoE de gran tamano con vision en hardware de gama alta para workstation o nodos unicos, manteniendo una calidad cercana al original (38,69 dB de SQNR medio y 99,81% de similitud coseno media en las 45 capas del decodificador) y con soporte directo en ExLlamaV3 sin modificaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con vision tower y modulo MTP (familia glm5_next) |
| Parametros totales | 48.821.341.790 (48,8 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card muestra benchmarks hasta 16K; el ejemplo de codigo configura max_num_tokens=32768) |
| Tipos de cuantizacion | EXL3 mixta: 6-bit (capas densas L0-L2, atencion, shared_experts, lm_head), 3-bit (10 capas MoE criticas + MTP), 2-bit (32 capas MoE), BF16 lossless (embeddings), FP16 lossless (vision tower) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (EXL3, exllamav3) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 45 capas de decodificador (L0-L45, incluyendo la capa MTP en L45), con capas densas en las tres primeras posiciones (L0-L2), atencion en todas las capas, shared_experts y una torre de vision independiente de 347 tensores. La cuantizacion EXL3 utiliza un codebook entero `mul1` con precisiones de 2, 3 y 6 bits asignadas por capa segun su sensibilidad, lo que produce un promedio de 2,32 bits por peso (bpw) sobre los 91,02 GiB resultantes.

La estrategia de asignacion de bits es el aspecto tecnico mas destacable: las capas MoE identificadas como criticas (L3-L5, L15, L18, L22, L26, L30, L43, L44) reciben 3 bits con un SQNR medio de 40,9 dB, mientras que las 32 capas restantes se comprimen a 2 bits con 37,1 dB. El lm_head se mantiene en 6 bits con 41,4 dB. El resultado global es de 38,69 dB de SQNR medio y 99,81% de similitud coseno media en las 45 capas. El modulo MTP se conserva en 3 bits para permitir decodificacion especulativa. No se dispone de informacion sobre el dataset de entrenamiento del modelo base ni sobre procesos de RLHF/DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento en el marco de un MoE de 48,8 B parametros totales.
- Procesamiento de vision: la torre de vision se conserva en FP16 lossless (347 tensores), por lo que las capacidades multimodales del modelo base se mantienen intactas.
- Decodificacion especulativa mediante el modulo MTP en 3 bits, que eleva el throughput de decodificacion hasta 33,9 tok/s en contextos de 4K.
- Soporte de contexto largo: los benchmarks llegan a 16K tokens y el ejemplo de la model card configura una cache de 32.768 tokens.
- Compatibilidad directa con ExLlamaV3 stock, incluyendo el codebook entero `mul1` de 2/3/6 bits.
- Capacidades de tool calling, function calling, agentes y multilingues: no disponibles en la informacion proporcionada (dependen del modelo base zai-org/GLM-5.3-Flash, cuyas capacidades no se detallan en la model card de esta cuantizacion).

## Casos de uso

- Despliegue en un nodo unico DGX Spark: el modelo cabe en los 128 GB de memoria unificada del dispositivo con 93,5 GiB cargados incluyendo MTP y vision, lo que permite ejecutar un MoE multimodal de 48,8 B en una sola maquina sin infraestructura de cluster.
- Inferencia multimodal en workstation: al conservar la torre de vision en FP16 lossless, se puede usar para tareas de comprension de imagenes y documentos en entornos con GPU de 96-128 GB, manteniendo la calidad del modelo original en el dominio visual.
- Servicio de generacion de texto con contexto medio-largo: con prefill de 1.320 tok/s a 16K y decodificacion estable en torno a 18 tok/s sin MTP, es adecuado para asistentes conversacionales o resumen de documentos de hasta decenas de miles de tokens.
- Prototipado rapido de aplicaciones con decodificacion especulativa: el modulo MTP en 3 bits duplica aproximadamente el throughput de decodificacion en contextos de 4K (de 17,8 a 33,9 tok/s), lo que lo hace util para entornos interactivos donde prima la latencia percibida.
- Evaluacion de modelos MoE multimodales en hardware consumer de gama alta: al ser una cuantizacion de 2,32 bpw, permite estudiar el comportamiento del modelo base con una perdida de calidad medida y documentada (SQNR por capa), sin necesidad de los 306 GiB del checkpoint original.
- Investigacion sobre cuantizacion mixta: la asignacion documentada de precisiones por capa y las metricas de SQNR y similitud coseno por capa constituyen un material de referencia para estudiar el impacto de la cuantizacion agresiva en MoE con vision.
- Pipelines de generacion de codigo asistida en local: el modelo base pertenece a la familia GLM, orientada a codigo y razonamiento; la cuantizacion permite ejecutarlo en un unico nodo con ExLlamaV3 y el modulo MTP acelera la generacion en contextos de codigo de 4K.

## Benchmarks y rendimiento

La model card solo publica benchmarks de inferencia (throughput y memoria), no de calidad en tareas estandar (MMLU, HumanEval, GSM8K). Se reproducen a continuacion los datos disponibles:

| Contexto | Prefill | Decode (sin MTP) | Decode (MTP 3-bit) | VRAM cargada |
|---:|---:|---:|---:|---:|
| 1K | 473 tok/s | 18,5 tok/s | 21,5 tok/s | 89,6 GiB (texto) |
| 4K | 671 tok/s | 17,8 tok/s | 33,9 tok/s | 92,6 GiB (+ MTP) |
| 8K | 1.275 tok/s | 18,1 tok/s | no disponible | 93,5 GiB (+ MTP + Vision) |
| 16K | 1.320 tok/s | 17,8 tok/s | no disponible | Tiempo de carga: 41,2 s |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 89,6 GiB para inferencia solo texto; 92,6 GiB con MTP; 93,5 GiB con MTP y vision. El repositorio ocupa 97,8 GB en disco.
- Hardware objetivo: una NVIDIA DGX Spark (GB10, 128 GB de memoria unificada) o cualquier configuracion multi-GPU de 96-128 GB.
- GPU recomendadas: DGX Spark GB10 como plataforma de referencia; en el rango de 96-128 GB, configuraciones multi-GPU con A100 80 GB, H100 80 GB o similares. No cabe en una unica GPU consumer de 24 GB ni en configuraciones de 48 GB.
- Cabe en consumer GPU: no, salvo configuraciones multi-GPU que sumen al menos 96 GB de VRAM.
- Opciones de despliegue: ExLlamaV3 (libreria nativa del formato, con soporte de MTP y vision). No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI, ya que el formato EXL3 es especifico de ExLlamaV3.
- Latencia y throughput: prefill entre 473 tok/s (1K) y 1.320 tok/s (16K); decodificacion entre 17,8 y 18,5 tok/s sin MTP, y hasta 33,9 tok/s con MTP en 4K. Tiempo de carga de 41,2 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.3-Flash-EXL3-91GB (este) | 48,8 B (MoE) | no disponible (benchmarks hasta 16K) | EXL3 mixta 2/3/6-bit, 91 GiB | MIT | Hugging Face (tekosML) |
| zai-org/GLM-5.3-Flash (base) | 48,8 B (MoE) | no disponible | safetensors original, 306 GiB | no disponible en la informacion | Hugging Face (zai-org) |
| Otras cuantizaciones del mismo base | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre cuantizaciones alternativas del mismo modelo base ni sobre modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de calidad medible: 38,69 dB de SQNR medio y 99,81% de similitud coseno media en las 45 capas. Las 32 capas MoE en 2 bits presentan el SQNR mas bajo (37,1 dB), lo que puede afectar a tareas que dependan de esas capas.
- El formato EXL3 es propietario de ExLlamaV3: no es portable a vLLM, llama.cpp, Ollama o TGI, lo que limita las opciones de despliegue y obliga a usar la libreria exllamav3.
- El modelo esta pensado para hardware de 96-128 GB; no es viable en GPU consumer de 24-48 GB.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni restricciones de uso comercial mas alla de la licencia MIT declarada. Al ser una cuantizacion, hereda los sesgos y limitaciones del modelo base zai-org/GLM-5.3-Flash, cuyas caracteristicas no se detallan en esta model card.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 10 de diciembre de 2026; se trata de una publicacion reciente y sin validacion comunitaria.
- No se han publicado benchmarks de calidad estandar (MMLU, HumanEval, GSM8K) para esta cuantizacion, por lo que la evaluacion de su rendimiento en tareas reales queda pendiente de validacion por parte del usuario.
- La fecha de creacion del repositorio (2026) es posterior a la fecha de conocimiento habitual de los modelos GLM; conviene verificar la procedencia y el contenido del modelo base antes de usarlo en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tekosML/GLM-5.3-Flash-EXL3-91GB
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Libreria ExLlamaV3: no disponible en la informacion proporcionada
- Paper, blog o demo: no disponible en la informacion proporcionada
