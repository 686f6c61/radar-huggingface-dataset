# nkthebass/tinybrainbot-260m-a35m-base

## Resumen

TinyBrainBot-260M-A35M-Base es un modelo de lenguaje de tipo mixture-of-experts (MoE) entrenado desde cero por el desarrollador independiente nkthebass. Con 279 millones de parámetros totales y aproximadamente 36 millones activos por token, se posiciona como un modelo de escala reducida orientado a entornos con recursos limitados. Emplea 36 expertos por capa con 4 activos por token y se carga como un `MixtralForCausalLM` estándar de la librería transformers, sin código personalizado.

El modelo se entrenó sobre 22.500 millones de tokens procedentes de una mezcla diversa de corpus (DCLM, FineWeb-Edu, Dolmino, SmolLM-corpus, Wikipedia, código de GitHub, datos matemáticos y de razonamiento). Destaca por ser el primer modelo de la familia TinyBrainBot entrenado sin ejercicios aritméticos sintéticos: sus capacidades matemáticas provienen de problemas verbales resueltos en inglés llano.

Es relevante ahora por su relación entre parámetros activos y rendimiento en tareas de sentido común y razonamiento elemental, superando a su predecesor de mayor tamaño en ARC-Easy y ARC-Challenge pese a tener la mitad de parámetros activos. Su licencia Apache 2.0 y la disponibilidad de pesos en safetensors y GGUF lo hacen adecuado para experimentación, prototipado e investigación sobre arquitecturas MoE de pequeño tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) tipo Mixtral, transformer decoder-only, 36 expertos por capa con 4 activos por token |
| Parametros totales | 279.286.272 (279M) |
| Parametros activos | Aproximadamente 36M por token fuera del embedding (la nomenclatura del autor indica A35M) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (el repositorio incluye ficheros GGUF); niveles concretos no disponibles |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only con capas de mezcla de expertos al estilo Mixtral: 36 expertos por capa de los cuales se activan 4 por token. Esto da un total de 279M de parámetros almacenados pero solo unos 36M activos por token fuera del embedding, lo que reduce el coste computacional de inferencia manteniendo una capacidad de representación mayor que la de un modelo denso del mismo tamaño activo. Al cargarse como `MixtralForCausalLM` estándar, es compatible con el ecosistema transformers sin modificaciones.

El entrenamiento se realizó desde cero sobre 22.500 millones de tokens. La mezcla de datos incluye corpus web de alta calidad (ArrowLabs/DCLM-Ultra y DCLM-Ultra-1.1, HuggingFaceFW/fineweb-edu, karpathy/climbmix-400b-shuffle), colecciones de razonamiento y matemáticas (allenai/dolmino-mix-1124, allenai/dolma3_dolmino_pool, nvidia/OpenMathInstruct-2, openbmb/UltraData-Math, HuggingFaceTB/finemath, microsoft/orca-math-word-problems-200k), datos de código (codeparrot/github-code-clean), corpus instructivos y de preguntas y respuestas (sentence-transformers/gooaq, sentence-transformers/eli5, HuggingFaceTB/cosmopedia), Wikipedia, subtítulos de YouTube filtrados y conjuntos factuales (AxiomicLabs/FactBase-DCLM, HuggingFaceFW/finephrase). El autor declara que no se usaron datos de entrenamiento ni de test de los benchmarks evaluados de forma intencionada, y documenta un solapamiento posterior detectado entre un conjunto público de problemas verbales de la mezcla y tres conjuntos de test de problemas verbales. No se menciona en la información disponible el uso de RLHF o DPO; se trata de un modelo base.

## Capacidades

- Generación de texto en inglés con arquitectura MoE de bajo coste computacional por token.
- Razonamiento de sentido común elemental: resultados medibles en HellaSwag, PIQA, OpenBookQA y Social IQa.
- Razonamiento científico básico: SciQ con 79,40 de acc_norm.
- Aritmética y problemas verbales: capacidad entrenada exclusivamente con problemas verbales en inglés, sin drills sintéticos; 53,8 sobre 1.380 problemas aritméticos retenidos.
- Comprensión lectora y completado de texto: LAMBADA (OpenAI) con 32,82.
- Conocimiento general limitado: MMLU con 24,65.
- No se documenta soporte de tool calling ni function calling en la información disponible.
- No se documenta soporte de agentes ni razonamiento multi-paso explícito.
- No se documenta capacidad multilingüe más allá del inglés.
- No se documenta visión, audio ni modo de razonamiento extendido (etiquetas think).
- Es un modelo base, no ajustado para instrucciones ni para diálogo.

