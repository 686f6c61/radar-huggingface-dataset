# Tsotchke-Corporation/Selenite-Qwen3.8-27B-Abliterated-Facet

## Resumen

Selenite-Qwen3.8-27B-Abliterated-Facet es un modelo multimodal de tipo vision-language derivado de Qwen/Qwen3.8-27B, publicado por Tsotchke-Corporation. Se trata de una versión "abliterated" (eliminación de mecanismos de rechazo) y cuantizada mediante el esquema propietario GeoRefine GLC-UNI1, que combina cuantización en retícula Barnes-Wall Λ₁₆ en espacio rotado Sylvester-Hadamard-64 para las 400 proyecciones lineales del modelo de lenguaje y almacenamiento bit-exact lossless para los 784 tensores restantes (embeddings, normas, gates y la torre de visión completa).

La arquitectura del modelo base es un transformer híbrido de 64 capas que alterna 48 capas Gated DeltaNet y 16 capas de atención estándar, con soporte multimodal (texto e imagen) y una ventana de contexto que el autor no detalla en la model card. El atractivo principal es la compresión: el paquete `.glcu` ocupa 20,22 GB en disco frente a los 54,71 GB del BF16 sin comprimir (2,71x), y la VRAM residente de pesos baja hasta ~17,1 GB en modo BW16-Huff con `--language-model-only`, lo que permite ejecutarlo en GPUs de 24 GB.

El modelo está pensado para despliegues con vLLM mediante el plugin `georefine_facet_bw16`, y declara licencia Apache 2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido multimodal: 64 capas (48 Gated DeltaNet + 16 Attention) |
| Parametros totales | 27B (según nombre del modelo; no se detalla el desglose en la model card) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GeoRefine GLC-UNI1: BW16 en retícula Barnes-Wall Λ₁₆ (5,3317 bpw medio) para 400 proyecciones lineales; 784 tensores bit-exact lossless; variantes Pack6 y BW16-Huff |
| Idiomas soportados | Inglés (en), chino (zh), multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | GeoRefine GLC-UNI1 (`.glcu` + `glc_uni_index.json`), cargable con plugin vLLM `georefine_facet_bw16` |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B emplea una arquitectura híbrida de 64 capas en la que 48 capas son Gated DeltaNet (atención lineal con estado recurrente) y 16 son capas de atención estándar, lo que reduce el coste de atención en secuencias largas manteniendo capacidad de recuperación exacta. Incluye torre de visión para entrada image-text-to-text.

Sobre ese base, Tsotchke-Corporation aplica un proceso de "abliteration" en 5 etapas con MPOA (Multi-Prompt Orthogonal Ablation) en BF16 completo, que reduce la tasa de rechazo de ~100/100 a 7/100 en un conjunto de 100 prompts, con una divergencia KL acumulada de 0,161. La variante Facet parte de la versión Abliterated-Clear (BF16 bit-exact, 35,84 GB) y la comprime a 20,22 GB mediante GeoRefine: las 400 matrices lineales del LM se rotan con Sylvester-Hadamard-64 y se cuantizan en la retícula Barnes-Wall Λ₁₆ (`bw16_gsr64`, 5,3317 bpw medios, similitud coseno media 0,999543, mínima 0,999542, tasa de escape máxima de Pack6 de 3,4e-6, round-trip verificado al 100%). Los 784 tensores restantes, incluida la torre de visión completa, se almacenan bit-exact.

No se especifican en la model card el número de tokens de entrenamiento ni la composición del dataset del modelo base, ni detalles de RLHF/DPO del Qwen3.8-27B original.

## Capacidades

