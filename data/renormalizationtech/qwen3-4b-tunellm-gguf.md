# RenormalizationTech/Qwen3-4B-tuneLLM-GGUF

## Resumen

Qwen3-4B-tuneLLM-GGUF es una release no oficial del modelo Qwen3-4B de Alibaba Qwen, publicado por el usuario RenormalizationTech dentro del proyecto de investigación tuneLLM. No se trata de un modelo nuevo ni de un fine-tuning: es la conversión del checkpoint original Qwen3-4B (revisión `1cfa9a7208912126459214e8b04321603b3df60c`) a formato GGUF en tres precisiones (BF16, Q8_0 y Q4_K_M) usando llama.cpp, con el objetivo de ejercitar y documentar el flujo de conversión, cuantización y evaluación del proyecto.

El modelo base Qwen3-4B es un transformer denso de 4.022.468.096 parámetros con modo de razonamiento (thinking) y capacidades multilingües, entrenado por el equipo Qwen de Alibaba. Esta release conserva exactamente los pesos del modelo original; el autor declara explícitamente que no introduce entrenamiento nuevo ni reclama mejoras de capacidad, y que los cambios se limitan a la conversión GGUF y la cuantización numérica con llama.cpp (commit `8ca5a8008b57aa39f2601546c0d07912045080a5`), sin matriz de importancia.

Su relevancia práctica es doble: por un lado, ofrece pesos GGUF listos para usar con llama.cpp y herramientas compatibles (Ollama, LM Studio, etc.) bajo licencia Apache-2.0; por otro, incluye un conjunto inusualmente detallado de mediciones de tamaño, throughput, perplejidad y una criba de benchmarks sobre subconjuntos fijos, con hashes de los ficheros y de los commits de evaluación, lo que facilita reproducir y auditar el impacto de la cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-4B); detalles internos no disponibles en la información proporcionada |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | BF16 (GGUF), Q8_0, Q4_K_M |
| Idiomas soportados | No disponible en la información proporcionada (el modelo base Qwen3 es multilingüe, pero esta ficha no aporta la lista) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); ficheros BF16 de 7,498 GiB, Q8_0 de 3,986 GiB y Q4_K_M de 2,326 GiB |

## Arquitectura y entrenamiento

Esta release no entrena ni modifica el modelo: es una cuantización del checkpoint Qwen3-4B original. El pipeline consistió en convertir el checkpoint fijado a BF16 GGUF y generar las variantes Q8_0 y Q4_K_M con llama.cpp (commit `8ca5a8008b57aa39f2601546c0d07912045080a5`), sin matriz de importancia. El autor documenta hashes SHA256 de los pesos publicados, el commit de implementación y un archivo de reproducción (`reproduction-dab1dae.zip`) con el flujo de trabajo local. No se incluyen datasets de entrenamiento ni checkpoints intermedios, porque no hubo entrenamiento.

La evaluación incluye una comprobación de paridad exacta de tokens de entrada frente a Transformers con el tokenizer original sobre un fixture de ocho ítems, y una criba posterior sobre 384 ítems por condición (MMLU general /128, MMLU física /96, GSM8K /128, IFEval /32) con decodificación greedy no-thinking, semilla 42, batch uno y presupuestos de salida de 512 tokens para GSM8K y 1024 para IFEval. Los detalles de arquitectura del modelo base (atención, número de capas, cabezas, etc.) no se recogen en la información disponible.

## Capacidades