## Casos de uso

- Investigación sobre arquitecturas MoE de pequeño tamaño: permite estudiar el comportamiento de enrutamiento de expertos y la relación entre parámetros totales y activos en un modelo de 279M, con la ventaja de cargarse como `MixtralForCausalLM` estándar y ejecutarse en hardware modesto.
- Evaluación comparativa de modelos pequeños: sirve como referencia en suites como Open SLM Leaderboard para contrastar modelos de 100M a 400M de parámetros en tareas de sentido común y razonamiento elemental.
- Prototipado de pipelines de generación de texto en local: al disponer de GGUF y solo 36M de parámetros activos, se puede integrar en prototipos con llama.cpp u Ollama en equipos sin GPU dedicada, antes de escalar a modelos mayores.
- Experimentos de destilación y ajuste fino: su licencia Apache 2.0 y su tamaño permiten usarlo como alumno en procesos de destilación o como base para ajustes supervisados en tareas concretas en inglés.
- Generación de preguntas y respuestas de conocimiento elemental: adecuado para tareas de completado y respuesta a preguntas sencillas de ciencia y sentido común (SciQ 79,40), útil en entornos educativos experimentales.
- Investigación sobre sesgos y alucinación en modelos pequeños: su comportamiento en MMLU (24,65) y CommonsenseQA (22,03) lo convierte en un caso de estudio útil para analizar los límites de los modelos de baja escala.
- Clasificación y puntuación de secuencias: al ser un modelo base, puede adaptarse mediante ajuste fino a tareas de clasificación de texto o scoring de candidatos en inglés.

## Benchmarks y rendimiento

Resultados declarados por el autor, zero-shot, conjuntos de test completos, acc_norm (raw acc entre paréntesis cuando se dispone de él):

| Benchmark | acc_norm | raw acc |
|---|--:|--:|
| HellaSwag | 39,19 | 33,57 |
| ARC-Easy | 63,22 | 69,11 |
| ARC-Challenge | 38,74 | 35,24 |
| PIQA | 69,64 | 69,64 |
| WinoGrande | 52,25 | no disponible |
| OpenBookQA | 35,20 | 24,20 |
| BoolQ | 49,14 | no disponible |
| SciQ | 79,40 | 83,50 |
| LAMBADA (OpenAI) | 32,82 | no disponible |
| MMLU | 24,65 | no disponible |
| CommonsenseQA | 22,03 | no disponible |
| Social IQa | 40,12 | no disponible |
| ArithMark-3 | 45,20 | 45,60 |

Comparativa con modelos similares en la suite principal (zero-shot, acc_norm):

| Modelo | Params | HellaSwag | ARC-E | ARC-C | PIQA |
|---|--:|--:|--:|--:|--:|
| TinyBrainBot-260M-A35M-Base | 279M (36M activos) | 39,19 | 63,22 | 38,74 | 69,64 |
| TinyBrainBot-360M-A75M-v6-Base | 383M (75M activos) | 43,29 | 62,67 | 37,97 | 72,03 |
| SmolLM2-360M | 362M | 56,30 | 68,48 | 38,31 | 71,60 |
| LFM-2.5-350M-Base | 355M | 45,16 | 68,86 | 41,13 | 67,63 |
| MobileLLM-R1-360M-base | 359M | 44,20 | 61,32 | 34,56 | 68,44 |
| Rambley-V3-350M | 343M | 49,11 | 58,96 | 31,66 | 71,65 |

Problemas verbales (sondas de cuatro opciones, azar = 25; versiones "near" con distractores cercanos y "trap" con números copiados de la pregunta y resultados de un paso):

| Modelo | Versión | GSM8K | SVAMP | ASDiv | MultiArith |
|---|---|--:|--:|--:|--:|
| TinyBrainBot-260M-A35M-Base | near | 46,4 | 33,4 | 46,5 | 37,2 |
| TinyBrainBot-260M-A35M-Base | trap | 19,4 | 18,4 | 24,8 | 20,0 |
| TinyBrainBot-360M-A75M-v6-Base | near | 47,0 | 32,4 | 37,8 | 35,6 |
| TinyBrainBot-360M-A75M-v6-Base | trap | 12,4 | 9,2 | 14,8 | 13,3 |

