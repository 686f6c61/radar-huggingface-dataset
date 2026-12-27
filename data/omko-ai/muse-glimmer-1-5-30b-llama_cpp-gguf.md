# omko-ai/Muse-Glimmer-1.5-30B-llama_cpp-GGUF

## Resumen

Muse-Glimmer-1.5-30B GGUF es un conjunto de builds cuantizados en formato GGUF del modelo denso Muse-Glimmer-1.5-30B (27.854.794.240 parámetros según los metadatos del Hub), publicado por el usuario omko-ai para su ejecución en llama.cpp. El modelo original está orientado a trabajo agéntico y generación de código en entornos locales, y esta publicación se centra en ofrecer variantes de cuantización de 2, 3, 5 y 8 bits optimizadas para encajar en GPUs de consumo de 12, 16, 24, 32 y 48 GB manteniendo un contexto de 32k tokens.

La relevancia de esta ficha radica en que el autor publica métricas comparativas frente a catorce builds GGUF de terceros (magnitudedev, AtomicChat, bartowski, unsloth, ggml-org, superbolt-labs) usando dos indicadores: porcentaje de "same top token" y divergencia KL media (mean KLD) frente al modelo BF16 original, medidos sobre 373.948 tokens generados por el propio modelo a partir de 200 prompts de chat, código, uso de herramientas, matemáticas y multilingüe.

