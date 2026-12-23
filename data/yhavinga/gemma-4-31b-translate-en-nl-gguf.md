# yhavinga/gemma-4-31b-translate-en-nl-GGUF

## Resumen

`yhavinga/gemma-4-31b-translate-en-nl-GGUF` es la version cuantizada en formato GGUF del modelo de traduccion `yhavinga/gemma-4-31b-translate-en-nl`, un ajuste fino completo y unidireccional del modelo base `google/gemma-4-31B` (30.7B parametros) especializado en traduccion de ingles a neerlandes de documentos y parrafos largos. Lo publica el usuario `yhavinga` bajo licencia Apache 2.0 y esta pensado para inferencia local en `llama.cpp` y LM Studio.

La ficha concentra el interes en su naturaleza **dual-mode**: desde un mismo archivo GGUF el modelo puede ejecutarse en Modo B (razonamiento estructurado previo a la traduccion) o Modo A (traduccion directa sin razonamiento). Las cuantizaciones sub-8-bit (`Q4_K_M`, `Q5_K_M`, `Q6_K`) se generaron con `--imatrix`, calibrado sobre pares bilingues EN→NL con 50% en cada modo, lo que permite mantener la fidelidad idiomatica del neerlandes en hardware de consumo.

Es relevante porque demuestra que una cuantizacion cuidadosamente calibrada sobre la tarea objetivo (`Q6_K`, 25,2 GB) puede acercarse a la calidad del modelo en `bfloat16` para un tarea especifica de traduccion, algo poco habitual en GGUF genericos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4); arquitectura interna exacta no disponible en la informacion proporcionada |
| Parametros totales | 30.697.345.596 (30,7B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card menciona cache KV para "contexto largo multi-parrafo" sin cifra) |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q6_K, Q8_0 (imatrix calibrada para sub-8-bit) |
| Idiomas soportados | en, nl (traduccion unidireccional en → nl) |
| Licencia | apache-2.0 (enlace a licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license) |
| Formato de pesos | GGUF (con chat_template.jinja Dual-Mode embebido en metadatos) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-31B` y fue reentrenado de extremo a extremo en todos sus 30,7B parametros por `yhavinga` para producir traduccion idiomatica de ingles a neerlandes de documentos multi-parrafo, evitando calcos sintacticos del ingles y "translationese" burocratico. La arquitectura es la transformer del Gemma 4 original; la cuantizacion GGUF se realizo con `llama.cpp` v1.0.0 (`b1b770d9`) desde el checkpoint `bfloat16`.

El entrenamiento combino multiples datasets en neerlandes y traducciones automaticas, entre ellos `yhavinga/dutch-prose-refined-bt-en-nl-gemma4`, `yhavinga/rechtspraak-bt-en-nl-gemma4`, `yhavinga/openraadsinformatie-bt-en-nl-gemma4`, `HuggingFaceFW/fineweb-2`, `Helsinki-NLP/europarl`, `Helsinki-NLP/opus_books`, `sentence-transformers/parallel-sentences-global-voices` y `yhavinga/flan-nl`. No se detallan el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo RLHF o DPO. La innovacion destacable es la calibracion imatrix sobre 64 chunks de 512 tokens de pares EN→NL dual-mode (50% Modo B, 50% Modo A) para preservar los margenes log-probabilisticos que distinguen una construccion francesa/inglesa calca de una holandesa natural.

## Capacidades

- Traduccion documental unidireccional ingles → neerlandes con preservacion de hechos, nombres, cifras, saltos de parrafo, encabezados Markdown y bloques de codigo.
- Modo dual: Modo B (plan de traduccion estructurado en neerlandes antes de traducir) y Modo A (traduccion directa sin razonamiento), seleccionables mediante el chat template embebido (`--reasoning on`/`off`).
- Traduccion de documentos multi-parrafo con calidad idiomatica proxima a nativa.
- Capacidad conversacional (etiqueta `conversational` en el Hub).
- Soporte de inferencia local via `llama.cpp` y LM Studio.
- Modelo solo texto (text-only).
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision, audio, matemeticas ni generacion de codigo como tales (el modelo puede preservar bloques de codigo al traducir, pero no se reporta generacion).

## Casos de uso

- **Traduccion de documentacion tecnica EN→NL para equipos neerlandeses**: el modelo preserva bloques de codigo, encabezados y estructura Markdown al traducir manuales o README, por lo que puede integrarse en un pipeline de traduccion continua.
- **Localizacion de contenido editorial y periodistico**: la evaluacion del autor cubre genero periodistico y ensayos, con foco en frases idiomaticas; adecuado para newsletters y articulos largos.
- **Traduccion de textos legales y administrativos neerlandeses**: los datasets de entrenamiento incluyen `rechtspraak` y `handelingen-tweede-kamer`, lo que lo hace util para documentos de gobierno y justicia.
- **Traduccion de actas municipales neerlandes (`openraadsinformatie`)**: su entrenamiento especifico en este dominio reduce errores terminologicos en textos administrativos.
- **Traduccion de prosa y narrativa larga**: `dutch-prose-refined` y `opus_books` entrenan calidad estilistica; util para editoriales que traducen ficcion EN→NL.
- **Traduccion on-premise en un portatil Apple Silicon (32–48 GB) o GPU de 24 GB**: permite traducir documentos confidenciales sin salida a la nube, ejecutando `Q4_K_M` (18,7 GB) en RTX 3090/4090 o `Q6_K` (25,2 GB) en Macs de 36 GB.
- **Traduccion por lotes mediante `llama.cpp`**: con Modo A (`--reasoning off`) se reduce la latencia frente a Modo B, utilidad para pipelines de alto volumen donde prima el rendimiento.

## Benchmarks y rendimiento

La model card reporta evaluaciones internas sobre 16×512 tokens held-out para fidelidad logit (KL divergencia frente a BF16) en Modo B y Modo A, y un benchmark de 24 documentos multi-parrafo en cuatro generos (periodismo, ensayos, prosa narrativa y dialogo) medido con chrF frente a BF16 y frente a referencia humana, ademas de un margen de estilo (31B Dutch Prose Style Margin). Los numeros concretos de esas tablas **no se incluyen en la informacion proporcionada**; no se han publicado resultados numericos de MMLU, HumanEval, GSM8K u otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- **Q4_K_M (18,7 GB)**: recomendado para GPU de 24 GB (RTX 3090/4090) y Macs con 32 GB de memoria unificada; deja ~5 GB para cache KV y razonamiento Modo B.
- **Q5_K_M (21,9 GB)**: limite superior de GPU de 24 GB (contexto moderado o KV cache cuantizada) y Macs 32–36 GB.
- **Q6_K (25,2 GB)**: punto dulce de calidad de prosa, casi BF16; requiere 32 GB VRAM (RTX 5090) o Macs de 36/48 GB.
- **Q8_0 (32,6 GB)**: cuantizacion de referencia, indistinguible de BF16; requiere GPU de 48+ GB o Mac/workstations de 64+ GB.
- **Despliegue**: compatible con `llama.cpp` v1.0.0 o superior y LM Studio; no se reportan compatibilidad con vLLM ni TGI para esta version.
- **Latencia y throughput**: no disponible en la informacion proporcionada.
- **Cabe en consumer GPU**: si (RTX 3090, 4090, 5090 y Apple Silicon de 32 GB o mas segun cuantizacion).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `yhavinga/gemma-4-31b-translate-en-nl-GGUF` | 30,7B | no disponible | Traductor EN→NL especializado, GGUF dual-mode | apache-2.0 | Hugging Face (7649 descargas) |
| `yhavinga/gemma-4-31b-translate-en-nl` (BF16) | 30,7B | no disponible | Version base sin cuantizar del mismo modelo | apache-2.0 | Hugging Face |
| `google/gemma-4-31B` | 30,7B aprox. | no disponible | Modelo generalista multilingue | Licencia Gemma 4 | Hugging Face |
| Traductores neuronales dedicados (p. ej. Helsinki-NLP OPUS) | cientos de M | limitado | Traduccion NMT clasica | varia | Hugging Face |

Las alternativas de traduccion neerlandes de gran tamano han sido ajustadas habitualmente para tareas generales; este modelo destaca por la especializacion unidireccional EN→NL, la preservacion estricta de estructura y el soporte dual-mode desde un mismo archivo.

## Limitaciones y advertencias

- **Unidireccional**: solo traduce de ingles a neerlandes; no cubre NL→EN ni otros pares.
- **Solo texto**: sin capacidad de vision, audio ni otras modalidades.
- Riesgo de alucinacion y omision de contenido en textos muy largos, aunque el modelo fue evaluado por fidelidad de hechos y estructura; cualquier dato debe validarse en documentos criticos.
- **Sesgos**: no hay analisis documentado de sesgos, pero al ser un ajuste sobre datos publicos neerlandeses (parlamento, derecho, prensa) puede heredar sesgos de esas fuentes.
- **Licencia**: el checkpoint se publica como apache-2.0, pero la model card enlaza la licencia de Gemma 4 (`ai.google.dev/gemma/docs/gemma_4_license`); conviene revisar los terminos de uso comercial del modelo base Gemma 4 antes de produccion.
- **Contexto**: aunque el modelo menciona soporte de "contexto largo multi-parrafo", no se documenta una cifra oficial de longitud de contexto; en `Q4_K_M` sobre 24 GB hay que reservar memoria para la cache KV.
- **Modo B vs Modo A**: Modo B es mas lento y consume mas tokens; para throughput alto conviene Modo A.
- **Cuantizacion sub-8-bit**: la fidelidad idiomatica decae ligeramente respecto a BF16, especialmente en Q4_K_M; para calidad editorial se recomienda Q6_K o Q8_0.

## Enlaces

- Modelo GGUF: https://huggingface.co/yhavinga/gemma-4-31b-translate-en-nl-GGUF
- Modelo base (sin cuantizar): https://huggingface.co/yhavinga/gemma-4-31b-translate-en-nl
- Modelo original Gemma 4: https://huggingface.co/google/gemma-4-31B
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset `yhavinga/dutch-prose-refined-bt-en-nl-gemma4`: https://huggingface.co/datasets/yhavinga/dutch-prose-refined-bt-en-nl-gemma4
- Dataset `yhavinga/rechtspraak-bt-en-nl-gemma4`: https://huggingface.co/datasets/yhavinga/rechtspraak-bt-en-nl-gemma4
- Dataset `yhavinga/openraadsinformatie-bt-en-nl-gemma4`: https://huggingface.co/datasets/yhavinga/openraadsinformatie-bt-en-nl-gemma4
- Dataset `yhavinga/handelingen-tweede-kamer-bt-en-nl-gemma4`: https://huggingface.co/datasets/yhavinga/handelingen-tweede-kamer-bt-en-nl-gemma4
- Dataset `HuggingFaceFW/fineweb-2`: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset `Helsinki-NLP/europarl`: https://huggingface.co/datasets/Helsinki-NLP/europarl
- Dataset `Helsinki-NLP/opus_books`: https://huggingface.co/datasets/Helsinki-NLP/opus_books
- Dataset `sentence-transformers/parallel-sentences-global-voices`: https://huggingface.co/datasets/sentence-transformers/parallel-sentences-global-voices
- Dataset `yhavinga/flan-nl`: https://huggingface.co/datasets/yhavinga/flan-nl
- Benchmark NTREX: https://huggingface.co/datasets/davidstap/NTREX
- Benchmark WMT24PP: https://huggingface.co/datasets/google/wmt24pp
- Global Voices (fuente CC BY 3.0): https://globalvoices.org/
