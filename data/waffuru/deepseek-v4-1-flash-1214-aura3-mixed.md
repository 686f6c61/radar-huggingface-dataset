# Waffuru/DeepSeek-V4.1-Flash-1214-AURA3-Mixed

## Resumen

DeepSeek-V4.1-Flash-1214-AURA3-Mixed es una cuantización de precisión mixta (formato `aura3-mixed`, combinación de G6 y G7 con calibración Block-64 Cholesky GPTQ) del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`, publicada por el usuario Waffuru mediante su herramienta `wbutter`. El modelo base es un transformer MoE (mixture of experts) de DeepSeek con 15.360 expertos enrutados, atención MLA, conexiones residuales hiperconectadas (mHC) y tablas de búsqueda Engram dispersas. La cuantización reduce el peso de 510,29 GB a 252,11 GB, con una media efectiva de 2,61 bits por peso.

El interés de esta ficha radica en que demuestra una estrategia de cuantización extrema (por debajo de 3 bpw en los expertos) combinada con streaming desde SSD, que permite ejecutar un modelo MoE de gran tamaño en equipos con memoria unificada de 64 GB (Apple Silicon Max) o en clústeres de dos DGX Spark de 128 GB. No obstante, las cifras de rendimiento publicadas (2,3–2,8 tok/s en M1 Max) reflejan que se trata de un modelo orientado a experimentación y despliegue con recursos muy limitados, no a inferencia de baja latencia en producción.

La ficha se basa exclusivamente en la model card y los metadatos del repositorio; no se dispone de información sobre el entrenamiento del modelo base ni de benchmarks estándar (MMLU, HumanEval, GSM8K) de esta cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención MLA, conexiones hiperconectadas (mHC), shared experts y tablas Engram dispersas; torre de visión y aligner preservados en BF16/F32 |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado; el repo ocupa 252,1 GB en cuantización de 2,61 bpw efectivos) |
| Parametros activos | No disponible (MoE con 15.360 expertos enrutados; no se indica el número de expertos activos por token) |
| Longitud de contexto | No disponible en la model card; los ejemplos de ejecución usan `--max-context 16384` |
| Tipos de cuantizacion | `aura3-mixed`: G7 (3,25 bpw) y G6 (2,25 bpw) con retícula E8 Block-64 y rotación RHT; calibración Block-64 Cholesky GPTQ en 6 dominios; embeddings, LM head, RMS norms, matrices mHC, routers y biases preservados en BF16/F32 |
| Idiomas soportados | No disponible (la calibración incluyó texto multilingüe, pero no se lista el conjunto de idiomas) |
| Licencia | MIT |
| Formato de pesos | Safetensors (48 shards) más `experts.mpack` opcional generado localmente con `wbutter pack-moe` y `routing_profile.json` (8,8 MB) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de DeepSeek con atención MLA (multi-head latent attention), conexiones residuales hiperconectadas (mHC), expertos compartidos (shared experts) y tablas Engram dispersas en las capas 1 y 14. La cuantización AURA v3 asigna precisión distinta según la sensibilidad de cada componente: G7 (3,25 bpw) a las capas de expertos enrutados externas (layers 0, 1, 38 y 39), a los expertos `mtp.{0..2}`, al tronco denso (atención MLA, shared experts, `engram.wkv`) y a ambas tablas Engram; G6 (2,25 bpw) a las capas intermedias de expertos (layers 2–37). Se preservan en BF16/F32 los embeddings, el LM head, las RMS norms, las matrices de hiperconexión, los routers (`ffn.gate`) y los biases de score de router.

La calibración GPTQ Block-64 Cholesky se realizó sobre 6 dominios: prosa general e instrucciones, texto multilingüe, matemáticas y razonamiento paso a paso, ingeniería de software (Rust, Python, C++, TypeScript, JavaScript, React, HTML, CSS), tool calling nativo en formato DSML y conversaciones multi-turno con trazas de razonamiento (etiquetas think). Se cuantificaron 40.630 tensores (36.864 en G6 y 3.766 en G7; 40.626 calibrados con GPTQ) y se preservaron 756. La SNR media de reconstrucción es de 8,11 dB, con verificación de norma Engram sobre 768.022.850 filas. No se dispone de información sobre el entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO).

## Capacidades

- Generación de texto conversacional con plantilla de chat nativa de DeepSeek-V4.1.
- Razonamiento paso a paso con trazas de razonamiento (etiquetas think), usadas en la calibración.
- Generación de código en Rust, Python, C++, TypeScript, JavaScript, React, HTML y CSS.
- Matemáticas y razonamiento aritmético paso a paso (ejemplo publicado: 17 × 23).
- Tool calling y function calling en formato nativo DSML, incluido en la calibración.
- Conversaciones multi-turno con contexto configurable (ejemplos con 16K tokens).
- Capacidad de visión mediante torre de visión y aligner preservados en BF16/F32, aunque se omiten en ejecución `spec_exec` solo de texto.
- Ejecución con streaming de expertos MoE y tablas Engram desde SSD, con prefetch de expertos y perfiles de enrutamiento para calentamiento de conjuntos calientes.
- Capacidades multilingües: la calibración incluyó texto multilingüe, pero no se detallan idiomas concretos.

## Casos de uso

- Experimentación con cuantización extrema en MoE: evaluar el impacto de 2,61 bpw efectivos en la calidad de generación y en la reconstrucción de pesos (SNR de 8,11 dB) frente al modelo base en FP8/MXFP4.
- Inferencia local en Apple Silicon de 64 GB: ejecutar un MoE de gran tamaño con streaming de expertos y tablas Engram desde NVMe, manteniendo el tronco residente de 5,64 GiB en memoria unificada y una caché MoE de 16–32 GiB.
- Despliegue en clúster de dos DGX Spark (256 GB): distribuir expertos y shards Engram con `--tp 2` sobre RDMA/RoCE o TCP, con caché MoE de 96 GB por nodo.
- Asistencia de programación en entornos con recursos limitados: el modelo está calibrado en seis lenguajes y frameworks (Rust, Python, C++, TypeScript, JavaScript, React, HTML, CSS) y soporta tool calling DSML para integrarse en flujos de edición de código.
- Razonamiento matemático y explicaciones paso a paso: útil para prototipos de tutores o asistentes que muestran el desarrollo de operaciones (el ejemplo publicado resuelve 17 × 23 con pasos).
- Agentes conversacionales multi-turno: la calibración incluye conversaciones multi-turno y trazas think, y el contexto configurable llega a 16K tokens en los ejemplos.
- Investigación sobre prefetch de expertos MoE: el `routing_profile.json` de 8,8 MB permite estudiar Markov expert prefetching y calentamiento de conjuntos calientes en sistemas con memoria limitada.

## Benchmarks y rendimiento

La model card publica mediciones end-to-end en Apple M1 Max con 64 GB de memoria unificada, con `wbutter generate --mode chat --greedy --max-tokens 64 --max-context 512`, haciendo streaming de expertos MoE y tablas Engram desde SSD:

| Prompt | Decode baseline (f32) | Decode optimizado (f16 + residual F32) | Huella pico (baseline → optimizado) |
|---|---|---|---|
| "Explain what a hash table is in two sentences." | 0,77 tok/s (83,45 s) | 2,47 tok/s (25,87 s, 3,22×) | 65,05 GB → 47,77 GB |
| "Write a Python function to check if a binary tree is balanced." | 0,69 tok/s (92,41 s) | 2,31 tok/s (27,71 s, 3,34×) | 64,04 GB → 46,97 GB |
| "What is 17 * 23? Show your steps briefly." | 1,17 tok/s (33,45 s) | 2,84 tok/s (17,59 s, 2,44×) | 64,51 GB → 46,59 GB |

No se registraron swaps en ninguna ejecución; el tiempo de carga en frío a caliente fue de 7,8 s a 14,3 s, incluyendo el precalentamiento del 50 % superior del conjunto caliente de expertos MoE en GPU. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM para inferencia: el tronco residente ocupa 5,64 GiB; los expertos enrutados suman 165,20 GB y las tablas Engram 79,87 GB, con un total de 252,10 GB en disco. Con streaming desde SSD, la huella pico medida en M1 Max de 64 GB es de 46,59–47,77 GB.
- Apple Silicon de 64 GB (M1/M2/M3/M4 Max): configuración recomendada con `BUTTER_MOE_CACHE_GB=32` (o 24/16 para más margen) y streaming de expertos fríos y tablas Engram desde NVMe.
- Apple Silicon Ultra de 256 GB o más (M3/M5 Ultra): residentes todos los expertos (165 GB) y el tronco (6 GB), unos 171 GB totales, con unos 75 GB libres para KV cache de contexto largo y macOS; las tablas Engram se transmiten desde SSD a unos 4,3 ms/token. Con 512 GB se puede añadir `BUTTER_ENGRAM_RESIDENT=1`.
- Clúster de dos DGX Spark de 128 GB (256 GB agregados): distribución con `--tp 2` sobre RDMA/RoCE o TCP y `BUTTER_MOE_CACHE_GB=96`.
- Opciones de despliegue: exclusivamente `wbutter` (librería `wbutter`, pipeline `text-generation`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 2,31–2,84 tok/s en M1 Max de 64 GB con streaming; carga en frío de 7,8–14,3 s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-AURA3-Mixed (esta ficha) | No disponible (MoE con 15.360 expertos; 252,1 GB a 2,61 bpw) | No disponible (ejemplos a 16K) | 2,31–2,84 tok/s en M1 Max 64 GB (streaming SSD) | MIT | Hugging Face, requiere `wbutter` |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| Otras cuantizaciones del mismo base (FP8/MXFP4) | No disponible | No disponible | No disponible | No disponible | Tamaño original de 510,29 GB frente a 252,11 GB de esta versión |

No se dispone de datos de parámetros, contexto ni rendimiento del modelo base ni de otras cuantizaciones en la información proporcionada, por lo que la comparativa se limita a tamaño y formato.

## Limitaciones y advertencias

- La cuantización a 2,61 bpw efectivos implica pérdida de calidad; la SNR media de reconstrucción es de 8,11 dB, un valor bajo que sugiere degradación notable respecto al modelo base.
- El rendimiento publicado es muy bajo (2,3–2,8 tok/s en M1 Max) y depende de streaming desde SSD; no es adecuado para producción de baja latencia.
- Requiere la librería `wbutter` y, para streaming, generar localmente `experts.mpack` con `wbutter pack-moe`; no hay soporte documentado en vLLM, llama.cpp, Ollama o TGI.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo día (15 de diciembre de 2026), sin validación comunitaria.
- El recuento de parámetros del repositorio no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.
- No se detallan los idiomas soportados ni se han publicado benchmarks estándar; el riesgo de alucinación y los sesgos del modelo base no están documentados en la información disponible.
- La licencia MIT se aplica a esta cuantización, pero no se especifican restricciones adicionales del modelo base; conviene verificar la licencia del base antes de uso comercial.
- El contexto máximo real no está documentado; los ejemplos usan 16K tokens, pero no se confirma el límite del modelo base.
- La torre de visión está preservada en BF16/F32, pero se omite en ejecución `spec_exec` solo de texto; el soporte multimodal no está documentado en detalle.

## Enlaces

- Hugging Face (esta cuantización): https://huggingface.co/Waffuru/DeepSeek-V4.1-Flash-1214-AURA3-Mixed
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
