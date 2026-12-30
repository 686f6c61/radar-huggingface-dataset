# sulabhkatiyar/en-indic-translate-4b-GGUF

## Resumen
`sulabhkatiyar/en-indic-translate-4b-GGUF` es el conjunto de builds GGUF del modelo de traducción `sulabhkatiyar/en-indic-translate-4b`, un fine-tune de `google/gemma-4-E4B-it` especializado en traducir documentos completos del inglés a 11 lenguas índicas: assamés, bengalí, guyaratí, hindi, canarés, malayalam, maratí, oriya, panyabí, tamil y telugu. El autor, sulabhkatiyar, publica el repositorio como cuantizaciones para llama.cpp y los runtimes que lo integran (`llama-server`, `llama-cli`, LM Studio y cargadores compatibles con Ollama).

El modelo está orientado a traducción documental y no a frases sueltas: textos largos con estructura densa, encabezados de sección, código cercado y matemáticas en LaTeX que deben preservarse. La arquitectura del modelo base corresponde a Gemma 4 E4B (etiquetado como «gemma4»), con 7.518.069.290 parámetros según los metadatos del Hub.

Su relevancia reside en la evaluación publicada: los tres ficheros GGUF (Q8_0, Q5_K_M, Q4_K_M) se compararon contra el build F16 de referencia sobre un conjunto de 100 documentos en 11 idiomas, midiendo chrF++, spBLEU, documentos degenerados en bucles de repetición y corrección de escritura destino. Q8_0 es el único reconocido como equivalente a F16 (−0.01 chrF++ en 98 documentos limpios, 0 de 100 degenerados). Licencia Apache 2.0 y 707 descargas en el momento de la consulta.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer del modelo base Gemma 4 E4B (tag `gemma4`), sin detalles adicionales publicados |
| Parametros totales | 7.518.069.290 según metadatos del Hub (nombre del repositorio: 4b) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q5_K_M, Q4_K_M (GGUF) |
| Idiomas soportados | en, as, bn, gu, hi, kn, ml, mr, or, pa, ta, te (traducción EN → 11 lenguas índicas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); pesos sin cuantizar en el repositorio base `sulabhkatiyar/en-indic-translate-4b` |

Detalle de los ficheros publicados:

| Fichero | Tamaño | Compresión vs F16 |
|---|---:|---:|
| `en-indic-translate-4b-Q8_0.gguf` | 7.480 GiB (8.031.224.320 B) | 1,874× |
| `en-indic-translate-4b-Q5_K_M.gguf` | 5.367 GiB (5.762.896.384 B) | 2,612× |
| `en-indic-translate-4b-Q4_K_M.gguf` | 4.969 GiB (5.335.273.984 B) | 2,821× |

Hashes SHA-256 publicados en la model card:

- `fb317572cae888e09659046b9b028de055ae9d47f873d2031dcceb7958f7a387` — Q8_0
- `136a68096c598ec0925b36d3f09e8f0c174f6c7ab9e5ff2fc98ad03f79391295` — Q5_K_M
- `d1be705ef5b69f8311628ec999394031a25dd5a0c8a7e3ec2979dfb444730698` — Q4_K_M

## Arquitectura y entrenamiento
El repositorio es una cuantización GGUF (`base_model_relation: quantized`) de `sulabhkatiyar/en-indic-translate-4b`, que a su vez es un fine-tune de `google/gemma-4-E4B-it`. La model card no detalla la arquitectura interna del modelo base, la composición del dataset de fine-tuning, ni si se aplicaron RLHF o DPO; únicamente documenta la arquitectura de referencia Gemma 4 E4B mediante el tag `gemma4` y el número total de parámetros (7.518.069.290).

Técnicamente lo destacable es la intención de preservar estructura: la model card describe el modelo como orientado a documentos con LaTeX, encabezados y código cercado que deben permanecer intactos, y destaca un problema real de las cuantizaciones agresivas en tareas de generación larga: los bucles de repetición (degeneraciones). La evaluación reporta que los detectores de degeneración no produjeron falsos positivos sobre 380 documentos completados entre las cuatro variantes, y que Q8_0 corrigió los dos bucles en los que cayó el propio F16.

