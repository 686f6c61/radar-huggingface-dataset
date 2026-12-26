# yhavinga/gemma-4-31b-translate-en-nl-GGUF

## Resumen

`gemma-4-31b-translate-en-nl-GGUF` es la versión cuantizada en formato GGUF del modelo `yhavinga/gemma-4-31b-translate-en-nl`, un traductor unidireccional inglés→neerlandés derivado de `google/gemma-4-31B`. Lo publica el usuario yhavinga el 20 de diciembre de 2026 y está pensado para inferencia local con llama.cpp y LM Studio, con cuantizaciones calibradas mediante matriz de importancia (imatrix) en Q4_K_M, Q5_K_M, Q6_K y Q8_0.

El modelo base fue ajustado de extremo a extremo sobre los 30,7 mil millones de parámetros del modelo de lenguaje de Gemma 4 para producir neerlandés idiomático, evitando calcos sintácticos del inglés y "traduccionés" burocrático simplificado, preservando hechos, nombres, números, saltos de párrafo, encabezados Markdown y bloques de código delimitados. El GGUF conserva la plantilla de chat en modo dual de Gemma 4 en sus metadatos, de modo que el mismo archivo permite traducción rápida sin pensamiento (modo A, `--reasoning off`) o un plan de traducción en neerlandés de unas 90 palabras inspeccionable antes de traducir (modo B, `--reasoning on`).

