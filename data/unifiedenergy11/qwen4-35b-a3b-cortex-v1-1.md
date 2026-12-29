# unifiedenergy11/Qwen4-35B-A3B-CORTEX-v1.1

## Resumen

CORTEX v1.1 es una modificación del modelo base Qwen4-35B-A3B-Q4_K_M publicada por el autor unifiedenergy11 (James Jackson) en Hugging Face. Se presenta como una arquitectura híbrida denominada "Neural CPU + Algebraic Coprocessor" que añade órganos modulares ligeros sobre pesos GGUF congelados de 30,64 GiB, sin necesidad de redistribuir el modelo base completo. El repositorio ocupa 33,0 GB y declara 55.518.065.792 parámetros totales según los metadatos del Hub.

El modelo se comercializa bajo el discurso técnico de "computación cognitiva gauge-geométrica", con referencias a papers propios del autor sobre simetría de Noether, holonomía de gauge, decodificación especulativa tipo DFlash-2 y mecanismos de estado espacio-temporal basados en Mamba. La model card reporta experimentos con BIG-Bench Hard (27/27 tareas del benchmark oficial de Google) y CRUXEval con un supuesto 70,44% en BBH sin tokens de razonamiento y 100% en CRUXEval-O, cifras que no proceden de evaluaciones independientes ni están verificadas por terceros.

Es relevante ahora porque, con 2.449 descargas y 16 "likes" en apenas doce días desde su creación, representa un caso paradigmático de modelo experimental publicado bajo licencia MIT que mezcla técnicas convencionales (cuantización GGUF, speculative decoding) con propuestas idiosincrásicas difíciles de auditizar. Para desarrolladores e investigadores, la ficha debe leerse con máxima cautela: se trata de un artefacto no institucional cuyo linaje (Qwen4-35B-A3B) no está verificado de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Denominada por el autor "Neural CPU + Algebraic Coprocessor", construida sobre un transformer MoE del modelo base Qwen4-35B-A3B con órganos modulares adicionales; detalles internos exactos no disponibles |
| Parametros totales | 55.518.065.792 (según metadatos del Hub) |
| Parametros activos | No disponible (la nomenclatura "35B-A3B" del modelo base sugiere 35B totales y ~3B activos, pero el autor declara 55,5B en los checkpoints `.pt`, sin aclaración) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF en Q4_K_M (el modelo base es Q4_K_M; cuantizaciones adicionales no disponibles) |
| Idiomas soportados | Inglés (único idioma declarado) |
| Licencia | MIT |
| Formato de pesos | GGUF (base congelado de 30,64 GiB) + checkpoints `.pt` modulares (`organs/*.pt`) |

## Arquitectura y entrenamiento

La model card describe CORTEX como un "Neural CPU + Algebraic Coprocessor" que opera sobre pesos GGUF congelados del modelo base Qwen4-35B-A3B-Q4_K_M, con actualizaciones de "órganos" modulares de entre 10 MB y 32 MB. Las técnicas invocadas en las notas de versión incluyen edge surgical de rango 1 ("Rank-1 GGUF Surgery", sin tocar los expertos MoE), decodificación especulativa paralela inspirada en DFlash-2/Zipfian MoE, sistemas de estado espacio-temporal (Mamba de 130M citados como "donor cores") y mecanismos de gauge y holonomía aplicados a atención y memoria.

No hay información detallada en la documentación proporcionada sobre el dataset de entrenamiento, el número de tokens vistos, la composición del corpus ni si se aplicó RLHF, DPO u otras técnicas de alineamiento. Las cifras que aparecen en la model card (AUROC 1.0000, R²=0.9255, KL 0.000000 b, 13/13 PASS, 100/100 offline checks) corresponden a evaluaciones del propio autor en scripts de su repositorio GitHub y no han sido replicadas por terceros.

## Capacidades

