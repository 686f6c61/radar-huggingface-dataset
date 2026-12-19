# WhirlwindAI/MetaNova1.5-10M

## Resumen

MetaNova1.5-10M es un modelo de lenguaje causal de pequeno tamano (9.468.832 parametros, ~9,47M) desarrollado por WhirlwindAI y publicado en Hugging Face bajo licencia Apache 2.0. Su propuesta principal es una arquitectura hibrida de cuatro capas que alterna capas de atencion con RoPE y capas de Gated DeltaNet (atencion lineal recurrente), combinando memoria por KV cache y memoria por estado recurrente. Con solo 18,9 MB en pesos BF16, esta disenado para experimentacion y despliegue en entornos con recursos muy limitados.

El modelo fue entrenado sobre 1.6384B de tokens (checkpoint en el paso 50.000), con un vocabulario de 4.096 tokens, hidden size de 384, 8 cabezas de atencion y una longitud de contexto de 1.024 tokens. Emplea SwiGLU en los bloques feed-forward y comparte la proyeccion de embeddings con la proyeccion de salida, de modo que no almacena una cabeza de salida separada. Su relevancia actual radica en ser un caso de estudio compacto de arquitecturas hibridas attention/linear-attention, ademas de un modelo de juguete util para prototipado, docencia e investigacion de tecnicas de atencion lineal.