## Capacidades
- Traducción documento a documento de inglés a 11 lenguas índicas: assamés (as), bengalí (bn), guyaratí (gu), hindi (hi), canarés (kn), malayalam (ml), maratí (mr), oriya (or), panyabí (pa), tamil (ta) y telugu (te).
- Generación de texto como pipeline `text-generation`, con salida en la escritura destino solicitada.
- Preservación de LaTeX matemático, títulos de sección y bloques de código cercados durante la traducción.
- Tratamiento de documentos largos completos, no solo frases aisladas.
- Ejecución mediante llama.cpp y runtimes compatibles (llama-server, llama-cli, LM Studio, cargadores compatibles con Ollama).
- Compatible con endpoints de Hugging Face (etiqueta `endpoints_compatible`).
- No se documenta soporte de tool calling, agentes, visión, audio ni modo de razonamiento.

## Casos de uso
- Traducción de documentación técnica de proyectos open source: el modelo preserva bloques de código y LaTeX en documentos con estructura densa, por lo que se puede aplicar a READMEs, wikis y guías de referencia sin romper ejemplos ni fórmulas.
- Localización de artículos científicos en inglés con fórmulas matemáticas: los resultados del conjunto de evaluación incluyen documentos con LaTeX y numerales, y la métrica de escritura destino sugiere que el modelo mantiene la escritura correcta salvo caso puntual documentado.
- Traducción de documentación regulatoria o gubernamental en bengalí, hindi, tamil o telugu: procesos por lotes mediante `llama-server` o un script con llama.cpp, con Q8_0 como configuración por defecto.
- Pipelines editoriales multilingües: generación automática de versiones en 11 idiomas de un mismo documento en inglés, comparando chrF++ contra referencias para control de calidad.
- Despliegue local en portátil o estación de trabajo con GPU de consumo: Q4_K_M (5.0 GiB) o Q5_K_M (5.4 GiB) permiten inferencia local sin servicios externos, aunque Q4_K_M tiene una pérdida medible (−3,03 chrF++) y 15 de 100 documentos degenerados.
- Entrenamiento o adaptación adicional a partir del modelo base: la licencia Apache 2.0 y la existencia de los pesos sin cuantizar en `sulabhkatiyar/en-indic-translate-4b` permiten fine-tuning posterior.
- Traducción de contenido estructurado como manuales de formación técnica: la ventana de contexto no está documentada, pero la model card indica que está diseñado para documentos completos, no por frases.

## Benchmarks y rendimiento
Evaluación sobre 100 documentos retenidos en inglés por variante, con 11 lenguas (as con 10 documentos y el resto con 9). chrF++ y spBLEU son puntuaciones de corpus contra traducciones de referencia. F16 es el control no publicado.

| Variante | chrF++ | spBLEU | Δ chrF++ vs F16 (documentos limpios, n) | Degenerados | Escritura destino ≥ 0,95 |
|---|---:|---:|---:|---:|---:|
| F16 (control, no publicado aquí) | 82,22 | 78,59 | — | 2 / 100 | 99 / 100 |
| Q8_0 | 82,67 | 79,41 | −0,01 (n = 98) | 0 / 100 | 99 / 100 |
| Q5_K_M | 80,15 | 75,43 | −0,92 (n = 95) | 3 / 100 | 100 / 100 |
| Q4_K_M | 70,52 | 60,20 | −3,03 (n = 84) | 15 / 100 | 99 / 100 |

Lectura de los datos según la model card:
- Q8_0: pérdida considerada ruido; ningún documento empeora en 2 chrF++ y el peor caso es −1,81.
- Q5_K_M: pérdida sistemática, mediana de 0,79 por documento, 14 documentos pierden más de 2 y el efecto aparece en 9 de las 11 lenguas.
- Q4_K_M: la mitad de sus documentos limpios emparejados pierden más de 2 chrF++; excluyendo el documento en lengua equivocada, queda −2,28 sobre los 83 restantes.
- La incidencia de escritura destino ≥ 0,95 en F16 y Q8_0 corresponde al documento `(2003.02051, kn)` con ~0,916 y canarés dominante, atribuido a las características del documento. El fallo de Q4_K_M es descrito como un fallo genuino.
- La model card afirma que el formato GGUF no conlleva coste: el mismo modelo 4b servido en bf16 con vLLM puntúa 0,06 chrF++ por debajo (texto truncado en la información disponible).

