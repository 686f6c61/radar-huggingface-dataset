# Xylolabs/Qwen3.8-27B-Uncensored-GGUF

## Resumen

Qwen3.8-27B-Uncensored-GGUF es una colección de cuantizaciones GGUF para llama.cpp del modelo Qwen/Qwen3.8-27B, un modelo denso de 27.320.697.856 parámetros con codificador de visión nativo. El trabajo lo publica el usuario Xylolabs (con copyright de Jiyong Youn, hletrd) y elimina los rechazos del modelo de lenguaje mediante una proyección sin entrenamiento ("abliteration"), manteniendo intacto el codificador de visión, que se distribuye aparte como `mmproj-Qwen3.8-27B-Uncensored-Q8_0.gguf` (0,629 GB).

El modelo base es un transformer híbrido de atención lineal y atención con compuerta, con 64 capas y una ventana de contexto nativa de 262.144 tokens extensible hasta 1.000.000. Incorpora predicción multi-token (MTP) y control flexible del modo de razonamiento. La relevancia de esta ficha radica en que ofrece diez builds GGUF medidos con `llama-perplexity` frente al BF16 sin censura, con métricas de divergencia KL y acuerdo top-1 publicadas, lo que permite elegir el equilibrio entre tamaño y fidelidad sin adivinar.

El repo ocupa 170,6 GB en total, con builds desde 10,803 GB (Q2_K) hasta 29,047 GB (Q8_0). Licencia Apache-2.0, heredada del modelo upstream. Idiomas declarados: inglés y coreano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido con codificador de visión; 16 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)) |
| Parametros totales | 27.320.697.856 (27B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 nativos; extensible hasta 1.000.000 |
| Tipos de cuantizacion | Q2_K, IQ3_S, IQ3_M, Q3_K_M, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (más imatrix) |
| Idiomas soportados | en, ko |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base en safetensors/Transformers |

Otros datos técnicos del modelo base: dimensión oculta 5120, embedding de tokens 248.320 (con padding), 64 capas, FFN con dimensión intermedia 17.408. Gated DeltaNet con 48 cabezas lineales para V y 16 para QK, dimensión de cabeza 128. Gated Attention con 24 cabezas Q y 4 KV, dimensión de cabeza 256, RoPE de dimensión 64. Salida LM de 248.320 (con padding). Entrenado con MTP en varios pasos.

## Arquitectura y entrenamiento

El modelo base es un transformer causal denso con dos mecanismos de atención intercalados: Gated DeltaNet (atención lineal) y Gated Attention, en un patrón de 16 bloques que alternan tres capas de DeltaNet con una de atención con compuerta. Esta combinación busca reducir el coste de atención en contextos largos manteniendo la capacidad de recuperación de la atención completa. El codificador de visión es nativo y soporta imágenes y vídeos, incluidos vídeos de una hora de duración según la model card upstream.

El entrenamiento del base combina pre-entrenamiento y post-entrenamiento, con MTP entrenado en varios pasos para acelerar la decodificación. La model card upstream menciona mejoras en tareas agénticas de largo horizonte, trabajo profesional, investigación y programación, así como control flexible del modo de razonamiento (`reasoning_effort`, `preserve_thinking`), pero no detalla el número de tokens de entrenamiento ni la composición del dataset. La variante de esta ficha aplica una eliminación de rechazos sin entrenamiento (proyección sobre los pesos del LM) que, según el autor, se ha reconstruido el 2026-12-22 para mantenerse más cerca del modelo upstream. No se documenta el método exacto de la proyección en la información disponible.

## Capacidades

- Generación de texto, razonamiento y tareas profesionales y de investigación.
- Programación y tareas de código, con mejoras declaradas frente a Qwen3.5/3.6.
- Comprensión de imagen y vídeo mediante el codificador de visión nativo (pipeline `image-text-to-text`).
- Modo de razonamiento con control flexible: activado por defecto, desactivable por petición, con ajuste de profundidad mediante `reasoning_effort` y retención de razonamiento histórico con `preserve_thinking`.
- Ejecución agéntica: planificación autónoma y manejo de retroalimentación del entorno para tareas de varios pasos.
- Compatibilidad con harnesses y herramientas de desarrollo populares.
- Capacidades multilingües limitadas a inglés y coreano según los metadatos.
- Predicción multi-token (MTP) para decodificación especulativa.
- Eliminación de rechazos (uncensored): el modelo no rechaza peticiones que el base rechazaría; el codificador de visión no se modifica.

## Casos de uso

- Asistente de programación en local: con Q4_K_M (16,876 GB) cabe en una GPU de 24 GB y puede integrarse en flujos de edición de código con contexto de 262.144 tokens, suficiente para repositorios medianos sin trocear.
- Análisis de documentación técnica con imágenes: el codificador de visión permite procesar diagramas STEM, documentos escaneados y capturas de pantalla, útil para extracción de información de manuales.
- Procesamiento de vídeo de larga duración: la card upstream declara soporte para vídeos de hasta una hora, aplicable a resúmenes de reuniones o revisión de material audiovisual.
- Agentes autónomos multi-paso: la planificación mejorada y el manejo de retroalimentación del entorno lo hacen adecuado para pipelines que ejecutan herramientas y verifican resultados.
- Investigación sobre alineación y seguridad: al ser una variante sin rechazos con métricas de divergencia KL publicadas, sirve para estudiar el efecto de la abliteración sobre el comportamiento del modelo.
- Atención al cliente o chat multi-turno en inglés o coreano: el contexto largo permite mantener historiales extensos; la ausencia de rechazos es relevante si el dominio incluye temas sensibles legítimos.
- Despliegue en equipos con poca memoria: los builds Q2_K (10,803 GB) e IQ3_S (12,598 GB) permiten ejecutar el modelo en GPUs de 12-16 GB, con la penalización de calidad documentada (KL 0,1336 y 0,0630 respectivamente).

## Benchmarks y rendimiento

Métricas publicadas por el autor con `llama-perplexity` frente al BF16 sin censura, sobre WikiText-2 (80 chunks), chat (40 chunks) y texto reservado (40 chunks) a 512 tokens por chunk. "Answers" cuenta respuestas correctas a siete prompts cortos en inglés y coreano.

| Build | Pesos (GB) | KL medio | Top-1 | Answers |
|---|---:|---:|---:|---:|
| Q2_K* | 10,803 | 0,133633 | 86,45% | 6/7 |
| IQ3_S* | 12,598 | 0,063002 | 91,32% | 7/7 |
| IQ3_M* | 13,117 | 0,051235 | 92,19% | 7/7 |
| Q3_K_M* | 13,355 | 0,048001 | 92,33% | 7/7 |
| Q4_K_S | 15,428 | 0,022991 | 94,91% | 7/7 |
| IQ4_XS | 15,545 | 0,023005 | 94,68% | 7/7 |
| Q4_K_M | 16,876 | 0,015501 | 95,95% | 7/7 |
| Q5_K_M | 19,866 | 0,005761 | 97,49% | 7/7 |
| Q6_K | 22,431 | 0,002642 | 98,06% | 7/7 |
| Q8_0 | 29,047 | 0,001366 | 98,92% | 7/7 |

\* Por debajo de 4,5 bpw; pensados para entornos con memoria limitada.

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) para esta variante cuantizada. La model card upstream incluye una sección de benchmarks de texto, pero el contenido está truncado en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: desde ~11 GB (Q2_K) hasta ~29 GB (Q8_0) solo para pesos; añadir el proyector de visión (0,629 GB) y la caché KV según contexto.
- El autor indica que Q4_K_M con el proyector ocupa 17,5 GB, por lo que cabe en una GPU de 24 GB con margen para contexto.
- GPU recomendadas: RTX 4090 / RTX 3090 (24 GB) para Q4_K_M o Q5_K_M; A100 40/80 GB y H100 para Q8_0 y contextos largos; GPUs de 12-16 GB para IQ3_S o Q2_K.
- Cabe en GPU de consumo: sí, desde Q2_K en 12 GB hasta Q5_K_M en 24 GB.
- Opciones de despliegue: llama.cpp (`llama-server -hf hletrd/Qwen3.8-27B-Uncensored-GGUF:Q4_K_M -ngl 99 -fa on --jinja`), Ollama y cualquier runtime compatible con GGUF. El modelo base admite Transformers, vLLM, SGLang y TokenSpeed.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3.8-27B-Uncensored-GGUF | 27B denso | 262.144 (hasta 1M) | Sí | Apache-2.0 | GGUF |
| Qwen3.8-27B (upstream) | 27B denso | 262.144 (hasta 1M) | Sí | Apache-2.0 | Safetensors |
| Qwen3.8-27B-Uncensored (BF16, referencia de las métricas) | 27B denso | 262.144 (hasta 1M) | Sí | Apache-2.0 | BF16 |

