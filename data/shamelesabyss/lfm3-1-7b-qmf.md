# ShamelesAbyss/LFM3-1.7B-QMF

## Resumen

LFM3-1.7B-QMF es un artefacto de cuantización publicado por el usuario ShamelesAbyss (bajo la etiqueta Quantum Morph Laboratory / Project Chimera) que transforma el modelo base LiquidAI/LFM3-1.7B de Liquid AI a un formato propietario denominado Quantum Morph Format (QMF v1). No se trata de un modelo nuevo ni de un ajuste fino, sino de un bundle de pesos comprimidos que requiere un runtime propio escrito en Rust (QML) y que no es cargable directamente con Transformers ni con llama.cpp/GGUF. El modelo base es un híbrido de Liquid AI con 1.7B parámetros y capacidad de razonamiento (modo thinking).

La relevancia de este artefacto es limitada y de carácter experimental: explora compresión agresiva (2.5-3.26 bits por parámetro) sobre un modelo híbrido pequeño con trazas de razonamiento. Los propios resultados publicados por el autor muestran una degradación severa de calidad a esos ratios (perplexity ratio de 1.29x a 3.23x y acuerdo top-1 entre 53% y 77% respecto a BF16), por lo que el artefacto no es apto para uso en producción.

El repositorio tiene 15 descargas y 0 likes en el momento de la consulta, y la model card incluye avisos explícitos sobre limitaciones de recuperación, integridad y compatibilidad. La licencia derivada es LFM Open License v1.0, con umbral de facturación anual de 10 millones de dólares para uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida (modelo base LiquidAI/LFM3-1.7B); artefacto en formato QMF v1 |
| Parámetros totales | 1.7B (modelo base) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | INT3 con Hadamard (3.259 bpp), QMR-275 (2.750 bpp), QMR-250 (2.500 bpp); QMR-225 y QMR-200-v2 evaluados pero no distribuidos |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (license_name: lfm1.0; license: other), con umbral de 10 M USD de ingresos anuales |
| Formato de pesos | QMF v1 (Quantum Morph Format), no compatible con safetensors ni GGUF |
| Tamaño del repo | 1.9 GB |
| Modelo base (commit) | LiquidAI/LFM3-1.7B (f382538cba9c99c6706a608e91c567c7b530b751) |

## Arquitectura y entrenamiento

El modelo base LFM3-1.7B de Liquid AI emplea una arquitectura híbrida (según los tags del repositorio: "hybrid", "liquid-ai", "reasoning") y está orientado a generación de texto con trazas de razonamiento delimitadas por etiquetas think. El artefacto QMF no modifica los pesos en sentido de entrenamiento: es una transformación de compresión aplicada sobre el checkpoint original, con calibración BOS y políticas propietarias QMR (Quantum Morph Ratio) que, según el autor, "protegen" las capas lineales del híbrido.

No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset, ni si el modelo base utilizó RLHF/DPO, porque la model card del artefacto no lo detalla y no se ha proporcionado la del modelo original. La innovación técnica declarada es el propio formato QMF v1 y un runtime nativo en Rust (QML v0.9.0) con ejecución WGPU híbrida; el autor reporta 154/154 operaciones lineales/embedding residentes en GPU y 0 operaciones lineales en CPU sobre una RTX 4070 Laptop, con kv_cache en int8. No hay información sobre decodificación especulativa ni attention linear más allá de la naturaleza híbrida del modelo base.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline text-generation).
- Razonamiento con trazas internas delimitadas por etiquetas think (el autor aplica stripping de dichas trazas para la validación de respuesta final).
- Capacidad de razonamiento degradada según el nivel de compresión: el propio autor reporta que por debajo de 2.750 bpp las cadenas de pensamiento entran en bucles de repetición.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (idiomas no declarados).
- Capacidades de visión o audio: no disponible.
- Ejecución únicamente mediante el runtime nativo QML distribuido en GitHub Releases del autor; no es cargable con Transformers, llama.cpp ni Ollama.

## Casos de uso

- Investigación sobre compresión extrema de modelos híbridos: el artefacto sirve como referencia experimental para estudiar el límite práctico de cuantización (INT3 y QMR-275) en modelos de 1.7B con razonamiento, tal como documenta el autor en su ventana operativa.
- Reproducción de las mediciones del autor: permite replicar el benchmark titan-suite-v1 y las métricas de perplexity ratio, acuerdo top-1 y similitud coseno final sobre una RTX 4070 Laptop u otro hardware compatible con WGPU.
- Estudio de formatos de pesos alternativos: útil para analizar el diseño de QMF v1 frente a safetensors/GGUF en cuanto a tamaño efectivo (de 3.46 GB en BF16 a 704 MB en INT3 y 540 MB en QMR-250).
- Evaluación de runtimes en Rust: el bundle permite probar el runtime QML v0.9.0, su gestión de kv_cache int8 y la política de residencia GPU (154/154 operaciones), como caso de estudio de ingeniería de inferencia.
- Docencia y divulgación sobre cuantización: los datos publicados ilustran de forma cuantitativa el coste en calidad de bajar de 16 bpp a 2.5-3.26 bpp en un modelo pequeño con razonamiento.
- Archivo y preservación de artefactos de investigación: el repositorio incluye SHA256SUMS.txt y RECOVERY_GENESIS.md para verificación de integridad, lo que lo hace adecuado como objeto de preservación más que como modelo operativo.

## Benchmarks y rendimiento

