# Soulfate24/MiniCPM-OCR-1.0-DSpark-Paretrix-GGUF

## Resumen

MiniCPM-OCR-1.0-DSpark-Paretrix-GGUF es una distribución cuantizada en formato GGUF del modelo multimodal MiniCPM-OCR-1.0 de OpenBMB, publicada por el usuario Soulfate24 bajo el paraguas de su suite de cuantización Paretrix. El modelo base es un vision-language model especializado en transcripción de documentos: reconocimiento óptico de caracteres, parsing de tablas y reconocimiento de fórmulas matemáticas a partir de imágenes. Con 752 millones de parámetros totales, está diseñado para ejecutarse en hardware modesto, y esta versión concreta ofrece una escalera de cuantizaciones híbridas optimizadas empíricamente, además de un módulo de decodificación especulativa (DSpark) para acelerar la transcripción.

La relevancia de esta ficha radica en que no es un modelo nuevo, sino un artefacto de cuantización que empaqueta el modelo base con una metodología propia (Paretrix) que planifica cada nivel de compresión midiendo el impacto real sobre los logits BF16. El resultado es un conjunto de cuantizaciones que, según la model card, dominan estrictamente a las cuantizaciones estándar de llama.cpp en la frontera de Pareto tamaño-calidad, con opciones desde 774 MiB (Q8_0) hasta 323 MiB (Femto-21pc).

El modelo soporta únicamente inglés y chino, se distribuye bajo licencia Apache 2.0 y está pensado para integrarse en pipelines de digitalización documental mediante llama.cpp, con soporte de decodificación especulativa para la tarea de transcripción de páginas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (MiniCPM-OCR-1.0); detalles de capas y atención no disponibles |
| Parametros totales | 752.167.744 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible en la model card; las pruebas de la suite se hicieron con prefijo de 16.000 tokens (`-c 16384`) |
| Tipos de cuantizacion | Q8_0, Fidelity-48pc, Precision-42pc, Q6_K-imx, Q5_K_M-imx, Quality-36pc, Compact-33pc, IQ4_XS-imx, Mini-30pc, IQ3_M-imx, Nano-27pc, Pico-24pc, Femto-21pc; draft DSpark en Paretrix-Balanced |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base MiniCPM-OCR-1.0 es un vision-language model de OpenBMB orientado a parsing documental, con pipeline image-text-to-text. La información disponible no detalla el número de capas, la composición del dataset de entrenamiento ni si hubo fases de RLHF o DPO. Lo que sí se documenta es que OpenBMB entrenó un módulo draft específico (MiniCPM-OCR-1.0-DSpark) para la tarea de transcripción de páginas, que se usa como decodificador especulativo.

La innovación técnica de esta publicación no está en el modelo sino en el proceso de cuantización. Paretrix es una suite de cuantización activation-aware que, partiendo de cuatro bases (Q8_0, Q6_K-imx, IQ4_XS-imx y Q4_K-pure), mueve cada clase de tensor individualmente a cada tipo de cuantización y mide el efecto contra los logits BF16. Con esas mediciones, un problema de mochila exacto planifica cada nivel de la escalera, y un duelo en el régimen de veredicto (contexto 4096, según los badges de la suite) decide si el plan sustituye al campeón. La model card reporta 27 dominaciones estrictas en la frontera de Pareto. El módulo DSpark se cuantiza también con Paretrix-Balanced.

## Capacidades

- Reconocimiento óptico de caracteres (OCR) sobre imágenes de documentos.
- Parsing de documentos estructurados: extracción de texto con orden de lectura.
- Reconocimiento de tablas: transcripción de estructuras tabulares.
- Reconocimiento de fórmulas matemáticas en imágenes.
- Procesamiento multimodal image-text-to-text (entrada de imagen, salida de texto).
- Decodificación especulativa mediante el draft DSpark, limitada a peticiones de transcripción de páginas.
- Soporte multilingüe limitado a inglés y chino.
- No se documentan capacidades de tool calling, agentes ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Digitalización masiva de archivos administrativos: el modelo transcribe páginas escaneadas en inglés o chino, y con la cuantización Quality-36pc (528 MiB) cabe en servidores pequeños o incluso en equipos de sobremesa, lo que permite procesar lotes grandes sin GPU dedicada.
- Extracción de tablas de informes financieros: la capacidad de table-recognition permite convertir tablas impresas o escaneadas en texto estructurado para su posterior parsing en pipelines de datos.
- Conversión de artículos científicos a texto plano: el reconocimiento de fórmulas facilita recuperar expresiones matemáticas de PDF renderizados como imagen, útil para bases de conocimiento técnico.
- Aceleración de pipelines de OCR con decodificación especulativa: usando el draft DSpark junto con el target Quality-36pc se obtienen 104,5 t/s con KV q8_0 (×0,52 frente al target solo), lo que reduce el coste por página en cargas de transcripción puras.
- Despliegue en dispositivos de borde: las variantes Pico-24pc (364 MiB) y Femto-21pc (323 MiB) permiten ejecutar OCR en entornos con memoria muy limitada, aceptando la pérdida de fidelidad documentada (ΔPPL de +2,05 y +3,88 respectivamente).
- Preprocesado para sistemas RAG: transcribir documentos escaneados a texto antes de indexarlos en un motor de búsqueda vectorial, usando la variante Compact-33pc (487 MiB) como compromiso entre tamaño y calidad.
- Automatización de facturación y recibos: extracción de campos de documentos comerciales en inglés o chino con un modelo de menos de 1 GB, integrable en flujos de contabilidad.

