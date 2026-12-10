# staccs/Llama-3_3-Nemotron-Super-49B-v1_5-lecore-mlx

## Resumen

Llama-3_3-Nemotron-Super-49B-v1_5-lecore-mlx es una cuantización mixta en formato MLX del modelo NVIDIA Llama-3_3-Nemotron-Super-49B-v1_5, publicada por el usuario staccs dentro de su flota "QwenCoin" y construida con su motor TensorFold. El modelo base es un transformer de 49.867 millones de parámetros derivado de Llama-3.3-70B-Instruct mediante la receta de arquitectura neuronal NAS de NVIDIA (Nemotron-NAS), y esta versión aplica una cuantización de precisión mixta por tensor (leCore Unicron `requantize`) que reduce los pesos a unos 19,49 GB en 3,127 bits por peso.

El interés de esta ficha está en que demuestra una técnica de cuantización guiada por medición: en lugar de aplicar una receta fija (por ejemplo `mixed_2_6`), cada tensor lineal se cuantiza de forma aislada a 2, 3 y 4 bits y se mide el daño en divergencia KL sobre distribuciones de siguiente token, asignando bits de forma codiciosa hasta encajar en un presupuesto de tamaño. El resultado es una perplejidad en WikiText-2 de 37,35 frente a 40,78 del 3-bit estándar y 95,85 del `mixed_2_6`, y una perplejidad en código Python de 7,82 frente a 30,73 del 3-bit estándar.

La relevancia es práctica: permite ejecutar un modelo de casi 50.000 millones de parámetros en Apple Silicon con 24 o 36 GB de memoria unificada, algo imposible con los pesos en bf16 (unos 100 GB). La contrapartida es que requiere `mlx-lm` con soporte `nemotron-nas` y que el autor no ha publicado benchmarks de tareas downstream más allá de un subconjunto de MMLU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con búsqueda NAS (Nemotron-NAS), derivado de Llama-3.3-70B-Instruct; el repo incluye `modeling_decilm.py` |
| Parametros totales | 49.867.145.216 (49,87 mil millones) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible; la model card indica que no hay configuración de atención utilizable para dimensionar el KV cache |
| Tipos de cuantizacion | MLX affine de precisión mixta, group size 64; histograma de bits en tensores lineales: 2 bits (149), 3 bits (226), 4 bits (59), 8 bits (2); embeddings 4 bits, lm_head 6 bits |
| Idiomas soportados | en (inglés) |
| Licencia | other: NVIDIA Open Model License más Llama 3.3 Community License Agreement (modelo base) |
| Formato de pesos | safetensors MLX cuantizados, 4 shards, 19,49 GB totales; tamaño de repo 22,6 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de NVIDIA construido con Nemotron-NAS sobre Llama-3.3-70B-Instruct, con 49,87 mil millones de parámetros. La model card del repo cuantizado incluye ficheros de soporte (`modeling_decilm.py`, `transformers_4_44_2__modeling_outputs.py`, `transformers_4_44_2__cache_utils.py`, `transformers_4_44_2__modeling_rope_utils.py`) que indican que la arquitectura requiere código personalizado y no carga con un `transformers` estándar sin esos ficheros. La información proporcionada no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