- Generación de texto conversacional y de un solo turno, heredadas del modelo base Qwen3-4B.
- Razonamiento matemático: la evaluación GSM8K sobre 128 ítems muestra 119/128 aciertos en BF16, 121/128 en Q8_0 y 116/128 en Q4_K_M (corrección por último número, con recuento estricto de línea final reportado aparte).
- Seguimiento de instrucciones: IFEval con scorer oficial estricto a nivel de prompt da 25/32 en BF16 y Q8_0, y 24/32 en Q4_K_M.
- Conocimiento general y de física: subconjuntos MMLU zero-shot de cuatro opciones (no son puntuaciones de leaderboard estándar).
- Modo de razonamiento (thinking): la evaluación se realizó con decodificación no-thinking; la model card menciona etiquetas think del modelo base, pero esta release no documenta comportamiento específico del modo thinking.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` sugiere uso con infraestructura de inferencia compatible, aunque no se detalla.
- Tool calling, agentes, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Despliegue local con llama.cpp u Ollama: la variante Q4_K_M (2,326 GiB) cabe en GPUs de consumo con 4-6 GB de VRAM libre, lo que permite ejecutar Qwen3-4B en estaciones de trabajo sin GPU de datacenter.
- Prototipado de asistentes conversacionales: el formato GGUF y la licencia Apache-2.0 facilitan integrar el modelo en aplicaciones de chat locales sin depender de APIs externas.
- Evaluación del impacto de la cuantización: los ficheros y los informes de benchmark permiten reproducir la comparación BF16 vs Q8_0 vs Q4_K_M con los mismos ítems y semilla, útil para decidir qué precisión desplegar.
- Investigación en cuantización y reproducibilidad: el proyecto tuneLLM documenta hashes, commits y scripts, lo que sirve como referencia metodológica para experimentos de cuantización con llama.cpp.
- Razonamiento matemático de ámbito educativo: con 116-121 aciertos sobre 128 en GSM8K, es adecuado para tutores o verificadores de problemas aritméticos de nivel escolar, siempre con validación posterior.
- Procesamiento por lotes en CPU o GPU modestas: el throughput medido (186 tokens/s en Q4_K_M con una RTX A6000 y offload completo) permite tareas de generación de texto a pequeña escala en entornos con recursos limitados.
- Base para experimentos de steering o adaptadores: al ser un checkpoint fijado y con licencia permisiva, puede servir como punto de partida para trabajos posteriores del propio proyecto (LoRA/QLoRA, refusal steering, trait steering).

## Benchmarks y rendimiento

Resultados de la criba sobre subconjuntos fijos (384 ítems por condición; MMLU general /128, MMLU física /96, GSM8K /128, IFEval /32). No son puntuaciones de leaderboard estándar.

| Condición GGUF | MMLU general /128 | MMLU física /96 | GSM8K /128 | IFEval /32 |
|---|---:|---:|---:|---:|
| BF16 | 92 | 62 | 119 | 25 |
| Q8_0 | 89 | 61 | 121 | 25 |
| Q4_K_M | 89 | 61 | 116 | 24 |

Mediciones iniciales de tamaño, throughput y perplejidad (llama-bench, una RTX A6000, tres repeticiones, 64 tokens generados, offload completo de GPU, flash attention, cuatro hilos de CPU; perplejidad con llama-perplexity sobre los primeros 32 pares GSM8K, contexto 512):

| Fichero | Tamaño (GiB) | Generación (tokens/s) | Perplejidad |
|---|---:|---:|---:|
| Qwen3-4B-BF16.gguf | 7,498 | 79,1 | 2,6299 |
| Qwen3-4B-Q8_0.gguf | 3,986 | 130,5 | 2,6282 |
| Qwen3-4B-Q4_K_M.gguf | 2,326 | 186,0 | 2,6608 |

El autor advierte que son microbenchmarks, no latencia de producción, y que las diferencias de perplejidad son menores que la incertidumbre reportada por la herramienta (≈0,175-0,177). En la comprobación de paridad de tokens de entrada, los tres formatos pasaron la prueba exacta frente a Transformers; en el fixture de ocho ítems, BF16 y Q8_0 dieron respuestas idénticas a Transformers y las puntuaciones CPU fueron 7/8, 7/8 y 8/8 respectivamente (una diferencia de un ítem no es evidencia de mayor capacidad en Q4).

## Requisitos de hardware

- VRAM estimada: Q4_K_M ≈ 2,3 GiB de pesos más overhead de contexto y KV cache; Q8_0 ≈ 4,0 GiB; BF16 ≈ 7,5 GiB. Con contexto largo, la KV cache añade consumo adicional no cuantificado en la información disponible.
- GPU recomendadas: el benchmark se ejecutó en una NVIDIA RTX A6000 con offload completo. Para Q4_K_M basta una GPU de consumo con 4-6 GB de VRAM libre (por ejemplo, RTX 3050, RTX 4060); Q8_0 requiere unos 6-8 GB (RTX 3060 12 GB, RTX 4060 Ti 16 GB); BF16 requiere 10-12 GB o más (RTX 4070 Ti Super, RTX 4080, A100, H100).
- Cabe en GPU de consumo: sí, especialmente Q4_K_M y Q8_0 en tarjetas con 8 GB o más; BF16 es más ajustado.
- Opciones de despliegue: llama.cpp (referencia del proyecto), Ollama y LM Studio por compatibilidad GGUF; vLLM y TGI no se mencionan en la información disponible.
- Latencia y throughput: 79,1 / 130,5 / 186,0 tokens/s en BF16 / Q8_0 / Q4_K_M respectivamente, medidos con llama-bench en una RTX A6000 (microbenchmark, no producción). El procesamiento de prompt se midió aparte con 128 tokens, pero el valor no se recoge en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3-4B-tuneLLM-GGUF (esta release) | 4,02 B | No disponible | Apache-2.0 | GGUF (BF16, Q8_0, Q4_K_M) | Cuantización no oficial con evaluación reproducible |
| Qwen/Qwen3-4B (upstream) | 4,02 B | No disponible | Apache-2.0 | Safetensors | Modelo original; misma arquitectura y pesos |
| Otras cuantizaciones GGUF de Qwen3-4B (p. ej., comunidades de llama.cpp) | 4,02 B | No disponible | Apache-2.0 | GGUF | No se dispone de datos comparativos en la información proporcionada |

No se han publicado comparativas con modelos de otros fabricantes (Llama, Gemma, Phi) en la información disponible.

## Limitaciones y advertencias

- No es un modelo entrenado ni afinado: el autor declara que no introduce entrenamiento nuevo ni reclama mejoras de capacidad; los pesos son los del Qwen3-4B original.
- Las puntuaciones de benchmark son subconjuntos fijos y no equivalen a leaderboards estándar; el propio autor advierte que no establecen un ranking de capacidad ni equivalencia entre formatos.
- La perplejidad se calculó sobre solo 32 pares GSM8K con contexto 512; la muestra es demasiado pequeña para conclusiones generales y las diferencias están dentro de la incertidumbre de la herramienta.
- Riesgo de alucinación: inherente al modelo base; no se documentan mitigaciones específicas en esta release.
- Sesgos: no se documentan sesgos conocidos en la información proporcionada; se heredan los del modelo base Qwen3-4B.
- Idiomas: la lista de idiomas soportados no está disponible en la información proporcionada.
- Contexto: la longitud máxima de contexto no está documentada en esta ficha.
- Licencia: Apache-2.0, permisiva para uso comercial, pero se debe conservar el aviso de copyright del modelo original incluido en `LICENSE`.
- Reproducibilidad: el autor incluye hashes y un archivo de reproducción, pero advierte que el repositorio público contiene trabajo posterior al commit documentado; conviene fijar el commit `dab1dae` para reproducir exactamente esta release.
- Compatibilidad: al ser GGUF, requiere herramientas de llama.cpp o equivalentes; no está pensado para su uso directo con Transformers sin conversión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RenormalizationTech/Qwen3-4B-tuneLLM-GGUF
- Modelo base upstream: https://huggingface.co/Qwen/Qwen3-4B
- Repositorio del proyecto tuneLLM: https://github.com/RenormalizationTech/tuneLLM
- Resultados y ejemplos guardados: https://github.com/RenormalizationTech/tuneLLM/blob/main/docs/showcase.md
- Reproducción y entorno: https://github.com/RenormalizationTech/tuneLLM/blob/main/docs/reproduce.md
- Métodos y referencias: https://github.com/RenormalizationTech/tuneLLM/blob/main/docs/references.md
- Catálogo de releases: https://github.com/RenormalizationTech/tuneLLM/blob/main/releases/README.md
- Paper GSM8K (Cobbe et al., 2021): https://arxiv.org/abs/2110.14168