Resultados publicados por el autor en su runtime nativo (WGPU híbrido, RTX 4070 Laptop, kv_cache int8, 154/154 operaciones GPU, 0 operaciones CPU, BOS habilitado, stripping de etiquetas think para la validación final):

| Artefacto | Método / política | Tamaño completo | bpp efectivos | VRAM de pesos | titan-suite-v1 | Perplexity ratio | Acuerdo top-1 | Coseno final |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Referencia (BF16) | Baseline sin comprimir | 3.458.425.926 B | 16.004 bpp | 3296.69 MiB | 9/12 (75,0%) | 1.000x (11,39) | 100,0% | 1.000 |
| int3_hadamard.qmf | INT3 convencional (calibración BOS) | 704.368.568 B | 3.259 bpp | 670.19 MiB | 5/12 (41,7%) | 1.293x | 77,2% | 0.916 |
| qmr-275.qmf | QMR-275 propietario (híbrido Liquid protegido) | 594.266.330 B | 2.750 bpp | 565.19 MiB | 3/12 (25,0%) | 1.978x | 61,4% | 0.835 |
| qmr-250.qmf | QMR-250 propietario (híbrido Liquid protegido) | 540.240.386 B | 2.500 bpp | 513.66 MiB | 2/12 (16,7%) | 3.231x | 53,2% | 0.744 |

El autor indica además que evaluó QMR-225 (2.250 bpp, ratio de perplexity 6.097x, 0/12, 8 bucles de repetición) y QMR-200-v2 (2.000 bpp, ratio 12.535x, 0/12, 12 bucles de repetición) y decidió no distribuirlos. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM de pesos: 3296.69 MiB en BF16, 670.19 MiB en INT3, 565.19 MiB en QMR-275 y 513.66 MiB en QMR-250, según las mediciones del autor.
- GPU de referencia del autor: NVIDIA GeForce RTX 4070 Laptop GPU, con runtime WGPU híbrido y kv_cache int8.
- Cabe en GPU de consumo: sí, los artefactos comprimidos (≈0.5-0.7 GB de pesos) caben en GPUs de consumo con 8 GB o más; el BF16 requiere unos 3.3 GB solo para pesos.
- GPUs recomendadas: no hay recomendaciones oficiales más allá de la RTX 4070 Laptop usada en las mediciones; para BF16 conviene una GPU con al menos 8 GB de VRAM.
- Opciones de despliegue: exclusivamente el runtime nativo QML (distribución estable vía GitHub Releases del autor). No compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; el autor no publica métricas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ShamelesAbyss/LFM3-1.7B-QMF | 1.7B (base) | no disponible | QMF v1 (runtime propio) | LFM Open License v1.0 | Hugging Face, 15 descargas |
| LiquidAI/LFM3-1.7B (base) | 1.7B | no disponible | safetensors (presumiblemente) | LFM Open License v1.0 | Hugging Face (modelo original) |
| Cuantizaciones GGUF de modelos 1-2B (p. ej. Q4_K_M) | ~1-2B | según modelo base | GGUF | según modelo base | Amplia, ecosistema llama.cpp/Ollama |

La comparación con alternativas estándar es desfavorable en interoperabilidad: frente a una cuantización GGUF Q4 (≈4.5 bpp efectivos) que se ejecuta en llama.cpp, Ollama y la mayoría de stacks, el artefacto QMF exige un runtime propietario y, en sus variantes más comprimidas, presenta una degradación de calidad notablemente mayor según los propios datos del autor. No se dispone de comparativas de rendimiento con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo nuevo ni un ajuste fino: es una cuantización en formato propietario; no debe presentarse como un modelo con capacidades adicionales.
- No es cargable con Transformers, llama.cpp, Ollama, vLLM ni TGI; requiere el runtime QML del autor.
- Degradación severa de calidad: perplexity ratio de 1.293x (INT3) a 3.231x (QMR-250) y acuerdo top-1 de 77,2% a 53,2% frente a BF16.
- Bucles de repetición documentados en las cadenas de razonamiento por debajo de 2.750 bpp (8 bucles en QMR-225, 12 en QMR-200-v2), motivo por el que esos artefactos no se distribuyen.
- Riesgo de alucinación: no cuantificado por el autor, pero esperable dado el nivel de compresión y la degradación de perplexity.
- Idiomas soportados no declarados; no se puede garantizar calidad multilingüe.
- Licencia LFM Open License v1.0 con umbral de 10 M USD de ingresos anuales para uso comercial; es responsabilidad del usuario revisar LICENSE y ATTRIBUTION.md.
- El autor advierte que la model card conserva mediciones históricas y que la revisión de metadatos del 2026-12-10 no reclama nuevos resultados de calidad, throughput ni compatibilidad.
- El repositorio incluye instrucciones de recuperación (RECOVERY_GENESIS.md) y verificación de integridad (SHA256SUMS.txt), lo que sugiere limitaciones de recuperación y portabilidad del formato.
- Bajo interés de la comunidad (15 descargas, 0 likes) y ausencia de benchmarks estándar publicados; no hay validación independiente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ShamelesAbyss/LFM3-1.7B-QMF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Commit del modelo base referenciado: f382538cba9c99c6706a608e91c567c7b530b751
- Licencia LFM Open License v1.0: LICENSE (incluido en el repositorio)
- Atribución: ATTRIBUTION.md (incluido en el repositorio)
- Guía de recuperación: RECOVERY_GENESIS.md (incluido en el repositorio)
- Manifiesto de checksums: SHA256SUMS.txt (incluido en el repositorio)
- Runtime QML: sección GitHub Releases del repositorio del autor (enlace directo no disponible)
