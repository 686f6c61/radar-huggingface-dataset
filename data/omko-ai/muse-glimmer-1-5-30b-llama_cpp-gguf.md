# omko-ai/Muse-Glimmer-1.5-30B-llama_cpp-GGUF

## Resumen

Muse-Glimmer-1.5-30B-llama_cpp-GGUF es un conjunto de builds cuantizados en formato GGUF del modelo base meta-models/Muse-Glimmer-1.5-30B, publicado por el usuario omko-ai. El modelo original es un modelo denso de aproximadamente 27,85 mil millones de parametros, orientado a trabajo agéntico y generación de código para ejecución local. Esta ficha cubre específicamente las versiones cuantizadas para llama.cpp, no el modelo BF16 original.

La relevancia de este repositorio radica en su propuesta de cuantización con comparativa publicada frente a trece builds de terceros (bartowski, unsloth, magnitudedev, AtomicChat, ggml-org y superbolt-labs). El autor reporta métricas de fidelidad frente al modelo BF16 original (same top token y mean KLD) sobre 373.948 tokens, con variantes diseñadas para encajar en GPUs de 12, 16, 24, 32 y 48 GB.

El repositorio ocupa 102,4 GB y contiene builds de 2, 5 y 8 bits (etiquetados como 2-bit, 5-bit y 8-bit). La licencia es OOML ("other") y no se especifican los idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el modelo base se describe como denso) |
| Parametros totales | 27.854.794.240 (~27,85 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (en la comparativa se menciona una ventana de 32k tokens como referencia de consumo de memoria) |
| Tipos de cuantizacion | IQ2_XXS, IQ2_S, Q5_K_M, Q8_0, Q8_0 35 GB (patrón de nombres: IQ2_XXS, IQ2_S, Q5_K_M, Q8_0) |
| Idiomas soportados | No disponible |
| Licencia | OOML (categoría "other", enlace a LICENSE en el repo) |
| Formato de pesos | GGUF (librería gguf, runtime llama.cpp) |

## Arquitectura y entrenamiento

El repositorio no documenta detalles de la arquitectura del modelo base ni de su proceso de entrenamiento: solo se indica que Meta-Models Muse-Glimmer-1.5-30B es un modelo denso de 30B orientado a tareas agénticas y de código para uso local. No hay información disponible sobre número de tokens de entrenamiento, composición del dataset, técnicas de alineación (RLHF, DPO) ni innovaciones técnicas del modelo original.

Lo que sí se documenta es el proceso de cuantización: el autor comparó cada build cuantizado con el modelo BF16 original utilizando 373.948 tokens generados por el propio modelo original ante 200 prompts de datasets públicos de chat, código, tool-use, matemáticas y multilingüismo (ninguno usado en la creación de los builds). Las métricas empleadas son "same top token" (frecuencia con la que el build elige el mismo siguiente token que el original) y "mean KLD" (divergencia de las 1.024 probabilidades más probables del original; menor es mejor). Los builds propios ejecutaron con el mismo binario de llama.cpp y los mismos ajustes que los builds de terceros comparados.

## Capacidades

- Generación de texto conversacional (pipeline text-generation, tag "conversational").
- Generación de código y trabajo agéntico, según la descripción del modelo base.
- Tool-use y prompts de herramienta evaluados en el conjunto de calibración (se mencionan datasets de tool-use en la metodología de medición).
- Capacidades de agente y trabajo multi-paso, mencionadas explícitamente como objetivos del modelo base ("agentic work and coding"); la tabla de 48 GB indica que los builds se midieron con "a draft model for speculative decoding".
- Decodificación especulativa soportada por el runtime, ya que el autor la incluye en el presupuesto de memoria de sus builds.
- Entrada multimodal potencial: el autor menciona que desde 16 GB los builds se dimensionan incluyendo un "vision encoder" en el presupuesto de memoria, lo que sugiere soporte de visión por parte del modelo base, aunque no se documentan detalles.
- Capacidades multilingües: no disponible (los idiomas no están listados; solo se mencionan datasets multilingües en la calibración).

## Casos de uso

- Asistente de código en local: el modelo está orientado a coding según la descripción del modelo base y la cuantización GGUF permite ejecutarlo en estaciones de trabajo sin GPU de datacenter. Con el build Q5_K_M (18,19 GB, KLD 0,0094) se obtiene una fidelidad cercana al BF16 en una GPU de 24 GB.
- Agente de terminal y autonomía multi-paso: el autor midió la tabla de 48 GB sobre respuestas del original a 50 prompts "mostly agent and terminal work", lo que indica que el modelo base está pensado para flujos agénticos; el build Q8_0 de 35 GB ofrece 99,2% de same top token para pipelines de agente donde la fiabilidad importa.
- Despliegue en equipos con 12 GB de VRAM: el build IQ2_XXS ocupa 8,20 GB y reporta 84% de same top token con KLD 0,2401, lo que permite prototipado local de chat y generación de código en GPUs tipo RTX 3060 12 GB o RTX 4070.
- Inferencia con contexto largo sobre 16 GB: el build IQ2_S (10,20 GB) está dimensionado para una GPU de 16 GB con ventana de 32k tokens, modelo draft de decodificación especulativa y codificador de visión incluidos en el presupuesto.
- Integración en pipelines de CI/CD o herramientas de desarrollo: el formato GGUF con runtime llama.cpp y la etiqueta endpoints-compatible del repo permiten servir el modelo mediante un endpoint HTTP alineado con la API de OpenAI, encajando en herramientas de revisión de código o generación de tests sin infraestructura propietaria.
- Aplicaciones con restricciones de soberanía de datos: al ejecutarse íntegramente en local con llama.cpp, el modelo no requiere enviar prompts a servicios externos, lo que resulta adecuado para entornos con requisitos de privacidad, siempre que la licencia OOML lo permita (debe revisarse el archivo LICENSE).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La única información cuantitativa son las métricas de fidelidad de cuantización frente al modelo BF16 original:

| Grupo (presupuesto de GPU) | Build | Tamano (GB) | Same top token | Mean KLD |
|---|---|---|---|---|
| 12 GB | Omko IQ2_XXS | 8,20 | 84,0% | 0,2401 |
| 12 GB | magnitudedev IQ2_XXS | 8,63 | 81,6% | 0,2799 |
| 12 GB | AtomicChat IQ2_XS | 8,71 | 76,5% | 0,4474 |
| 12 GB | bartowski IQ2_XXS | 8,92 | 73,6% | 0,5577 |
| 16 GB | Omko IQ2_S | 10,20 | 88,6% | 0,1215 |
| 16 GB | unsloth UD-IQ2_XXS | 10,74 | 89,6% | 0,0941 |
| 16 GB | bartowski IQ2_M | 10,66 | 83,0% | 0,2443 |
| 16 GB | AtomicChat IQ3_XXS | 11,14 | 86,3% | 0,1565 |
| 24 GB | Omko Q5_K_M | 18,19 | 96,7% | 0,0094 |
| 24 GB | unsloth UD-Q5_K_M | 19,19 | 97,3% | 0,0061 |
| 24 GB | bartowski Q4_K_L | 18,30 | 95,1% | 0,0198 |
| 24 GB | ggml-org Q4_K_M | 19,25 | 94,3% | 0,0262 |
| 32 GB | Omko Q8_0 | 26,19 | 98,7% | 0,0016 |
| 32 GB | unsloth UD-Q6_K_XL | 26,25 | 98,5% | 0,0018 |
| 32 GB | superbolt-labs SB-Q6_K_XL | 26,62 | 98,3% | 0,0024 |
| 32 GB | bartowski Q6_K_L | 24,07 | 98,2% | 0,0028 |
| 48 GB | Omko Q8_0 35 GB | 34,96 | 99,2% | 0,0008 |
| 48 GB | unsloth Q8_0 | 29,61 | 98,9% | 0,0015 |
| 48 GB | unsloth UD-Q6_K_XL | 26,25 | 98,7% | 0,0018 |

Notas de la medición publicadas por el autor: cada tabla corresponde a un tamaño de GPU y sus builds caben en memoria junto a 32k tokens de contexto, un modelo draft para decodificación especulativa y, desde 16 GB, un codificador de visión. Los builds marcados con daga no caben en esa configuración y se muestran solo como referencia. La tabla de 48 GB se midió sobre texto distinto (47.886 tokens de 50 prompts, mayoritariamente de agente y terminal), por lo que sus filas solo son comparables entre sí.

## Requisitos de hardware

- 12 GB de VRAM: build IQ2_XXS de 8,20 GB, dimensionado para contextos de 32k tokens con modelo draft de decodificación especulativa.
- 16 GB de VRAM: build IQ2_S de 10,20 GB, con margen para 32k tokens de contexto, modelo draft y codificador de visión.
- 24 GB de VRAM: build Q5_K_M de 18,19 GB, con 32k tokens de contexto, draft y codificador de visión. GPUs equivalentes: RTX 4090, RTX 3090, A5000.
- 32 GB de VRAM: build Q8_0 de 26,19 GB.
- 48 GB de VRAM: build Q8_0 de 34,96 GB, medido sobre prompts de agente y terminal.
- GPUs de datacenter: el repositorio no recomienda modelos concretos como A100 o H100; el build Q8_0 de 35 GB cabe en GPUs de 48 GB como A6000, L40S o A100 80 GB.
- Cabe en GPU de consumidor: sí, desde 12 GB (IQ2_XXS) y 16 GB (IQ2_S); para una RTX 4090 de 24 GB la opción recomendada es Q5_K_M.
- Opciones de despliegue: llama.cpp como runtime principal; el repo está etiquetado como endpoints-compatible, lo que indica compatibilidad con servicios de tipo endpoint HTTP estilo OpenAI. No se documentan otras opciones como vLLM, Ollama o TGI (los ficheros GGUF son compatibles con los runtimes que los soporten, pero el autor no lo confirma).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay datos de modelos comparables a nivel de calidad (benchmarks) en la información disponible. La comparativa que sí se publica es entre builds cuantizados del mismo modelo base:

| Aspecto | Omko GGUF (este repo) | Builds de terceros (bartowski, unsloth, AtomicChat, magnitudedev, ggml-org, superbolt-labs) |
|---|---|---|
| Modelo base | Muse-Glimmer-1.5-30B | Mismo modelo base |
| Formatos | IQ2_XXS, IQ2_S, Q5_K_M, Q8_0 | Variados (IQ2, Q3, Q4, Q5, Q6, Q8 y variantes UD) |
| Tamaños | 8,20 a 34,96 GB | 8,63 a 29,61 GB |
| Fidelidad (same top token) | 84,0% a 99,2% | 73,6% a 98,9% |
| Licencia | OOML (depende del modelo base) | Depende de la licencia del modelo base |

En el grupo de 12 GB, el build Omko IQ2_XXS obtiene el mejor same top token (84,0%) y el menor KLD (0,2401) frente a los tres builds de terceros. En el grupo de 16 GB, unsloth UD-IQ2_XXS supera al build Omko IQ2_S (89,6% frente a 88,6%). En 24 GB, unsloth UD-Q5_K_M supera ligeramente a Omko Q5_K_M (97,3% frente a 96,7%). En 32 y 48 GB, Omko Q8_0 lidera en ambas métricas.

## Limitaciones y advertencias

- El modelo base se describe como denso de 30B, por lo que el coste de inferencia no se reduce mediante activación dispersa: incluso el build de 8 GB requiere cargar 8,20 GB de pesos más contexto y buffers.
- Los builds de 2 bits (IQ2_XXS, IQ2_S) tienen pérdida de fidelidad significativa frente al BF16: 84,0% y 88,6% de same top token con KLD de 0,2401 y 0,1215 respectivamente; para tareas de código o agente con precisión requerida se recomiendan builds de 5 u 8 bits.
- Las métricas de fidelidad son proxies de la calidad de cuantización, no benchmarks de capacidad: no hay datos de MMLU, HumanEval, GSM8K ni similares que permitan evaluar si el modelo sirve para una tarea concreta.
- Los idiomas soportados no están documentados; la única referencia multilingüe es la inclusión de datasets multilingües en el conjunto de calibración.
- La licencia es OOML ("other"): antes de un uso comercial es imprescindible revisar el archivo LICENSE del repositorio y, potencialmente, la licencia del modelo base meta-models/Muse-Glimmer-1.5-30B, porque los términos no aparecen resumidos en la información disponible.
- Riesgo de alucinación: no disponible en la información proporcionada; no se mencionan evaluaciones de factualidad ni tasas de alucinación.
- Las comparativas de tamaño y fidelidad dependen del texto de calibración: el propio autor advierte que el KLD depende del texto y que solo deben compararse builds dentro de la misma columna, no entre tablas.
- El repositorio ocupa 102,4 GB, lo que implica un coste de descarga y almacenamiento considerable si se eligen varios builds.
- Las métricas de la tabla de 48 GB se midieron sobre un conjunto de texto distinto al del resto, por lo que no son directamente comparables con las tablas de 12 a 32 GB.
- La etiqueta "endpoints_compatible" indica compatibilidad de endpoint, pero el autor no documenta configuración de servidor, concurrencia ni rendimiento en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/omko-ai/Muse-Glimmer-1.5-30B-llama_cpp-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Runtime llama.cpp: https://github.com/ggml-org/llama.cpp
- Licencia OOML: archivo LICENSE en el repositorio (`license_link: LICENSE`, no se ha proporcionado URL directa)
- Paper, blog, demo o repositorio adicional: no disponibles en la información proporcionada