- Generación de texto conversacional, según los tags `text-generation` y `conversational`.
- Razonamiento sin tokens de "thinking" mediante módulos denominados por el autor "NCPU" (los resultados de BBH sin cadena de pensamiento proceden de sus propias evaluaciones).
- Resolución de problemas de programación y evaluación de código Python (benchmarks CRUXEval citados en la model card).
- Soporte de "tool calling" según la mención de `endpoints_compatible` en los tags; no hay especificación de esquema o formato en la documentación disponible.
- Capaz de operar con mecanismos de decodificación especulativa (DFlash-2), según descripción del autor.
- Idioma inglés únicamente (`language: en`); no se declaran capacidades multilingües.
- No hay evidencia en la documentación proporcionada de capacidades de visión, audio o multimodalidad.

## Casos de uso

- Experimentación en interpretabilidad mecánica: uso como artefacto de investigación para estudiar los módulos "órganos" publicados por el autor (por ejemplo `organ16_cruxeval_mpu_55b.pt`) y comparar sus efectos respecto a un Qwen4-35B-A3B-Q4_K_M sin modificar.
- Investigación sobre decodificación especulativa: aprovechar los experimentos de "Zipfian-MoE DFlash-2 Co-Speculation" citados por el autor para estudiar el horizonte especulativo y medir throughput con `llama.cpp` o `vLLM`.
- Asistente conversacional en inglés en local: la licencia MIT y el formato GGUF Q4_K_M permiten desplegar el modelo con Ollama o llama.cpp en GPUs de gama alta o configuraciones multi-GPU.
- Evaluación de código Python en tareas CRUXEval: la model card afirma mejoras sobre el modelo base en ejecución y síntesis de código; utilizable como banco de pruebas para investigadores que trabajen con este benchmark.
- Benchmarking comparativo de modelos post-entrenamiento no convencionales: el modelo sirve para reproducir evaluaciones frente a Qwen4-35B-A3B directo y Think-256, contrastando las afirmaciones del autor.
- Docencia y divulgación de IA abierta: discusión crítica sobre el diseño de arquitecturas híbridas Mamba-transformer con módulos externos y sobre la reproducibilidad de resultados en modelos publicados fuera de cauces institucionales.

## Benchmarks y rendimiento

Los únicos datos disponibles proceden de las evaluaciones reportadas por el propio autor en la model card. No se han publicado verificaciones independientes.

| Benchmark | Modelo | Resultado reportado | Comparativa reportada |
|---|---|---|---|
| BIG-Bench Hard (27 tareas oficiales) | 55,5B (base NCPU-1.0) | 70,44% | 57,26% directo; 63,70% con Think-256 (+13,19 pp / +6,74 pp según autor) |
| BIG-Bench Hard (27 tareas) | Qwen2.5-1.5B + NCPU-1.0 | 58,00% | supera al 55,5B base sin modificar (57,26%) según autor |
| CRUXEval-O (real Python, 0/800 leakage) | 55,5B | 100,0% (100/100) | 98% en 7B, 94% en 1,5B (según autor) |
| CRUXEval-I (closed-loop) | 55,5B | 73,0% | frente a 46,0% de partida (+27,0 pp) |
| GSM8K | sin modificar tras cirugía | 95,0% | 95,0% (sin cambios apreciables) |

Advertencia: estas cifras están auto-reportadas y las metodologías de evaluación (por ejemplo "AUROC 1.0000", "KL 0.000000 b") no están documentadas de forma estándar. No se han publicado resultados de benchmarks en fuentes independientes a la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el repositorio ocupa 33,0 GB y los pesos base GGUF son de 30,64 GiB en Q4_K_M, por lo que una carga completa requiere del orden de 32–34 GB de VRAM más overhead de contexto KV.
- GPU recomendadas: tarjetas con al menos 40–48 GB de VRAM (A100 40/80 GB, L40S, H100, RTX A6000 48 GB, RTX 6000 Ada) para servir el modelo completo en una sola GPU.
- Configuraciones consumer: cabe en dos RTX 4090 24 GB o en RTX 3090/4090 en cuantizaciones más bajas (Q3/Q2 no disponibles en la documentación). No se recomienda en una sola GPU de 24 GB con Q4_K_M.
- Opciones de despliegue: llama.cpp, Ollama y vLLM son candidatos razonables por el formato GGUF; el autor no documenta recetas oficiales de despliegue ni scripts de servidor.
- Latencia y throughput: la model card cita 72,45 tok/s (1,585× sobre base) y 84,2 tok/s en Mate, atribuidos a DFlash-2; estas cifras proceden del autor y no están verificadas de forma independiente. No se documentan números para llama.cpp ni vLLM con hardware concreto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| CORTEX v1.1 (`unifiedenergy11/Qwen4-35B-A3B-CORTEX-v1.1`) | 55,5B (metadatos) / "35B-A3B" en nombre | No disponible | MIT | Hugging Face (2.449 descargas) | Modelo experimental, auto-reportado, no auditado |
| Qwen4-35B-A3B base (Q4_K_M) | ~35B (A3B) | No disponible | Según Qwen (no disponible en la documentación) | Disponible por el autor del modelo base | Base congelado sobre el que se aplican los órganos CORTEX |
| Qwen2.5-1.5B + NCPU-1.0 | 1,5B + órganos | No disponible | MIT según autor | Reportado en la model card | Mencionado como comparativa; resultados auto-reportados |
| Qwen3-series MoE (alternativas de referencia) | No disponible | No disponible | No disponible | No disponible | No se ha verificado equivalencia dentro de la información proporcionada |

