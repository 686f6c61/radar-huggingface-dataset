# saimcodes/Qwen4-35B-A3B-S8-Turbo-GGUF

## Resumen

Qwen4-35B-A3B-S8-Turbo-GGUF es una conversión y re-cuantización comunitaria del modelo Qwen4-35B-A3B de Alibaba, publicada por el usuario saimcodes. Se trata de un modelo de lenguaje de tipo Mixture-of-Experts (MoE) con 35B de parámetros en los expertos enrutados y una tabla de engramas por capa de 20B, lo que suma 56,38B de parámetros totales. El objetivo declarado es ejecutar el modelo completamente offline en dispositivos ARM64 con solo 4 GB de RAM, como un Samsung Galaxy S8 (Exynos 8895, Mali-G71 MP20) sin root.

La aportación principal del repositorio no es el modelo base, sino el formato "S8-Turbo": una re-cuantización de 489 matrices densas a Q4_0 y Q8_0 que reduce el tamaño del shard 1 en unos 224,5 MiB respecto al original de Unsloth, manteniendo intactos los 123 tensores de expertos enrutados. Incluye además un drafter especulativo opcional DFlash en Q4_0 (234 MB) y un script reproducible de conversión. La licencia es Apache-2.0.

El modelo es relevante porque demuestra que un MoE de 56B puede ejecutarse en hardware móvil de 2017 mediante streaming de expertos por mmap y reparto híbrido CPU (NEON) más GPU (OpenCL), aunque a velocidades de decodificación de 2-4 tokens por segundo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con tabla de engramas n-gram por capa; capas con GATED_DELTA_NET |
| Parámetros totales | 56,38B (35B MoE + 20B tabla de engramas) |
| Parámetros activos | No disponible (top-k variable según configuración, k=4 a k=8) |
| Longitud de contexto | No disponible (las pruebas usan ventanas de caché de 350-800 MiB, no tokens) |
| Tipos de cuantización | Q4_0, Q8_0 (matrices densas); IQ1_S, IQ2_XXS, IQ1_M, IQ2_XS, Q4_K (expertos); IQ4_NL (tabla de engramas) |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (dos shards) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture-of-Experts con 35B de parámetros en expertos enrutados y una tabla de engramas n-gram por capa de 20B de parámetros adicionales, totalizando 56,38B. El repositorio menciona capas con GATED_DELTA_NET, un mecanismo de atención lineal o híbrido, y el motor de ejecución aplica un "fused single-pass GATED_DELTA_NET". Los 123 tensores de expertos enrutados (7,85 GB) se mantienen sin modificar respecto a la cuantización UD-IQ1_S de Unsloth, mientras que 489 matrices densas de las capas blk.0 a blk.40 se re-cuantizan a Q4_0 y Q8_0.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La innovación técnica destacable del repositorio es el motor BigMoeOnEdge, que usa mapeo mmap con MADV_RANDOM para mantener residentes solo 15-30 MiB de páginas dispersas de la tabla de engramas por token, y un esquema de streaming de expertos con caché de 350-800 MiB que logra tasas de acierto del 72-88%. También incluye un drafter especulativo DFlash en Q4_0 con aceptación del 61,2-72,9% en offload completo a GPU.

## Capacidades

- Generación de texto en inglés y chino.
- Razonamiento de sentido común y matemáticas básicas (supera la prueba del bate y la pelota, smoke test incluido en los benchmarks).
- Ejecución offline en dispositivos ARM64 Android sin root.
- Streaming de expertos MoE con caché en RAM limitada (4 GB).
- Decodificación especulativa opcional mediante drafter DFlash Q4_0.
- Reparto híbrido CPU (NEON ARMv8.0-A) y GPU (Mali-G71 OpenCL con arm_dot_acc).
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Inferencia offline en móviles de gama antigua: el modelo puede ejecutarse en un Galaxy S8 de 2017 con 4 GB de RAM sin conexión, usando streaming de expertos y caché de 800 MiB, a 2,5-3,9 tok/s en modo Turbo.
- Investigación en decodificación especulativa para MoE: el drafter DFlash Q4_0 permite experimentar con aceptación del 61-73% en dispositivos de 6-12 GB de RAM con offload completo a GPU.
- Evaluación de motores de inferencia en edge: el repositorio publica parches para NEON ARMv8.0-A y OpenCL Mali-G71, útiles para desarrolladores que adaptan runtimes de GGUF a hardware móvil.
- Pruebas de reproducibilidad de cuantización: el script make-s8-turbo-gguf.py permite regenerar el shard 1 desde el UD-IQ1_S de Unsloth, útil para validar pipelines de re-cuantización.
- Asistentes conversacionales locales de bajo consumo: con modo chatml y ventana de caché de 350 MiB, puede integrarse en una APK Android (16,5 KB) para respuestas en inglés o chino sin red.
- Docencia y demostraciones de arquitecturas MoE: el modelo sirve para ilustrar cómo funciona el enrutamiento top-k (k=4 a k=8) y el compromiso entre calidad (perplejidad 2,24-3,42) y velocidad en hardware restringido.

## Benchmarks y rendimiento

Los benchmarks publicados son mediciones en dispositivo (Galaxy S8 SM-G950F, Android 9, sin root, modo avión) con el motor híbrido CPU+GPU. No son benchmarks estándar de NLP (MMLU, HumanEval, GSM8K), sino métricas de velocidad, acierto de caché y perplejidad sobre una muestra de 113 tokens.