Los resultados publicados por el autor son modestos en tareas de sentido comun (HellaSwag 36,75%, ARC-Easy 33,50%, PIQA 59,14%), pero destacan en la tarea sintetica ArithMark-3 con un 97,90%. No se han publicado datos sobre capacidades de razonamiento complejo, codigo, tool calling ni multilingue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido causal: 4 capas alternando atencion con RoPE (capas 1 y 3) y Gated DeltaNet (capas 2 y 4), con bloques SwiGLU |
| Parametros totales | 9.468.832 (~9,47M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (18,9 MB), requiere `custom_code` con `trust_remote_code` |

Datos adicionales: hidden size 384, 8 cabezas de atencion, vocabulario de 4.096 tokens, `rope_base` 10000.0, `gdn_head_dim` 64, `gdn_expand_v` 1.0, proyeccion de embedding compartida con la de salida, checkpoint en el paso 50.000 y 1.6384B tokens de entrenamiento.

## Arquitectura y entrenamiento

La arquitectura, etiquetada como `hybrid_gated_deltanet_swiglu`, combina dos mecanismos de memoria en capas alternas. Las capas 1 y 3 usan atencion clasica con RoPE y mantienen KV cache; las capas 2 y 4 usan Gated DeltaNet, un mecanismo de atencion lineal recurrente que pliega la informacion leida en un estado recurrente en lugar de almacenar pares clave-valor. Cada mezclador va seguido de un bloque feed-forward SwiGLU. El embedding y la proyeccion de salida comparten pesos, lo que reduce el numero de parametros almacenados al no existir cabeza de salida independiente.

El entrenamiento se realizo sobre 1.6384B de tokens, con el checkpoint final en el paso 50.000. La model card no detalla la composicion del dataset, si hubo fases de RLHF o DPO, ni la distribucion de datos. Tampoco se documentan innovaciones adicionales como decodificacion especulativa o tecnicas de atencion lineal alternativas. El modelo se distribuye con codigo personalizado (`custom_code`), por lo que su carga en `transformers` requiere `trust_remote_code=True` y dependencias adicionales como `flash-linear-attention`, `kernels` y `sageattention`.

## Capacidades

- Generacion de texto causal en ingles, con contexto maximo de 1.024 tokens.
- Razonamiento aritmetico basico: destaca en la tarea sintetica ArithMark-3 con 97,90%, segun el autor.
- Comprension de sentido comun limitada: HellaSwag 36,75%, ARC-Easy 33,50%, ARC-Challenge 22,44%, PIQA 59,14%.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles declarado; no se documentan otros idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- Capacidad de continuacion de texto y modelado de lenguaje de vocabulario reducido (4.096 tokens).

## Casos de uso

- Experimentacion con arquitecturas hibridas attention/linear-attention: el modelo permite comparar el comportamiento de capas Gated DeltaNet frente a capas de atencion clasica en un entorno de 4 capas y 9,47M de parametros, util para investigacion academica y validacion de ideas antes de escalar.
- Prototipado de pipelines de generacion de texto en entornos sin GPU: con 18,9 MB en BF16, el modelo cabe en CPU y en GPUs integradas, lo que permite probar integraciones de `transformers` con `custom_code` sin infraestructura dedicada.
- Docencia y formacion en LLMs: su tamano reducido y su arquitectura explicita (dos tipos de capa, SwiGLU, embeddings compartidos) lo hacen adecuado para ilustrar conceptos de atencion, KV cache y estado recurrente en cursos tecnicos.
- Generacion de texto corto y continuacion en ingles: tareas de autocompletado o generacion de fragmentos de hasta 1.024 tokens en aplicaciones de bajo riesgo donde no se requiere calidad de produccion.
- Evaluacion de tecnicas de cuantizacion: al ser un modelo pequeno con pesos BF16, sirve como banco de pruebas para medir el impacto de cuantizaciones a 8 y 4 bits en calidad y latencia, aunque el autor no publica cuantizaciones oficiales.
- Pruebas de integracion de `flash-linear-attention` y kernels personalizados: permite validar el stack de dependencias (`flash-linear-attention`, `kernels`, `sageattention`) en un modelo pequeno antes de aplicarlo a modelos mayores con la misma arquitectura.
- Benchmarking sintetico de aritmetica: su alto resultado en ArithMark-3 lo hace util como referencia en evaluaciones internas de tareas aritmeticas sinteticas, siempre que se valide con datos propios.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card, comparados con modelos de tamano similar (~10M):

| Benchmark | MetaNova1.5-10M | min-spark-1.7 | PyraLM-10M | Ethoric-10M | ForgePlex-M2.1-10M |
|---|---|---|---|---|---|
| Parametros | 9,47M | 9,98M x4* | 9,99M | 9,97M | 9,99M |
| HellaSwag | 36,75% | 29,65% | 28,44% | 28,75% | 29,09% |
| ARC-Easy | 33,50% | 39,90% | 40,36% | 37,58% | 36,45% |
| ARC-Challenge | 22,44% | 24,15% | 24,15% | 24,66% | 22,87% |
| PIQA | 59,14% | 60,39% | 58,32% | 59,85% | 59,14% |
| ArithMark-3 | 97,90% | 36,60% | 57,90% | 41,60% | 35,50% |

\* La model card indica "9,98M x4" para min-spark-1.7 sin mas explicacion en la informacion disponible.

El modelo lidera HellaSwag y ArithMark-3 en este grupo, pero no lidera ARC-Easy, ARC-Challenge ni PIQA. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en BF16 (pesos de 18,9 MB mas KV cache y estado recurrente para 1.024 tokens); el modelo cabe holgadamente en cualquier GPU consumer y en CPU.
- GPU recomendadas: cualquier GPU con soporte BF16 o FP16, incluidas RTX 4090, RTX 3090, A100, H100; tambien funciona en GPUs integradas y en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna y en muchas integradas.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` y las dependencias `torch`, `safetensors`, `tokenizers`, `flash-linear-attention`, `kernels` y `sageattention`. No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HellaSwag | ArithMark-3 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| MetaNova1.5-10M | 9,47M | 1.024 | 36,75% | 97,90% | Apache 2.0 | Hugging Face |
| min-spark-1.7 | 9,98M x4* | no disponible | 29,65% | 36,60% | no disponible | Hugging Face |
| PyraLM-10M | 9,99M | no disponible | 28,44% | 57,90% | no disponible | Hugging Face |
| Ethoric-10M | 9,97M | no disponible | 28,75% | 41,60% | no disponible | Hugging Face |
| ForgePlex-M2.1-10M | 9,99M | no disponible | 29,09% | 35,50% | no disponible | Hugging Face |

\* Valor tal como aparece en la model card del autor; sin explicacion adicional en la informacion disponible.

La comparativa se limita a los datos publicados por el autor. No se dispone de informacion sobre contexto, licencia ni benchmarks adicionales de los modelos alternativos.

## Limitaciones y advertencias

- Tamano muy reducido (9,47M de parametros): la calidad de generacion es propia de un modelo de juguete, no apta para produccion en tareas de lenguaje natural.
- Contexto limitado a 1.024 tokens, insuficiente para conversaciones largas, documentos o agentes multi-paso.
- Vocabulario de solo 4.096 tokens, lo que penaliza la cobertura linguistica y la eficiencia en ingles y hace inviable el multilingue.
- Solo se declara soporte de ingles; no hay datos sobre otros idiomas.
- Riesgo de alucinacion alto en tareas de conocimiento factual, dado el bajo rendimiento en HellaSwag, ARC y PIQA.
- Resultados de benchmarks publicados por el propio autor y en tareas sinteticas (ArithMark-3); no hay evaluaciones independientes.
- Requiere `custom_code` y `trust_remote_code=True`, con dependencias adicionales (`flash-linear-attention`, `kernels`, `sageattention`) que pueden complicar el despliegue y la reproducibilidad.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin garantias; no hay restricciones adicionales documentadas, pero el modelo no esta pensado para uso comercial real por su calidad.
- No se documenta la composicion del dataset de entrenamiento ni posibles sesgos; no hay informacion sobre filtrado de datos.
- No dispone de tool calling, modo thinking, vision ni capacidades de agente.

## Enlaces

- Hugging Face: https://huggingface.co/WhirlwindAI/MetaNova1.5-10M
- Modelos comparados citados en la model card:
  - https://huggingface.co/MinimaLabs/min-spark-1.7
  - https://huggingface.co/EmotionMachine/PyraLM-10M
  - https://huggingface.co/techdotus/Ethoric-10M
  - https://huggingface.co/ForgeWorks/ForgePlex-M2.1-10M
- Recursos graficos del repositorio:
  - https://huggingface.co/WhirlwindAI/MetaNova1.5-10M/resolve/main/assets/hero.svg
  - https://huggingface.co/WhirlwindAI/MetaNova1.5-10M/resolve/main/assets/arithmark.svg