El autor señala que un resultado "trap" por debajo de 25 indica que el modelo tiende a elegir el número copiado de la pregunta. Además, documenta un solapamiento entre los conjuntos SVAMP, ASDiv y MultiArith y el corpus `microsoft/orca-math-word-problems-200k` presente en el entrenamiento (67%, 69% y 76% de coincidencia literal, respectivamente).

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): aproximadamente 1,1 GB solo para pesos; en fp16/bf16, unos 0,56 GB. Con cuantización GGUF de 4 bits, por debajo de 0,3 GB para pesos, más overhead de contexto y activaciones.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es más que suficiente; también funciona en CPU. GPU de datacenter (A100, H100) no son necesarias y estarían infrautilizadas.
- Cabe holgadamente en GPU consumer, incluidas las de gama baja con 4-8 GB de VRAM, e incluso en sistemas integrados con suficiente RAM.
- Opciones de despliegue: transformers (carga como `MixtralForCausalLM`), llama.cpp y Ollama mediante los ficheros GGUF incluidos, y text-generation-inference (el repositorio está etiquetado como compatible con endpoints). vLLM no está confirmado en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada; con solo 36M de parámetros activos se espera una latencia muy baja, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Params totales / activos | Contexto | HellaSwag | ARC-E | ARC-C | PIQA | Licencia | Disponibilidad |
|---|---|--:|--:|--:|--:|--:|---|---|
| TinyBrainBot-260M-A35M-Base | 279M / ~36M | no disponible | 39,19 | 63,22 | 38,74 | 69,64 | Apache 2.0 | HF, safetensors y GGUF |
| SmolLM2-360M | 362M / denso | no disponible | 56,30 | 68,48 | 38,31 | 71,60 | no disponible | HF |
| LFM-2.5-350M-Base | 355M / denso | no disponible | 45,16 | 68,86 | 41,13 | 67,63 | no disponible | HF |
| TinyBrainBot-360M-A75M-v6-Base | 383M / 75M | no disponible | 43,29 | 62,67 | 37,97 | 72,03 | no disponible | HF |

Frente a modelos densos de tamaño similar, TinyBrainBot-260M-A35M-Base ofrece un coste por token mucho menor gracias a sus 36M de parámetros activos, a cambio de un rendimiento inferior en HellaSwag y ligeramente inferior en PIQA. En ARC-Easy y ARC-Challenge supera a su predecesor de 383M, lo que sugiere una mejora en la mezcla de datos y en la eficiencia del entrenamiento más que en la escala.

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones: no está diseñado para seguir instrucciones ni para mantener conversaciones; requiere ajuste fino para tareas de diálogo o instrucción.
- Solo inglés: no hay soporte documentado de otros idiomas.
- Riesgo elevado de alucinación y conocimiento factual limitado: MMLU de 24,65 y CommonsenseQA de 22,03 indican una cobertura de conocimiento general muy baja.
- Debilidad en problemas verbales con distractores plausibles: en la versión "trap" cae por debajo del azar en GSM8K (19,4) y MultiArith (20,0), lo que indica que tiende a copiar números del enunciado.
- Solapamiento de datos documentado: entre el 67% y el 76% de las preguntas de SVAMP, ASDiv y MultiArith aparecen literalmente en un corpus de entrenamiento, por lo que los resultados en esos conjuntos no deben interpretarse como generalización limpia.
- Longitud de contexto no documentada: se desconoce la ventana máxima soportada, lo que limita su uso en tareas que requieran contexto largo.
- Sin datos de sesgos: no se han publicado evaluaciones de sesgo, toxicidad o seguridad.
- Licencia Apache 2.0: permite uso comercial, pero al ser un modelo base sin garantías de calidad, cualquier despliegue en producción requeriría evaluación y ajuste propios.
- Autor individual sin historial de soporte a largo plazo: conviene verificar la continuidad del repositorio antes de depender de él en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nkthebass/tinybrainbot-260m-a35m-base
- Modelo predecesor TinyBrainBot-360M-A75M-v6-Base: https://huggingface.co/nkthebass/tinybrainbot-360m-a75m-v6-base
- Open SLM Leaderboard (fuente de las cifras comparativas): https://huggingface.co/spaces/AxiomicLabs/Open_SLM_Leaderboard