| Configuración | Decodificación | Prefill | Lectura de expertos | Acierto de caché | Perplejidad (113 tok) | Bate y pelota |
|---|---:|---:|---:|---:|---:|---|
| v3.0 Turbo CLI (k=4, c=800, Mali) | 2,54-3,874 tok/s | 4,3 tok/s | 5,58-5,88 MiB/tok | 80,5-81,5% | 3,42 | Pasa |
| v3.0 Quality CLI (k=6, c=800, Mali) | 2,35-3,441 tok/s | 3,4 tok/s | 8,71-9,58 MiB/tok | 74,5-81,5% | 2,62 | Pasa |
| v3.0 Safe-RAM CLI (k=4, c=600) | 3,553 tok/s | 4,2 tok/s | 9,05 MiB/tok | 74,4% | 3,42 | Pasa |
| v3.0 APK Android en vivo (c=350, Mali) | 2,11-3,0 tok/s | 3,8 tok/s | 6,8-16 MiB/tok | 72-88% | 2,62 | Pasa |
| v3.0 enrutamiento completo (k=8, c=800) | 1,476-1,968 tok/s | 2,9 tok/s | 77,55-77,74 MiB/tok | 56,8-57,2% | 2,24 | Pasa |
| v1.0 baseline (UD-IQ1_S, k=8, c=0) | 1,052 tok/s | 2,1 tok/s | 224,0 MiB/tok | 0% | 2,24 | Pasa |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM: el objetivo declarado es 4 GB de RAM en dispositivos ARM64 Android. El shard 1 ocupa 9,52 GB en disco y el shard 2 (tabla de engramas) 11,52 GB, pero solo se mantienen residentes 15-30 MiB de páginas dispersas por token gracias a mmap con MADV_RANDOM.
- Caché de expertos: 350-800 MiB según configuración (800 MiB en modo Turbo/Quality, 350 MiB en la APK Android en vivo).
- GPU recomendadas: Mali-G71 MP20 (Galaxy S8) para offload del head de salida con OpenCL arm_dot_acc. El drafter DFlash requiere GPU con offload completo (6-12 GB de RAM) para ser competitivo.
- Cabe en GPU de consumo: no está documentado para GPUs de escritorio (RTX 4090, etc.); el diseño está orientado a SoC móviles ARMv8.
- Opciones de despliegue: motor propio bmoe-cli (BigMoeOnEdge) con parches NEON ARMv8.0-A y OpenCL Mali; APK Android de 16,5 KB. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: decodificación de 1,05 a 3,87 tok/s según configuración; prefill de 2,1 a 4,3 tok/s; lectura de expertos de 5,58 a 224 MiB/tok.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-S8-Turbo (este) | 56,38B totales (35B MoE + 20B engramas) | No disponible | 2,5-3,9 tok/s en Galaxy S8; perplejidad 2,24-3,42 | Apache-2.0 | GGUF en Hugging Face (shard 1) + shard 2 de Unsloth |
| Qwen4-35B-A3B UD-IQ1_S (Unsloth) | 56,38B totales | No disponible | 1,052 tok/s en S8 (baseline v1.0); perplejidad 2,24 | Apache-2.0 | GGUF en Hugging Face |
| DFlash Q4_0 drafter (incluido) | No disponible (234 MB) | No disponible | Aceptación 61,2-72,9%; 2,78-3,05 tok/verify | Apache-2.0 | GGUF en este repositorio |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés y chino; no hay evidencia de capacidades multilingües adicionales.
- El rendimiento en dispositivo es muy bajo (1-4 tok/s), insuficiente para aplicaciones interactivas en tiempo real.
- Los benchmarks publicados son smoke tests (muestra de 113 tokens, prueba del bate y la pelota), no evaluaciones exhaustivas de calidad.
- El shard 2 no está incluido en el repositorio: debe descargarse de Unsloth y renombrarse manualmente; sin él, el modelo no funciona.
- El drafter DFlash Q4_0 no es viable en dispositivos de 4 GB de RAM por las asignaciones ION de Mali no paginables; solo se recomienda en equipos de 6-12 GB.
- La re-cuantización de matrices densas a Q4_0/Q8_0 puede degradar la calidad respecto al original UD-IQ1_S, aunque la perplejidad medida es similar (2,24-3,42).
- Riesgo de alucinación no evaluado en la información disponible.
- El motor bmoe-cli es un desarrollo comunitario con parches específicos para Exynos 8895 y Mali-G71; la portabilidad a otros SoC no está garantizada.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y la cuantización de Unsloth deben respetar sus propios términos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/saimcodes/Qwen4-35B-A3B-S8-Turbo-GGUF
- Modelo base en Hugging Face: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Código fuente y parches: https://github.com/saim-x/qwen4-35b-a3b-s8
- Blog técnico con grabaciones: https://saim-x.github.io/qwen4-35b-a3b-s8/blog/
- Logs de benchmarks: https://github.com/saim-x/qwen4-35b-a3b-s8/blob/master/benchmarks/s8-v3-raw-logs.txt
- Traza por token: https://github.com/saim-x/qwen4-35b-a3b-s8/blob/master/benchmarks/s8-v3-per-token.csv