No se dispone de datos sobre la arquitectura interna del modelo base, su proceso de entrenamiento, idiomas soportados ni benchmarks de capacidad (MMLU, HumanEval, GSM8K), por lo que esos apartados se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (deducido de la descripcion "dense model"; detalles internos no disponibles) |
| Parametros totales | 27.854.794.240 (metadatos del Hub, ~27,9B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32k tokens (mencionado en las notas de medicion de las tablas) |
| Tipos de cuantizacion | GGUF: IQ2_XXS, IQ2_S, IQ2_M (referencia), IQ3_XXS, Q4_K_L/Q4_K_M (referencia), Q5_K_M, Q6_K_L (referencia), Q8_0 (26,19 GB y 34,96 GB), 2-bit, 3-bit, 5-bit, 8-bit |
| Idiomas soportados | No disponible (la model card menciona prompts multilingues en la evaluacion, sin listar idiomas) |
| Licencia | OOML (license_name: ooml, license: other) |
| Formato de pesos | GGUF (libreria gguf, runtime llama.cpp) |

Tamanos de los builds propios de Omko indicados en la model card:

| Build | Tamano | Same top token | Mean KLD | GPU objetivo |
|---|---|---|---|---|
| IQ2_XXS | 8,20 GB | 84,0% | 0,2401 | 12 GB |
| IQ2_S | 10,20 GB | 88,6% | 0,1215 | 16 GB |
| IQ3_XXS | 12,71 GB | 91,8% | 0,0779 | 16 GB (solo texto) |
| Q5_K_M | 18,19 GB | 96,7% | 0,0094 | 24 GB |
| Q8_0 | 26,19 GB | 98,7% | 0,0016 | 32 GB |
| Q8_0 (35 GB) | 34,96 GB | 99,2% | 0,0008 | 48 GB |

## Arquitectura y entrenamiento

La model card describe Muse-Glimmer-1.5-30B como un modelo denso de 30B parámetros "para trabajo agéntico y programación, construido para uso local". No se proporciona información sobre el número de capas, dimensiones ocultas, mecanismo de atención, composición del dataset de entrenamiento, número de tokens vistos ni si se aplicaron técnicas de alineación como RLHF o DPO. Tampoco se detalla qué laboratorio o entidad está detrás del identificador `meta-models`.

La innovación destacable de esta publicación no está en el modelo base, sino en el proceso de cuantización y su evaluación: el autor compara cada build con el modelo BF16 original sobre 373.948 tokens (las respuestas del propio modelo a 200 prompts de datasets públicos de chat, código, uso de herramientas, matemáticas y multilingüe). Las métricas reportadas son el porcentaje de coincidencia en el token de mayor probabilidad y la divergencia KL media. Además, las tablas asumen un presupuesto de memoria por GPU que incluye, además de los pesos, 32k tokens de contexto, un modelo draft para decodificación especulativa y, a partir de 16 GB, un codificador de visión, lo que sugiere que el modelo base podría tener capacidad multimodal, aunque no se confirma explícitamente en el texto disponible.

## Capacidades

- Generación de texto conversacional (pipeline: text-generation, tag "conversational").
- Programación y asistencia de código (descrito como modelo "for agentic work and coding").
- Uso de herramientas (tool calling): la evaluación incluye prompts de tool-use, aunque no se detalla el formato soportado.
- Razonamiento matemático: se evalúa con prompts de matemáticas, sin datos de precisión.
- Capacidad multilingüe: se mencionan prompts multilingües en la evaluación, sin lista de idiomas.
- Posible soporte multimodal (visión): las tablas de memoria contemplan un codificador de visión junto al modelo a partir de 16 GB de VRAM, aunque la model card no lo describe como capacidad oficial.
- Compatibilidad con decodificación especulativa mediante modelo draft (considerado en el cálculo de memoria por GPU).
- Compatibilidad con endpoints (tag "endpoints_compatible").
- Indicador "same top token" frente al BF16: entre 84,0% (IQ2_XXS) y 99,2% (Q8_0 de 35 GB), como medida de fidelidad de la cuantización.

## Casos de uso

- Asistencia de código en local: ejecutar el build Q5_K_M (18,19 GB) o Q8_0 (26,19 GB) en una GPU de 24-32 GB para autocompletado, generación de funciones y refactorización sin enviar código a servicios externos, con una fidelidad al modelo original del 96,7-98,7% en token top y KLD de 0,0094-0,0016.
- Agentes de múltiples pasos con uso de herramientas: el modelo está orientado a "agentic work" y la evaluación cubre prompts de tool-use; con 32k tokens de contexto puede mantener el estado de una tarea agéntica en llamadas sucesivas a herramientas.
- Despliegue en estaciones de trabajo con GPU de 12 GB: el build IQ2_XXS (8,20 GB) permite cargar el modelo con 32k de contexto y un draft model en tarjetas como la RTX 3060 de 12 GB, a costa de una fidelidad del 84,0% en token top y KLD de 0,2401.
- Servidor de inferencia con llama.cpp: integrar los GGUF en un servidor llama.cpp (endpoints compatible) para prototipos internos de chat y generación de texto en equipos sin acceso a GPUs de datacenter.
- Evaluación comparativa de cuantizaciones: usar las métricas publicadas (KLD y same top token sobre 373.948 tokens) como referencia para decidir qué build desplegar según la VRAM disponible y el error tolerable.
- Procesamiento por lotes de prompts técnicos (código, matemáticas) en una GPU de 48 GB: el build Q8_0 de 34,96 GB ofrece KLD de 0,0008 y 99,2% de coincidencia en token top, adecuado cuando se prioriza fidelidad sobre velocidad.
- Investigación sobre cuantización extrema: el conjunto de builds de 2 y 3 bits permite estudiar el impacto de cuantizaciones agresivas en un modelo de ~28B parámetros con métricas reproducibles frente al BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento son las métricas de fidelidad de cuantización del autor:

| Build (Omko) | Tamano (GB) | Same top token | Mean KLD | Alternativa comparable | Same top token / KLD |
|---|---|---|---|---|---|
| IQ2_XXS | 8,20 | 84,0% | 0,2401 | bartowski IQ2_XXS | 73,6% / 0,5577 |
| IQ2_XXS | 8,20 | 84,0% | 0,2401 | magnitudedev IQ2_XXS | 81,6% / 0,2799 |
| IQ2_S | 10,20 | 88,6% | 0,1215 | bartowski IQ2_M | 83,0% / 0,2443 |
| IQ3_XXS | 12,71 | 91,8% | 0,0779 | unsloth UD-IQ3_XXS | 94,7% / 0,0330 |
| Q5_K_M | 18,19 | 96,7% | 0,0094 | bartowski Q4_K_L | 95,1% / 0,0198 |
| Q5_K_M | 18,19 | 96,7% | 0,0094 | ggml-org Q4_K_M | 94,3% / 0,0262 |
| Q8_0 | 26,19 | 98,7% | 0,0016 | bartowski Q6_K_L | 98,2% / 0,0028 |
| Q8_0 (35 GB) | 34,96 | 99,2% | 0,0008 | unsloth Q8_0 | 98,9% / 0,0015 |

Caveat: las métricas se midieron en llama.cpp comparando cada build con el BF16 original, con prompts del propio modelo; no representan calidad absoluta de la tarea.

## Requisitos de hardware

- VRAM estimada (pesos + 32k de contexto + draft model; con visión a partir de 16 GB):
  - 12 GB: IQ2_XXS (8,20 GB de pesos).
  - 16 GB: IQ2_S (10,20 GB) o IQ3_XXS (12,71 GB, en modo solo texto).
  - 24 GB: Q5_K_M (18,19 GB).
  - 32 GB: Q8_0 (26,19 GB).
  - 48 GB: Q8_0 de 35 GB (34,96 GB).
- GPUs recomendadas por presupuesto: GPUs de 12 GB (p. ej., RTX 3060 12 GB, RTX 4070) para 2 bits; 16 GB (RTX 4060 Ti 16 GB, RTX 4080) para 2-3 bits; 24 GB (RTX 4090, RTX 3090) para 5 bits; 32 GB (RTX 5090) para 8 bits; 48 GB (A6000, L40S, A40) para Q8_0 de 35 GB. No se mencionan A100 ni H100 en la información disponible.
- Cabe en GPU de consumo: sí, desde el build IQ2_XXS en tarjetas de 12 GB hasta Q8_0 en tarjetas de 32 GB.
- Opciones de despliegue: llama.cpp (runtime principal, tag "llama.cpp"), endpoints compatibles (tag "endpoints_compatible"). No se mencionan vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables de otro autor para el modelo base (arquitectura, entrenamiento y benchmarks de capacidad). La comparación posible es entre builds cuantizados de terceros del mismo modelo:

| Aspecto | Omko (esta publicación) | bartowski | unsloth | magnitudedev / AtomicChat / ggml-org / superbolt-labs |
|---|---|---|---|---|
| Modelo base | Muse-Glimmer-1.5-30B | Muse-Glimmer-1.5-30B | Muse-Glimmer-1.5-30B | Muse-Glimmer-1.5-30B |
| Builds propios evaluados | IQ2_XXS, IQ2_S, IQ3_XXS, Q5_K_M, Q8_0, Q8_0 (35 GB) | IQ2_XXS, IQ2_M, Q4_K_L, Q6_K_L | UD-IQ2_XXS, UD-IQ3_XXS, UD-Q5_K_M, UD-Q6_K_XL, Q8_0 | IQ2_XS (AtomicChat), IQ3_XXS (AtomicChat), Q4_K_M (ggml-org), IQ2_XXS (magnitudedev), SB-Q6_K_XL (superbolt-labs) |
| Tamano 12 GB (IQ2_XXS) | 8,20 GB / 84,0% / KLD 0,2401 | 8,92 GB / 73,6% / KLD 0,5577 | No aplica en esa tabla | 8,63 GB / 81,6% / KLD 0,2799 (magnitudedev) |
| Tamano 24 GB (≈18-19 GB) | Q5_K_M: 18,19 GB / 96,7% / KLD 0,0094 | Q4_K_L: 18,30 GB / 95,1% / KLD 0,0198 | UD-Q5_K_M: 19,19 GB / 97,3% / KLD 0,0061 | Q4_K_M (ggml-org): 19,25 GB / 94,3% / KLD 0,0262 |
| Tamano 32 GB (≈26 GB) | Q8_0: 26,19 GB / 98,7% / KLD 0,0016 | Q6_K_L: 24,07 GB / 98,2% / KLD 0,0028 | UD-Q6_K_XL: 26,25 GB / 98,5% / KLD 0,0018 | SB-Q6_K_XL: 26,62 GB / 98,3% / KLD 0,0024 |
| Licencia | OOML | No disponible en esta informacion | No disponible en esta informacion | No disponible en esta informacion |

El dato de mayor interes es que, en la tabla de 12 GB, el build IQ2_XXS de Omko ocupa menos espacio (8,20 GB frente a 8,63-8,92 GB) y obtiene mejor KLD (0,2401) que las alternativas evaluadas; en la de 16 GB, en cambio, unsloth UD-IQ2_XXS reporta mejor fidelidad (89,6% / 0,0941) sin encajar en la VRAM con el margen asumido.

## Limitaciones y advertencias

- Sesgos: no disponibles; la model card no describe sesgos conocidos del modelo base ni de los builds cuantizados.
- Alucinación: sin datos específicos; la cuantización a 2 y 3 bits degrada la fidelidad (KLD de 0,2401 en IQ2_XXS y 0,0779 en IQ3_XXS frente a 0,0016 en Q8_0), lo que en la práctica aumenta el riesgo de salidas erróneas en cuantizaciones bajas.
- Contexto: 32k tokens según las notas de medición; no se especifica si el modelo soporta contextos mayores.
- Idioma: no se confirma el soporte de castellano; la evaluación incluye prompts multilingües sin detallar idiomas.
- Licencia: OOML (license: other), con archivo LICENSE referenciado en el repositorio; no se detallan en la información disponible las restricciones para uso comercial, por lo que debe revisarse el texto completo de la licencia antes de usar en producción.
- Multimodalidad: la mención al codificador de visión en el cálculo de memoria sugiere capacidad de visión en el modelo base, pero no se documenta cómo activarla ni qué formatos soporta.
- Estado del repositorio: el modelo se creó el 21 de diciembre de 2026 y se actualizó el 27 de diciembre de 2026; solo tiene 2 likes, por lo que la validación de la comunidad es escasa.
- Tamaño del repositorio: 116,9 GB en total, lo que implica descargar todos los builds si se clona completo; conviene descargar solo el archivo del build deseado.
- Producción: las métricas de "same top token" y KLD miden proximidad al BF16, no calidad de tarea; no sustituyen a una evaluación con benchmarks propios del caso de uso.
- Reproducción de benchmarks: las cifras provienen únicamente del autor; no hay verificación independiente en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/omko-ai/Muse-Glimmer-1.5-30B-llama_cpp-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Proyecto llama.cpp: https://github.com/ggml-org/llama.cpp
- Licencia (archivo LICENSE del repositorio): https://huggingface.co/omko-ai/Muse-Glimmer-1.5-30B-llama_cpp-GGUF/blob/main/LICENSE
- No se han encontrado papers, blogs, demos ni repositorios adicionales en la información disponible.