## Requisitos de hardware
- VRAM estimada para inferencia (solo pesos, sin KV cache ni overhead): Q8_0 ≈ 8,03 GB, Q5_K_M ≈ 5,76 GB, Q4_K_M ≈ 5,34 GB.
- VRAM práctica recomendada: ~9-10 GB para Q8_0 con margen para caché KV, activaciones y contexto; ~6-7 GB para Q4_K_M.
- GPU recomendadas: cualquier GPU con ≥ 8 GB de VRAM para Q5_K_M y Q4_K_M; ≥ 10-12 GB para Q8_0. GPU de 16 GB o más (RTX 4080/4090, A10, L4) son holgadas para todas las variantes. A100/H100 no son necesarias por tamaño, pero permiten mayor paralelismo.
- En GPU de consumo: cabe en tarjetas de 8 GB con Q4_K_M (5,34 GB) o Q5_K_M (5,76 GB); Q8_0 encaja en 12 GB o más. También es viable CPU con llama.cpp, a menor throughput.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), LM Studio, cargadores compatibles con Ollama, y vLLM usando los pesos bf16 del repositorio base.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `sulabhkatiyar/en-indic-translate-4b-GGUF` | 7,52 M totales (etiqueta 4b) | no disponible | Apache 2.0 | GGUF para llama.cpp; pesos base en HF | Especializado en EN → 11 lenguas índicas, documento completo |
| `google/gemma-4-E4B-it` (modelo base) | etiqueta E4B | no disponible | no disponible en la información suministrada | HF | Modelo generalista; este modelo es un fine-tune suyo |
| Google Translate | no aplica (servicio) | límites de la interfaz | términos de servicio | Servicio web y API | Traducción generalista; no orientado a preservar LaTeX/código |
| No se conocen más modelos comparables en la información disponible | — | — | — | — | — |

Las únicas alternativas recogidas en la búsqueda web son las páginas de Google Translate; no se han documentado otros modelos de traducción EN → indic de tamaño comparable ni de tipo GGUF para llama.cpp.

## Limitaciones y advertencias
- El nombre del modelo induce a error: el repositorio se llama «4b» pero los metadatos del Hub dan 7.518.069.290 parámetros totales; conviene dimensionar en función del tamaño real del fichero GGUF (4,97-7,48 GiB).
- Q4_K_M presenta una degradación severa: −3,03 chrF++ frente a F16, 15 de 100 documentos degenerados en bucles de repetición y, según la model card, un documento completo generado en el idioma equivocado. No debería ser la opción por defecto.
- Q5_K_M pierde de forma sistemática (−0,92 chrF++, mediana 0,79) en 9 de las 11 lenguas; es aceptable si prima el tamaño, pero no equivalente a F16.
- Q8_0 es el único recomendado como equivalente a F16; aun así, la model card solo publica hashes SHA-256 y no firma de procedencia de los ficheros.
- Una de las 100 evaluaciones (documento `(2003.02051, kn)`) obtiene ~0,916 en escritura destino, atribuido a contenido LaTeX y numerales; es un límite del documento, no de la cuantización.
- La información no documenta longitud de contexto, datos de entrenamiento, sesgos conocidos ni evaluaciones fuera del conjunto de 100 documentos; el chrF++ de corpus depende fuertemente de qué documento degenera, por lo que no debe compararse entre variantes sin el delta emparejado.
- No hay evidencia documentada de soporte de tool calling ni de uso como agente; el tag de pipeline es `text-generation` para traducción.
- F16 no se publica en este repositorio; para pesos sin cuantizar hay que acudir al repositorio base.
- Licencia Apache 2.0 declarada en los metadatos; no obstante, el modelo base es `google/gemma-4-E4B-it`, cuyas condiciones no se detallan en la información proporcionada y conviene verificar antes de uso comercial.

## Enlaces
- Repositorio GGUF: https://huggingface.co/sulabhkatiyar/en-indic-translate-4b-GGUF
- Modelo base (pesos sin cuantizar): https://huggingface.co/sulabhkatiyar/en-indic-translate-4b
- Modelo original: https://huggingface.co/google/gemma-4-E4B-it
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Google Translate (referencia de la búsqueda web): https://translate.google.com/
- Google Translate — detalles: https://translate.google.com/details
- Google Translate — página sobre el producto: https://translate.google.com/about/
- Google Translate — traducción de sitios web: https://translate.google.com/websitetranslationui
- Google Translate — versión en guyaratí: https://translate.google.com/intl/gu/about/
