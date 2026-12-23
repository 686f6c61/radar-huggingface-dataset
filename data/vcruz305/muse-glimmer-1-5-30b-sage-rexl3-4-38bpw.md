# vcruz305/Muse-Glimmer-1.5-30B-SAGE-REXL3-4.38bpw

## Resumen

Muse-Glimmer-1.5-30B-SAGE-REXL3-4.38bpw es una cuantización en formato EXL3/REXL3 del modelo multimodal denso Muse-Glimmer-1.5-30B de meta-models, publicada por el usuario vcruz305. Se trata de un checkpoint de tipo image-text-to-text que conserva la torre de visión en BF16 y comprime el tronco de texto a 4,3811 bits por peso mediante SAGE, un método de cuantización de precisión mixta propio del autor cuyos detalles no se han publicado.

El empaquetado está pensado para servir el modelo en una única GPU de consumo de 24 GB (RTX 4090) con la ventana de contexto completa de 262.144 tokens, usando una caché KV global en q4 de 0,99 GiB y, opcionalmente, un drafter especulativo DFlash-2 en EXL3 de 4,00 bpw (1,62 GiB). El pack ocupa 19,86 GiB en 13 shards safetensors y requiere la librería exllamav3 para su carga.

Su relevancia radica en que permite ejecutar un modelo multimodal de 30B con contexto de 262K en hardware de consumo, manteniendo una fidelidad medida del 95,92 % de acuerdo Top-1 y una KLD media de 0,0290 frente al checkpoint BF16 oficial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Muse-Glimmer-1.5 densa 30B: 52 capas (39 SWA-2048 + 13 Global NoPE), hidden=6656, inter=19968, 32 cabezas Q / 2 cabezas KV, más torre de visión, adaptador y proyector multimodales |
| Parametros totales | 10.662.986.624 (metadatos del Hub); el modelo base se denomina 30B |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | EXL3/REXL3 (trellis) con precisión mixta SAGE; tronco de texto y LM head a 4,3811 bpw, torre de visión en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (heredada de meta-models/Muse-Glimmer-1.5-30B) |
| Formato de pesos | Safetensors en formato EXL3/REXL3, 13 shards (model-00001-of-00013.safetensors a model-00013-of-00013.safetensors), índice model.safetensors.index.json con 2.687 tensores |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 52 capas con una relación de atención 3:1 entre ventana deslizante (SWA-2048, 39 capas con ventana limitada a 2.048 tokens) y capas globales NoPE (13 capas con 2 cabezas KV de dimensión 128). Esta combinación mantiene la caché KV de 262K por debajo de 1 GiB en cuantización q4. El checkpoint incluye además una torre de visión, un adaptador y un proyector multimodal (809 tensores en BF16, 3,58 GiB).

La cuantización SAGE aplica distintos valores de K de EXL3 a distintos tensores; los kernels leen K directamente del tensor trellis en el momento de la carga. El autor no ha publicado el método SAGE. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. El pack soporta decodificación especulativa mediante el drafter DFlash-2 en EXL3 de 4,00 bpw (1,62 GiB), calibrado como compañero del modelo.

## Capacidades