La innovación técnica de esta publicación es exclusivamente la cuantización, sin reentrenamiento. El proceso, según la model card, es el siguiente: cada tensor lineal del decoder se cuantiza por separado con MLX affine (group 64) a 2, 3 y 4 bits, y se mide el daño como KL(fp16 || cuantizado) sobre las distribuciones de siguiente token en una mezcla de calibración de 3066 tokens de entrenamiento de WikiText-2, 1022 tokens de código Python y una sonda estructurada de leCore con prosa, código, SQL y markdown. Después se asignan bits de forma codiciosa: se parte de 4 bits en todo y se aplica repetidamente la degradación con menor daño medido por byte ahorrado hasta que el tamaño predicho encaja en el presupuesto. La conversión se hizo con `mlx_lm.convert` y un `quant_predicate` por capa. La model card menciona además un fichero `model-qwencoin-circuits.safetensors` sin manifiesto que lo cubra, y que el modo "circuits" está pendiente de "bake".

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Nemotron Super 49B.
- Razonamiento y matemáticas: el modelo base está orientado a razonamiento; en esta versión solo se ha medido MMLU 5-shot (72,1 % en subconjunto).
- Generación de código: la perplejidad medida sobre código Python (7,82) es notablemente mejor que la de las cuantizaciones estándar comparadas, lo que sugiere preservación del comportamiento en código.
- Modo "thinking" del modelo base: la información proporcionada no confirma si esta cuantización conserva el tokenizer y las etiquetas think del original; no se detalla.
- Tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según el campo `language` de la model card.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Inferencia local en Apple Silicon: el caso principal. Con 19,49 GB de pesos cabe en un Mac de 24 GB o 36 GB de memoria unificada, permitiendo ejecutar un modelo de casi 50B en hardware de consumo mediante `mlx-lm` y `mlx_lm.generate`.
- Prototipado de aplicaciones de razonamiento en portátil: investigadores que quieran probar el comportamiento del Nemotron Super 49B sin acceso a GPUs de datacenter pueden usar esta cuantización como aproximación de bajo coste, aceptando la pérdida de calidad medida (perplejidad de 37,35 frente a 13,02 en bf16).
- Asistentes de código en local: la perplejidad en código Python de 7,82 frente a 30,73 del 3-bit estándar indica que la asignación de bits preserva mejor la distribución en código, lo que hace esta versión adecuada para autocompletado y generación de código en entornos sin conexión.
- Evaluación de técnicas de cuantización: el repo publica el método completo (KL por tensor, asignación codiciosa, histograma de bits) y los resultados en perplejidad, por lo que sirve como referencia reproducible para comparar recetas de cuantización mixta.
- Despliegue en estaciones de trabajo con memoria unificada grande (por ejemplo Strix Halo de 128 GB): la model card incluye una tabla de encaje que confirma que los pesos caben en 24 GB, 36 GB y 128 GB, aunque el KV cache no se pudo dimensionar.
- Generación de texto en inglés con requisitos de privacidad: al ejecutarse íntegramente en local con MLX, permite procesar texto sin enviarlo a servicios externos, útil para documentación interna o borradores.

## Benchmarks y rendimiento

Resultados de perplejidad medidos por el autor sobre los pesos exactos publicados, desquantizados a bf16 en GPU, con secuencia de 512 tokens:

| Modelo | Tamano (GB) | bpw | WikiText-2 ppl (32704 tok) | Python-code ppl (8176 tok) |
|---|---|---|---|---|
| Referencia bf16 | – | 16 | 13,0182 | 5,0725 |
| Este repo (leCore Unicron mix) | 19,49 | 3,127 | 37,3530 | 7,8224 |
| MLX 3-bit estándar, group 64 | 21,82 | 3,500 | 40,7840 | 30,7323 |
| Receta MLX `mixed_2_6` | 19,72 | 3,164 | 95,8463 | 14,1513 |

Resultados de lm-eval-harness 0.4.9 sobre los pesos publicados desquantizados a bf16:

| Modelo | MMLU (5-shot) | GSM8K strict | GSM8K flexible |
|---|---|---|---|
| leCore mix (este repo) | 72,1 % | – | – |

Advertencias del autor: MMLU se evaluó sobre las primeras 10 preguntas de cada una de las 57 materias, y GSM8K no se completó; son subconjuntos, por lo que cabe esperar un ruido de muestreo de ±2 a 4 puntos. No se ejecutaron benchmarks de tareas downstream adicionales.

## Requisitos de hardware