Es relevante ahora porque ofrece una alternativa de traducción especializada, de tamaño medio-grande y de licencia permisiva, ejecutable en GPU de consumo de 24 GB (RTX 3090/4090) o Macs de 32 GB, con datos de fidelidad frente a BF16 publicados por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformador de Gemma 4 (no disponible el detalle interno de capas y atención) |
| Parametros totales | 30.697.345.596 (~30,7 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q6_K, Q8_0 (con imatrix para las tres primeras); BF16 en el modelo base |
| Idiomas soportados | Inglés y neerlandés (traducción unidireccional en → nl) |
| Licencia | Apache 2.0 (enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | GGUF (texto), con `chat_template.jinja` dual-mode incrustada en metadatos; BF16 en el modelo base |

## Arquitectura y entrenamiento

El modelo se deriva de `google/gemma-4-31B` mediante ajuste completo de todos los parámetros del modelo de lenguaje en un dominio de traducción inglés→neerlandés. Es un modelo solo de texto; el GGUF se convirtió desde el checkpoint en `bfloat16` con `llama.cpp` v1.0.0 (commit b1b770d9).

Las cuantizaciones por debajo de 8 bits se generaron con `llama-quantize` y `--imatrix gemma-4-31b-translate-en-nl.imatrix`, una matriz de importancia calibrada sobre 64 fragmentos de 512 tokens de pares bilingües en→nl en modo dual (50 % modo B y 50 % modo A) tomados de los splits públicos de entrenamiento de `dutch-prose-refined-bt-en-nl-gemma4`, `rechtspraak-bt-en-nl-gemma4` y `openraadsinformatie-bt-en-nl-gemma4`. Los conjuntos de datos declarados incluyen, además, `handelingen-tweede-kamer-bt-en-nl-gemma4`, `fineweb-2`, `dutch-handelingen-modern`, `europarl`, `opus_books`, `parallel-sentences-global-voices` y `flan-nl`. No se especifican en la información disponible el número de tokens de entrenamiento, si hubo RLHF o DPO ni detalles de la arquitectura interna más allá de la procedencia de Gemma 4.

El autor destaca que la fidelidad idiomática depende de márgenes de log-probabilidad de entre 0,1 y 0,4 nats entre un calco literal del inglés y una construcción natural en neerlandés, razón por la cual documenta la fidelidad de cada cuantización frente al modelo BF16 en la tarea objetivo, en lugar de centrarse únicamente en la perplejidad genérica.

## Capacidades

- Traducción unidireccional inglés→neerlandés de documentos y textos de varios párrafos.
- Modo dual en una misma plantilla: modo A (sin razonamiento, traducción rápida y mayor precisión global según el autor) y modo B (plan de traducción en neerlandés de unas 90 palabras antes de traducir, inspeccionable).
- Preservación de estructura: hechos, nombres propios, números, saltos de párrafo, encabezados Markdown y bloques de código delimitados.
- Registro idiomático: evita calcos de orden de cláusulas del inglés y lo que el autor llama "traduccionés burocrática B1".
- Inferencia local con llama.cpp y LM Studio; compatibilidad con endpoints declarada en el Hub.
- No se declara soporte de tool calling, function calling, agentes, visión ni audio en la información disponible.
- Capacidades multilingües limitadas a la pareja inglés-neerlandés.

## Casos de uso

- Traducción de documentación técnica en markdown: el modelo conserva encabezados y bloques de código, por lo que puede traducir README y guías de inglés a neerlandés manteniendo la estructura sin post-procesado manual.
- Localización de contenido editorial en lote: artículos de noticias, ensayos y prosa narrativa de varios párrafos, con registro natural en neerlandés gracias al ajuste contra prosa y libros paralelos.
- Traducción de expedientes judiciales y actas administrativas: la mezcla de datos de rechtspraak, openraadsinformatie y Handelingen de la Segunda Cámara apunta a registros legales y parlamentarios; útil para despachos y administraciones que traducen documentos políticos-legal.
- Traducción de documentación médica o técnica con fidelidades de datos: al preservar números y nombres, puede usarse en fichas de producto e informes científicos que no pueden alterar cifras.
- Asistencia a traductores humanos en bucle de revisión: el modo B expone un plan de traducción en neerlandés que el revisor puede inspeccionar antes de aceptar el texto final, útil en flujos de traducción asistida.
- Servicios en local por privacidad de datos: al ejecutarse en llama.cpp sobre GPU de 24 GB, organizaciones que no pueden enviar documentos legales o médicos a API externas obtienen traducción de calidad cercana a BF16 con Q6_K.
- Despliegue de servicio con vLLM/LM Studio compatible con el protocolo de chat de Gemma: permite integrarlo en aplicaciones de mensajería o CMS mediante API conversacional local.

## Benchmarks y rendimiento

El autor publica dos evaluaciones cuantitativas, pero en los datos proporcionados no se muestran las tablas numéricas completas (solo las descripciones metodológicas):

- Fidelidad intrínseca (`llama-perplexity --kl-divergence`, 16 × 512 tokens de secuencias en→nl en modo dual): perplejidad objetivo, divergencia KL media por token entre BF16 y cada cuantización, y acuerdo top-1 greedy. Resultados numéricos no disponibles en la información proporcionada.
- Calidad de traducción de extremo a extremo (`n = 24` documentos estratificados en cuatro géneros —periodismo, ensayo expositivo, narrativa y diálogo—, muestreados de un benchmark retenido de 250 documentos construido a partir de NTREX-128, wmt24pp, Global Voices y escenas propias, descontaminado frente a FLORES, europarl posterior a 2004 y opus_books): `chrF` frente a BF16 (fidelidad superficial) y `chrF` frente a referencia humana, con decodificación greedy (temperatura 0) en modo A y modo B. Resultados numéricos no disponibles en la información proporcionada.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, WMT-ESA numéricos) en la información disponible.

## Requisitos de hardware

- VRAM y tamaños de archivo: Q4_K_M 18,7 GB; Q5_K_M 21,9 GB; Q6_K 25,2 GB; Q8_0 32,6 GB; más un archivo `.imatrix` de 27,5 MB.
- Q4_K_M: recomendado para GPU con 24 GB de VRAM (RTX 3090 / RTX 4090) y Macs de 32 GB; deja unos 5 GB para caché KV de contexto largo y razonamiento en modo B.
- Q5_K_M: cerca del techo de 24 GB de VRAM (contexto moderado o caché KV cuantizada) y para Macs Apple Silicon de 32-36 GB de memoria unificada.
- Q6_K: considerado por el autor como el punto dulce de calidad de prosa, fidelidad casi BF16; pensado para GPU de 32 GB (RTX 5090) y Macs de 36/48 GB.
- Q8_0: cuantización local de referencia, prácticamente indistinguible de BF16; requiere GPU de 48 GB o más y Macs o estaciones de trabajo con 64 GB o más.
- Opciones de despliegue: llama.cpp, LM Studio, compatibilidad con endpoints declarada; no se menciona vLLM ni TGI en la información.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad en la información |
|---|---|---|---|---|---|
| `yhavinga/gemma-4-31b-translate-en-nl-GGUF` | 30,7 B | no disponible | Traducción en→nl, GGUF con imatrix | Apache 2.0 | Hugging Face, 9.551 descargas |
| `yhavinga/gemma-4-31b-translate-en-nl` (base) | 30,7 B | no disponible | Mismo modelo en BF16 | Apache 2.0 | Hugging Face |
| `google/gemma-4-31B` | 31 B aprox. | no disponible | Modelo generalista base | Licencia Gemma 4 | Hugging Face |
| `Helsinki-NLP/opus_books` (dato del dataset, no comparable directo) | no disponible | no disponible | Traducción paralela de libros | no disponible | Hugging Face |

Las alternativas directas de traducción inglés-neerlandés específicas de igual tamaño no se detallan en la información urbana proporcionada; los únicos modelos comparables identificados son el modelo base sin cuantizar y el Gemma 4-31B original.

## Limitaciones y advertencias

- Traducción unidireccional: no se declara capacidad nl→en ni de traducción a otros idiomas.
- Modelo solo de texto; no admite imagen, audio ni modalidad multimodal pese a la familia Gemma 4.
- Riesgo de alucinación no cuantificado: aunque el modelo se entrena para preservar hechos y números, la información no incluye métricas de fidelidad factual (por ejemplo, tasas de error en nombres o cifras).
- Las cuantizaciones Q4_K_M y menores pueden alterar decisiones léxicas idiomáticas que dependen de márgenes de log-probabilidad pequeños (0,1-0,4 nats); el autor recomienda Q6_K o Q8_0 para máxima fidelidad de prosa.
- La licencia del repositorio es Apache 2.0, pero el enlace de licencia apunta a la licencia de Gemma 4 de Google (`ai.google.dev/gemma/docs/gemma_4_license`); conviene verificar términos de uso comercial en función de dicha licencia.
- No se documentan sesgos lingüísticos; el rendimiento en neerlandés de Bélgica (flamenco) o registros informales frente a los formales puede variar y no está medido.
- Longitud máxima de contexto no disponible: en configuraciones de GPU de 24 GB el contexto utilizable está limitado por la caché KV, no por el archivo GGUF.
- El modo B requiere más tokens de generación y puede agotar presupuestos de contexto en entradas muy largas.

## Enlaces

- Página del repositorio en Hugging Face: https://huggingface.co/yhavinga/gemma-4-31b-translate-en-nl-GGUF
- Modelo base sin cuantizar: https://huggingface.co/yhavinga/gemma-4-31b-translate-en-nl
- Modelo original de Google: https://huggingface.co/google/gemma-4-31B
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Datasets de calibración y entrenamiento: `yhavinga/dutch-prose-refined-bt-en-nl-gemma4`, `yhavinga/handelingen-tweede-kamer-bt-en-nl-gemma4`, `yhavinga/rechtspraak-bt-en-nl-gemma4`, `yhavinga/openraadsinformatie-bt-en-nl-gemma4`, `HuggingFaceFW/fineweb-2`, `yhavinga/dutch-handelingen-modern`, `Helsinki-NLP/europarl`, `Helsinki-NLP/opus_books`, `sentence-transformers/parallel-sentences-global-voices`, `yhavinga/flan-nl`
- Benchmark de evaluación citado: `davidstap/NTREX` (NTREX-128), `google/wmt24pp`, Global Voices (`sentence-transformers/parallel-sentences-global-voices`), `facebook/flores` (descontaminación) — enlaces de datasets directamente en Hugging Face