- Generación de texto conversacional en formato image-text-to-text.
- Comprensión de imágenes mediante torre de visión, adaptador y proyector multimodales.
- Razonamiento de largo alcance gracias a la ventana de 262.144 tokens.
- Decodificación especulativa con el drafter DFlash-2 para acelerar la inferencia.
- Cuantización de precisión mixta que preserva la torre de visión en BF16 mientras comprime el tronco de texto.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo de pensamiento (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Análisis de documentos largos con imágenes: el modelo puede procesar hasta 262.144 tokens de contexto junto con entradas visuales, lo que permite resumir informes extensos con gráficos o extraer datos de tablas escaneadas en una sola pasada.
- Asistencia multimodal en escritorio con GPU de consumo: con 17,27 GiB en modo solo texto y 22,48 GiB en modo multimodal completo, cabe en una RTX 4090 de 24 GB (texto) o en una GPU de 32 GB o superior (multimodal), lo que habilita asistentes locales con visión.
- Atención al cliente automatizada: la ventana de 262K permite mantener conversaciones multi-turno con historial extenso y adjuntos de imagen sin truncar el contexto.
- Generación de descripciones y etiquetado de imágenes a escala: la torre de visión en BF16 conserva la calidad visual mientras el tronco cuantizado reduce el coste de inferencia.
- Investigación sobre cuantización de precisión mixta: el pack sirve como referencia reproducible con métricas de fidelidad (KLD 0,0290, Top-1 95,92 %) frente al BF16 oficial para estudiar el impacto de EXL3 en modelos multimodales.
- Despliegue en DGX Spark GB10: el autor publica una receta de serving específica para DGX Spark GB10 y RTX 4090, orientada a entornos con 32 GB o más de memoria unificada o dedicada.
- Aceleración de inferencia con decodificación especulativa: el drafter DFlash-2 de 1,62 GiB permite reducir la latencia en generación de texto largo manteniendo el presupuesto de VRAM dentro de 24 GB.

## Benchmarks y rendimiento

Evaluación teacher-forced con vocabulario completo (202.048 tokens), divergencia KL en float64 y acuerdo Top-1/Top-5 frente al checkpoint BF16 oficial (meta-models/Muse-Glimmer-1.5-30B), sobre dos suites disjuntas de 11 dominios (22 × 2.048 secuencias cada una):

| Suite de evaluación | Slice | Tokens | KLD media vs BF16 | KLD p50 | Acuerdo Top-1 | Acuerdo Top-5 |
|---|---|---:|---:|---:|---:|---:|
| 11-Domain Held-Out (e2e_eval) | Assistant-turn | 9.635 | 0,0290 | 0,00114 | 95,89 % | 99,64 % |
| 11-Domain Held-Out (e2e_eval) | Answer-only | 6.305 | 0,0433 | 0,00197 | 94,59 % | 99,44 % |
| 11-Domain Independent (neutral_eval) | Assistant-turn | 10.507 | 0,0305 | 0,00109 | 95,92 % | 99,56 % |
| 11-Domain Independent (neutral_eval) | Answer-only | 7.415 | 0,0427 | 0,00199 | 94,79 % | 99,38 % |
| Checkpoint BF16 oficial | — | — | 0 | 0 | 100 % | 100 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada (según tabla del autor):
  - Solo texto a 262K: 17,27 GiB (tronco + head + embed 16,28 GiB + KV q4 0,99 GiB).
  - Texto + DFlash-2 a 262K: 18,90 GiB (añade 1,62 GiB del drafter).
  - Multimodal completo + DFlash-2 a 262K: 22,48 GiB (añade 3,58 GiB de visión en BF16).
- GPU recomendadas: RTX 4090 de 24 GB para modo texto (y texto + drafter); GPU de 32 GB o superior o DGX Spark GB10 para multimodal completo.
- Cabe en GPU de consumo: sí, en RTX 4090 de 24 GB en modo solo texto; el modo multimodal completo requiere 32 GB o más.
- Opciones de despliegue: ExLlamaV3 (librería exllamav3, con la API Config/Model/Tokenizer mostrada en la model card); el autor publica una receta de serving para DGX Spark GB10 y RTX 4090. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-SAGE-REXL3-4.38bpw (este) | 30B denso (10.662.986.624 según metadatos) | 262.144 | EXL3/REXL3, 19,86 GiB | Apache-2.0 | Cuantización mixta SAGE; multimodal con visión en BF16 |
| meta-models/Muse-Glimmer-1.5-30B (BF16 oficial) | 30B denso | 262.144 | BF16 | Apache-2.0 | Modelo base; referencia de calidad (KLD 0) |
| vcruz305/Muse-Glimmer-1.5-30B-DFlash2-SAGE-REXL3-4.00bpw | Drafter especulativo | No aplica | EXL3, 1,62 GiB | Apache-2.0 | Compañero de decodificación especulativa, no un modelo independiente |

No se dispone de datos sobre otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El método de cuantización SAGE no está publicado; la reproducibilidad de la cuantización fuera del pack del autor no está garantizada.
- La fidelidad frente al BF16 es alta pero no perfecta: 95,92 % de acuerdo Top-1 y KLD media de 0,0290 en el mejor slice; en el slice answer-only el acuerdo Top-1 baja al 94,59 %.
- El modo multimodal completo a 262K exige 22,48 GiB, por lo que no cabe en una RTX 4090 de 24 GB; requiere 32 GB o más o una DGX Spark.
- El modelo solo es cargable con exllamav3; no se documentan formatos alternativos (GGUF, vLLM, etc.).
- Los idiomas soportados no están documentados en la información disponible.
- Riesgo de alucinación y sesgos conocidos: no disponibles en la información proporcionada.
- Licencia Apache-2.0 heredada del modelo base, que permite uso comercial con las obligaciones habituales de atribución y aviso de licencia.
- El modelo base tiene 10.662.986.624 parámetros según los metadatos del Hub aunque se denomine 30B; conviene verificar el tamaño real antes de planificar presupuestos de memoria.
- El pack tiene 75 descargas y 1 like en el momento de la consulta; es un artefacto reciente (creado el 19 de diciembre de 2026), por lo que la validación comunitaria es escasa.

## Enlaces

- Pack en Hugging Face: https://huggingface.co/vcruz305/Muse-Glimmer-1.5-30B-SAGE-REXL3-4.38bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Drafter DFlash-2: https://huggingface.co/vcruz305/Muse-Glimmer-1.5-30B-DFlash2-SAGE-REXL3-4.00bpw
- Receta de serving (DGX Spark GB10 y RTX 4090): https://github.com/vcruz305/Meta-Muse-Glimmer-1.5-SAGE-REXL3-recipe
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- Perfil del autor: https://huggingface.co/vcruz305