- VRAM/memoria estimada: 19,49 GB de pesos; el autor indica un presupuesto de "tier size menos 2 GiB" y no pudo dimensionar el KV cache por falta de configuración de atención utilizable.
- Encaje confirmado por el autor: sí en 24 GB, sí en 36 GB y sí en el pool HIP medido de 107,87 GiB del Strix Halo de 128 GB.
- GPU recomendadas: Apple Silicon con MLX (M1/M2/M3/M4 con 24 GB o más de memoria unificada). En un Mac de 36 GB puede ser necesario elevar el límite de memoria cableada de la GPU con `sudo sysctl iogpu.wired_limit_mb=30000`.
- GPU de consumo: no hay soporte confirmado para GPUs NVIDIA o AMD en esta versión; los loaders de TensorFold para ROCm, MLX y MPS están en PRs abiertos y, según la model card, todavía no se ha generado ningún token desde ningún checkpoint con ellos.
- Opciones de despliegue: `mlx-lm` con soporte `nemotron-nas` (requisito explícito). No compatible con llama.cpp, vLLM, TGI u Ollama en este repo; existe una build GGUF separada del mismo autor (`Llama-3_3-Nemotron-Super-49B-v1_5-lecore-GGUF`, 49,94 GB) para llama.cpp.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato y tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repo (leCore Unicron mix) | 49,87 B | no disponible | MLX safetensors, 19,49 GB | NVIDIA Open Model + Llama 3.3 Community | Hugging Face, requiere mlx-lm |
| MLX 3-bit estándar del mismo base | 49,87 B | no disponible | MLX safetensors, 21,82 GB | idem | Receta genérica de mlx-lm |
| Receta MLX `mixed_2_6` del mismo base | 49,87 B | no disponible | MLX safetensors, 19,72 GB | idem | Receta genérica de mlx-lm |
| Build GGUF del mismo autor | 49,87 B | no disponible | GGUF, 49,94 GB | idem | llama.cpp |

La comparación relevante es contra las otras recetas de cuantización del mismo modelo base, porque la información proporcionada no incluye datos de modelos alternativos de otros autores. Frente a ellas, esta versión obtiene menor perplejidad en WikiText-2 (37,35 frente a 40,78 y 95,85) y en código Python (7,82 frente a 30,73 y 14,15), con un tamaño intermedio entre ambas.

## Limitaciones y advertencias

- Pérdida de calidad medible: la perplejidad en WikiText-2 pasa de 13,02 en bf16 a 37,35, casi el triple; el autor advierte que la perplejidad de contexto corto no captura toda la calidad y recomienda verificar las salidas en el caso de uso propio.
- Contexto no dimensionable: no hay configuración de atención utilizable en el repo ni en el base para calcular el KV cache, lo que impide planificar despliegues con contextos largos.
- Idiomas: solo inglés según la model card; no se debe asumir buen rendimiento en castellano.
- Licencia restrictiva: se aplican simultáneamente la NVIDIA Open Model License y la Llama 3.3 Community License Agreement; el uso comercial está sujeto a las condiciones de ambas, incluida la atribución "Built with Llama".
- Dependencia de código personalizado: requiere `mlx-lm` con soporte `nemotron-nas` y ficheros de modelado propios; no es un checkpoint portable a otros runtimes sin conversión.
- Soporte de plataforma limitado: solo Apple Silicon está confirmado; los loaders para ROCm y MPS están en PRs sin verificar y el autor reconoce que no se ha generado ningún token desde ningún checkpoint con ellos.
- Fichero huérfano: el repo incluye `model-qwencoin-circuits.safetensors` sin manifiesto que lo cubra, y el modo "circuits" figura como pendiente, lo que puede confundir sobre qué ficheros son necesarios.
- Riesgo de alucinación y sesgos: no documentados en la información proporcionada; al derivar de Llama-3.3-70B-Instruct hereda los sesgos del modelo original, no evaluados aquí.
- Benchmarks incompletos: MMLU sobre subconjuntos de 10 preguntas por materia y GSM8K sin resultados; no hay evidencia publicada de rendimiento en tareas downstream.

## Enlaces

- Repo en Hugging Face: https://huggingface.co/staccs/Llama-3_3-Nemotron-Super-49B-v1_5-lecore-mlx
- Modelo base: https://huggingface.co/nvidia/Llama-3_3-Nemotron-Super-49B-v1_5
- Build GGUF del mismo autor: https://huggingface.co/staccs/Llama-3_3-Nemotron-Super-49B-v1_5-lecore-GGUF
- Motor TensorFold: https://github.com/staccDOTsol/TensorFold
- PR de loaders TensorFold #4: https://github.com/staccDOTsol/TensorFold/pull/4
- PR de loaders TensorFold #5: https://github.com/staccDOTsol/TensorFold/pull/5
- PR de loaders TensorFold #6: https://github.com/staccDOTsol/TensorFold/pull/6
- Licencia NVIDIA Open Model: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Licencia Llama 3.3 Community: https://www.llama.com/llama3_3/license/