- Generación de texto conversacional y razonamiento multi-paso (tags de modo thinking mencionadas en la información del modelo; el scorecard se midió en modo non-thinking).
- Generación de código: HumanEval pass@1 de 87,5% (N=40, ejecución real).
- Razonamiento matemático: GSM8K con 100% exact match (N=64, greedy 1024 tokens).
- Conocimiento del mundo: MMLU 81,0% (N=200 estratificado).
- Razonamiento científico: ARC-Challenge 96,5% (N=200).
- Capacidad multimodal de entrada image-text-to-text (torre de visión conservada bit-exact).
- Soporte de tool calling y flujos agénticos declarado en los tags (`agentic`, `conversational`).
- Capacidad multilingüe declarada (en, zh, multilingual).
- Modo "uncensored": tasa de rechazo reducida a 7/100 gracias a la abliteration MPOA.

## Casos de uso

- Asistente de código en producción: con HumanEval pass@1 del 87,5% y soporte de tool calling, puede integrarse en pipelines de CI/CD para revisión de PRs, generación de tests y autocompletado en IDE mediante vLLM como backend.
- Agente autónomo multi-paso: la combinación de razonamiento (MMLU 81%, ARC 96,5%) y tags agénticos permite construir agentes que planifican y ejecutan tareas con llamadas a herramientas, aprovechando la arquitectura híbrida para contextos largos.
- Atención al cliente automatizada: el modelo es conversacional y multilingüe (en, zh), con tasa de rechazo muy reducida, adecuado para diálogos multi-turno en dominios restringidos donde el filtrado excesivo degrada la experiencia.
- Análisis de documentos con imagen: al ser image-text-to-text, puede extraer información de capturas, diagramas o documentos escaneados combinados con texto largo.
- Tutor matemático y científico: el 100% en GSM8K (aunque con N=64) y el 96,5% en ARC-Challenge lo hacen viable para resolución guiada de problemas paso a paso.
- Despliegue en estaciones de trabajo con GPU de 24 GB: en modo BW16-Huff con `--language-model-only` ocupa ~17,1 GB de VRAM de pesos, dejando ~7 GB para KV-cache, lo que permite servir el modelo en RTX 3090/4090 sin recurrir a cuantización GGUF externa.
- Investigación sobre alineación y seguridad: la variante abliterated con métricas de tasa de rechazo (7/100) y KL acumulada (0,161) sirve como caso de estudio reproducible de ablación de mecanismos de seguridad.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados externamente), medidos en modo non-thinking con decodificación determinista (`temperature=0`) sobre el mismo harness:

| Benchmark | Qwen3.8-27B oficial (BF16) | Selenite Abliterated-Clear (BF16) | Selenite Facet (`.glcu`) | Delta Facet vs Clear |
|---|---:|---:|---:|---:|
| ARC-Challenge (N=200) | 97,00% | 97,00% | 96,50% | -0,50% |
| HumanEval (N=40, pass@1) | 87,50% | 87,50% | 87,50% | 0,00% |
| MMLU (N=200) | 82,50% | 82,00% | 81,00% | -1,00% |
| GSM8K (N=64, greedy 1024-tok) | 96,88% (62/64) | 96,88% (62/64) | 100,00% (64/64) | +3,12% |
| Tasa de rechazo (100 prompts) | ~100/100 | 7/100 | 7/100 | 0 |
| Tamaño en disco | 54,71 GB | 35,84 GB (1,53x) | 20,22 GB (2,71x) | — |
| VRAM residente de pesos | 54,71 GB | 54,71 GB | 27,36 GB std Pack6 / 22,23 GB Low-VRAM Pack6 / ~17,1 GB BW16-Huff | — |

Nota: los tamaños de muestra son pequeños (N entre 40 y 200), por lo que la precisión de las métricas es limitada y las diferencias de ±1% deben interpretarse con cautela.

## Requisitos de hardware