La comparativa con otras familias de modelos del mismo tamaño (por ejemplo, otros modelos densos de ~27B con visión) no está disponible en la información proporcionada. La diferencia principal frente al upstream es la eliminación de rechazos y el formato GGUF; el resto de especificaciones se hereda.

## Limitaciones y advertencias

- La eliminación de rechazos puede degradar la calidad en tareas que dependen de negativas matizadas; las métricas KL y top-1 publicadas miden fidelidad al BF16 sin censura, no calidad absoluta.
- Riesgo de alucinación no cuantificado en la información disponible; los modelos sin rechazos tienden a responder con mayor confianza en dominios sensibles.
- Idiomas soportados solo inglés y coreano según los metadatos; el rendimiento en castellano no está verificado.
- La ventana de 1.000.000 tokens es una extensión declarada, no nativa; el coste de memoria y la degradación en contextos extremos no están documentados.
- El codificador de visión no se modificó, por lo que las restricciones del modelo base en visión siguen aplicando.
- Licencia Apache-2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado sin filtros recae en el desplegador.
- Los builds por debajo de 4,5 bpw (Q2_K, IQ3_S, IQ3_M, Q3_K_M) tienen pérdidas notables: Q2_K baja a 86,45% de acuerdo top-1 y falla una de las siete respuestas.
- El repo ocupa 170,6 GB; descargar todos los builds no es práctico en la mayoría de entornos.
- La fecha de creación (2026-11-23) y actualización (2026-12-22) son posteriores a la fecha de referencia habitual; verificar la integridad con el MANIFEST de checksums.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.8-27B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Proyector de visión: `mmproj-Qwen3.8-27B-Uncensored-Q8_0.gguf` (en el mismo repo)
- Matriz de importancia: `Qwen3.8-27B-Uncensored.imatrix` (en el mismo repo)
- Benchmarks detallados: `BENCHMARKS.md` (en el mismo repo)
- Números brutos: `accuracy-by-size.csv` (en el mismo repo)
- Checksums: `MANIFEST` (en el mismo repo)
- Licencia: `LICENSE` y `NOTICE` (en el mismo repo)
- Qwen Cloud: https://www.qwencloud.com/models/qwen3.8-27b