Solo se dispone de las alternativas citadas por el propio autor. No hay comparativas con modelos de terceros verificables dentro de la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no hay evaluación de sesgos, toxicidad ni robustez documentada en la información disponible.
- Riesgo de alucinación: sin datos de evaluaciones de fidelidad; las metodologías propias del autor (stacks, gates, holonomía) no garantizan reducción de alucinaciones en uso general.
- Limitación de idioma: el modelo declara únicamente inglés (`language: en`), con rendimiento en castellano no evaluado.
- Limitación de contexto: la longitud de contexto del modelo base no se documenta y no debe asumirse.
- Linaje no verificado: el "modelo base" citado (`Qwen4-35B-A3B-Q4_K_M`) no tiene publicador identificado en la documentación; la existencia de un "Qwen4-35B-A3B" oficial en la fecha del modelo debe comprobarse antes de uso en producción.
- Licencia MIT otorgada por un tercero sobre una supuesta base de la que no se aclaran las obligaciones originales: riesgo legal en producción comercial si el modelo base tiene términos más restrictivos.
- Métricas auto-reportadas con notación atípica (AUROC 1.0000, KL 0.000000 b, R² de 0,96) sin indicar tamaños de muestra, particiones ni scripts públicos: no apto como evidencia científica sin replicación.
- Granularidad de versiones confusa: la model card describe 31 checkpoints `.pt`, tags de versión congelados y múltiples papers numerados sin revisión por pares; la versión "v1.1" del repositorio corresponde a uno de los tags antiguos, mientras que `main` apunta a v6.0.
- Nomenclatura inconsistente entre "35B-A3B" del nombre y 55,5B reportado en los metadatos: la carga del modelo puede no coincidir con la expectativa de recursos.
- Recomendación: tratar como prototipo de investigación; no desplegar en producción sin evaluación independiente del usuario y sin revisar la procedencia real del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/unifiedenergy11/Qwen4-35B-A3B-CORTEX-v1.1
- Repositorio GitHub del autor: https://github.com/jacksonjp0311-gif/cortex-artificial-cognition
- Paper XXV (Gauge-Geometric Cognitive Compute): https://jacksonjp0311-gif.github.io/cortex-artificial-cognition/gauge-geometric-compute-v83.html
- Paper XXIV (DFlash-2 Co-Speculation): https://jacksonjp0311-gif.github.io/cortex-artificial-cognition/cospeculative-cognition-v82.html
- Paper XXIII (Gauge-Field Cognition): https://jacksonjp0311-gif.github.io/cortex-artificial-cognition/gauge-field-cognition-v81.html
- Paper IX (Neural CPU + Algebraic Coprocessor): https://jacksonjp0311-gif.github.io/cortex-artificial-cognition/neural-cpu-algebraic-coprocessor.html
- Paper VIII (27/27 BBH blind modular brain): https://jacksonjp0311-gif.github.io/cortex-artificial-cognition/full-bbh27-blind-modular-brain.html
- Paper VII (Beyond Chain-of-Thought BBH): https://jacksonjp0311-gif.github.io/cortex-artificial-cognition/beyond-chain-of-thought-external-bbh.html
- Perfil X/Twitter del autor: https://x.com/unifiedenergy11