## Benchmarks y rendimiento

La model card no publica benchmarks de tareas (MMLU, HumanEval, etc.) sino métricas de fidelidad de cuantización frente a los logits BF16, medidas en el régimen de veredicto (contexto 4096). Se reproducen a continuación:

| Modelo | MiB | PPL | ΔPPL | KLD | RMS Δp | top-p |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0 (stock) | 774 | 15,3214 | +0,0821 | 0,0014 | 0,98% | 98,0% |
| Fidelity-48pc | 704 | 15,3345 | +0,0952 | 0,0027 | 1,36% | 97,4% |
| Precision-42pc | 611 | 15,3745 | +0,1351 | 0,0055 | 1,98% | 96,0% |
| Q6_K-imx (stock) | 600 | 15,3864 | +0,1471 | 0,0064 | 2,13% | 95,7% |
| Q5_K_M-imx (stock) | 554 | 15,5728 | +0,3335 | 0,0145 | 3,25% | 93,2% |
| Quality-36pc | 528 | 15,5348 | +0,2955 | 0,0178 | 3,58% | 92,5% |
| Compact-33pc | 487 | 15,5880 | +0,3487 | 0,0305 | 4,60% | 90,6% |
| IQ4_XS-imx (stock) | 486 | 15,5595 | +0,3202 | 0,0483 | 5,63% | 88,8% |
| Mini-30pc | 446 | 15,6881 | +0,4487 | 0,0528 | 5,90% | 87,5% |
| IQ3_M-imx (stock) | 438 | 16,3886 | +1,1493 | 0,1470 | 9,88% | 81,1% |
| Nano-27pc | 405 | 16,1149 | +0,8756 | 0,0883 | 7,83% | 84,0% |
| Pico-24pc | 364 | 17,2935 | +2,0541 | 0,1777 | 11,04% | 78,2% |
| Femto-21pc | 323 | 19,1170 | +3,8777 | 0,3136 | 14,60% | 70,6% |

Rendimiento del draft DSpark contra Quality-36pc (RTX 4060 8 GB, build 13024, prefijo de 16.000 tokens, `--spec-draft-n-max 5`, media de dos barridos):

| Target | Draft | Módulo | KV q8_0 | KV q5_1 |
|---|---|---:|---:|---:|
| Quality-36pc | DSpark oficial (transcripción) | 206 MiB | 104,5 t/s · ×0,52 | 105,4 t/s · ×0,67 |

## Requisitos de hardware

- VRAM estimada: desde ~323 MiB (Femto-21pc) hasta ~774 MiB (Q8_0) solo para los pesos; hay que sumar la caché KV y el buffer de visión.
- El módulo draft DSpark añade 206 MiB.
- Cabe holgadamente en cualquier GPU de consumo: RTX 4060 8 GB es la referencia usada por el autor; también en GPUs de 4 GB o menos con las variantes pequeñas.
- Despliegue mediante llama.cpp (build 13024 o superior, con el PR #31372 para el draft DSpark); la model card muestra el comando `llama-server` con `--spec-type draft-dspark`.
- Throughput medido: 104,5 t/s con KV q8_0 y 105,4 t/s con KV q5_1 usando el draft sobre Quality-36pc, con aceleraciones de ×0,52 y ×0,67 respectivamente frente al target solo.
- No se documentan requisitos para vLLM, TGI u Ollama.

## Comparativa con modelos similares

La información proporcionada no incluye comparaciones con otros modelos de OCR o VLM; la model card solo compara las cuantizaciones Paretrix con las cuantizaciones estándar de llama.cpp del mismo modelo. Comparativa con alternativas externas: no disponible.

| Modelo | Parámetros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| MiniCPM-OCR-1.0-DSpark-Paretrix (este) | 752 M | no disponible | Apache 2.0 | GGUF |
| MiniCPM-OCR-1.0 (base) | 752 M | no disponible | Apache 2.0 | safetensors |
| Alternativas de OCR/VLM | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El draft DSpark solo acelera peticiones de transcripción de páginas; en las pruebas de chat de la tabla acepta únicamente el 8,5% de los tokens propuestos y ralentiza el modelo. No debe usarse fuera de tareas de transcripción.
- Las cuantizaciones por debajo de Nano-27pc (Pico-24pc y Femto-21pc) presentan degradaciones notables: ΔPPL de +2,05 y +3,88 y KLD de 0,1777 y 0,3136, respectivamente, lo que puede afectar a la fidelidad de la transcripción.
- Idiomas limitados a inglés y chino; no se documenta soporte de castellano.
- No se publican datos sobre sesgos, tasas de alucinación ni robustez ante documentos degradados.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base de OpenBMB.
- El modelo es una cuantización de terceros (Soulfate24), no una publicación oficial de OpenBMB; la calidad depende de la metodología Paretrix y del build de llama.cpp empleado.
- El contexto máximo no está documentado en la model card; las mediciones usan 16.000 tokens, por lo que no debe asumirse una ventana mayor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Soulfate24/MiniCPM-OCR-1.0-DSpark-Paretrix-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM-OCR-1.0
- Draft DSpark: https://huggingface.co/openbmb/MiniCPM-OCR-1.0-DSpark
- Suite Paretrix: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite
- llama.cpp: https://github.com/ggml-org/llama.cpp