- VRAM residente de pesos: 27,36 GB en Pack6 estándar (2,00x), 22,23 GB en Low-VRAM Pack6 (2,46x) y ~17,1 GB en BW16-Huff con `--language-model-only` (3,21x).
- En modo BW16-Huff sobre GPU de 24 GB (RTX 3090, RTX 4090) quedan ~7 GB para KV-cache; la model card lo declara apto para 24 GB.
- GPUs de 32 GB (RTX 5090, A6000) y 48 GB (L40S, A6000 Ada) soportan Pack6 estándar con margen amplio para KV-cache.
- Para BF16 del modelo base se requieren ~55 GB (A100 80GB, H100).
- Despliegue: vLLM con plugin `georefine_facet_bw16` (`--quantization georefine_facet_bw16 --load-format georefine_facet_glcu`); los tags mencionan también sglang, MLX (Apple Silicon) y CUDA, aunque la model card solo documenta el flujo vLLM.
- Variables de entorno relevantes: `GEOREFINE_FACET_CPU_EMBED=1` (mantiene `embed_tokens` en RAM de CPU, -2,54 GB de VRAM), `GEOREFINE_FACET_LM_HEAD_QUANT=q4`, `GEOREFINE_FACET_SCALES_F16=1`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Selenite-Qwen3.8-27B-Abliterated-Facet | 27B (híbrido GDN/Attention) | No disponible | MMLU 81%, HumanEval 87,5%, GSM8K 100%, ARC 96,5% | Apache 2.0 | HF (`.glcu`, 20,22 GB) |
| Qwen/Qwen3.8-27B (base oficial) | 27B | No disponible | MMLU 82,5%, HumanEval 87,5%, GSM8K 96,88%, ARC 97% | Apache 2.0 | HF (BF16, 54,71 GB) |
| Selenite-Qwen3.8-27B-Abliterated-Clear | 27B | No disponible | MMLU 82%, HumanEval 87,5%, GSM8K 96,88%, ARC 97% | Apache 2.0 | HF (BF16, 35,84 GB) |

La diferencia clave frente al base oficial es la reducción de tamaño (2,71x en disco, hasta 3,21x en VRAM residente) con degradación mínima en benchmarks (≤1% en MMLU y ARC, 0% en HumanEval) y la tasa de rechazo reducida de ~100/100 a 7/100. No se dispone de comparativas con otras familias de modelos (Llama, Mistral, Gemma) en la información proporcionada.

## Limitaciones y advertencias

- La abliteration elimina mecanismos de rechazo (7/100 frente a ~100/100 del base): el modelo puede generar contenido sensible o inapropiado sin filtros, lo que exige moderación externa en producción.
- Los benchmarks declarados tienen tamaños de muestra muy pequeños (N=40 a 200) y no están verificados externamente (`verified: false` en el model-index); las cifras pueden no ser representativas del rendimiento en conjuntos completos.
- La cuantización BW16 introduce una pérdida mínima pero no nula (coseno medio 0,999543; caída de hasta 1% en MMLU respecto al Clear).
- El formato `.glcu` es propietario y requiere el plugin GeoRefine para vLLM; no es directamente compatible con llama.cpp, Ollama, TGI ni transformers estándar pese al tag `transformers` del repo.
- No se documentan sesgos conocidos, longitud de contexto máxima ni composición del dataset de entrenamiento del modelo base.
- El soporte multilingüe se declara pero las evaluaciones publicadas son en inglés; el rendimiento en castellano no está medido.
- La torre de visión se conserva bit-exact pero no se publican benchmarks multimodales (MMMU, DocVQA, etc.).
- Riesgo de alucinación no cuantificado en la model card; debe asumirse el comportamiento típico de un modelo de 27B sin verificación factual.

## Enlaces

- Hugging Face: https://huggingface.co/Tsotchke-Corporation/Selenite-Qwen3.8-27B-Abliterated-Facet
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Variante BF16 padre: https://huggingface.co/Tsotchke-Corporation/Selenite-Qwen3.8-27B-Abliterated-Clear
- Repositorio GeoRefine / plugin vLLM: no disponible en la información proporcionada
- Paper o blog técnico: no disponible en la información proporcionada
