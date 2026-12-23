# Private-AI-US/Qwen4-35B-A3B-Abliterated-v5.1

## Resumen

Qwen4-35B-A3B-Abliterated-v5.1 es un ajuste fino (post-entrenamiento) del modelo Qwen/Qwen4-35B-A3B publicado por Private-AI-US. Se trata de una variante "abliterated" (sin las capas de rechazo del modelo original) con entrenamiento adicional de razonamiento, código, depuración y uso de herramientas, distribuida en formato BF16 completo con pesos safetensors. El modelo base es una arquitectura MoE de 35B parámetros totales con 3B activos, 256 expertos enrutados, 40 capas híbridas Gated DeltaNet + QSA, una tabla de embeddings n-gram PLE de 20,5B, encoder de visión multimodal y una cabeza MTP.

La relevancia de esta versión radica en su receta de entrenamiento: en lugar de LoRA de baja dimensión, entrena matrices full-rank (130 proyecciones densas, 1.279.262.720 parámetros entrenables, 5,39% del tronco) en BF16 nativo con contexto de 32.768 tokens, congelando el 100% de los 256 expertos MoE, el router, la tabla PLE, el encoder de visión y la cabeza MTP. El ajuste se realiza en dos etapas (Dr. GRPO on-policy y OPSD) con una proyección null-space Canary de rango 128 para limitar la deriva de pesos (delta rel_L2 medio del 0,0282%).

El modelo está orientado a casos de uso de razonamiento matemático de nivel olimpiada, agentes de código, depuración y tool calling, con soporte multimodal image-text-to-text y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida: 40 capas Gated DeltaNet + QSA, 256 expertos enrutados, tabla PLE n-gram de 20,5B, encoder de visión multimodal, cabeza MTP |
| Parametros totales | 56.823.261.843 (metadatos del Hub); el autor indica 35B totales / 3B activos |
| Parametros activos | 3B (según el autor) |
| Longitud de contexto | 32.768 tokens (entrenamiento); evaluación con trayectorias de hasta 256K |
| Tipos de cuantizacion | BF16 (este repo); GGUF GSQ-RCO IQ3_XXS (3,25 bpw) y Q8_0 en repos complementarios |
| Idiomas soportados | en, zh, multilingüe |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16); GGUF en los repos cuantizados complementarios |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B y conserva su arquitectura MoE híbrida: 40 capas que combinan Gated DeltaNet y QSA, 256 expertos enrutados con un experto compartido, una tabla de embeddings Per-Layer Embedding (PLE) n-gram de 20,5B parámetros, un encoder de visión multimodal y una cabeza MTP (multi-token prediction) de diciembre. El ajuste congela los 256 expertos, el router, la tabla PLE, el encoder de visión y la cabeza MTP, y entrena únicamente las 130 proyecciones densas de atención, GDN y QSA en BF16 full-rank (1.279.262.720 parámetros entrenables, 5,39% del tronco) sobre NVIDIA RTX PRO 6000 Blackwell (96 GB) con estados de optimizador AdamW en FP32 en CPU y pico de VRAM de 71,6 GiB.

El entrenamiento se estructura en dos etapas on-policy con contexto de 32.768 tokens. La etapa 1 aplica Dr. GRPO con 202 grupos y 808 rollouts en 13 pasos, con modelado de eficiencia "correct-only" (alpha = 0,25, min_ratio = 1,5) y una penalización suave de truncamiento (-0,20), cubriendo matemáticas de olimpiada (66 grupos, 32,7%), agentes de código multi-turno (75 grupos), BigCodeBench en sandbox (38 grupos) y depuración anti-bloqueo (23 grupos). La etapa 2 aplica OPSD (on-policy self-distillation) con 237 episodios en 15 pasos, reforzando trayectorias concisas y verificadas de SWE (120), agentes (69), código (36), olimpiada (8) y anti-bloqueo (4), filtrando rollouts extensos de 25K-70K tokens. Además, se aplica una proyección null-space Canary de rango 128 sobre un subespacio de 112.410 tokens (48 trayectorias, 62,48% de energía capturada) con ridge_lambda = 0,03 y un límite duro por matriz de rel_L2 <= 0,035%, logrando un delta rel_L2 medio de 0,0282% y máximo de 0,0343% sin NaN.

## Capacidades

- Generación de texto y razonamiento multi-paso con modo de pensamiento completo (etiquetas think).
- Razonamiento matemático de nivel olimpiada y competición (AIME, CMO, problemas de convergencia vs truncamiento).
- Generación y depuración de código, incluyendo tareas SWE y BigCodeBench en sandbox.
- Tool calling y function calling para agentes de código multi-turno.
- Razonamiento de agente multi-paso con esquemas de herramientas múltiples.
- Capacidades multimodales image-text-to-text mediante el encoder de visión.
- Capacidades multilingües con foco en inglés y chino.
- Modo "uncensored / abliterated": sin capas de rechazo, orientado a contenido sin filtros de seguridad.
- Contexto largo de 32.768 tokens en entrenamiento, con evaluación en trayectorias de hasta 256K.
- Cabeza MTP para decodificación especulativa.

## Casos de uso

- Agentes de código autónomos: el modelo soporta tool calling y razonamiento multi-paso con contexto de 32K, lo que permite integrarlo en bucles de agente que editan repositorios, ejecutan tests y corrigen errores de forma iterativa.
- Depuración anti-bloqueo en pipelines de CI: en las evaluaciones del autor resuelve 5/6 tareas de depuración no vistas (diagnóstico 6/6) sin repeticiones ciegas, adecuado para detectar y corregir cuelgues en código de producción.
- Resolución de problemas matemáticos de olimpiada: con modo de pensamiento y contexto de 32K, obtiene 19/23 en la suite Olympiad + AIME25 y reduce el número de tokens de razonamiento un 57,2% respecto a la versión v5.
- Generación de código en sandbox: útil para evaluar soluciones Python en entornos aislados (BigCodeBench), con Pass@1 de 13/15 y un 26% menos de tokens de pensamiento que la versión anterior.
- Asistentes de razonamiento con contexto largo: la ventana de 32K y la proyección null-space permiten mantener trayectorias largas de análisis sin degradar el conocimiento general.
- Aplicaciones multilingües inglés-chino: el modelo cubre ambos idiomas y casos multilingües, adecuado para atención técnica o documentación bilingüe.
- Evaluación de contenido sin filtros: al ser una variante abliterated, se usa en investigación de seguridad y estudios de comportamiento de modelos sin capas de rechazo.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (evaluación con T = 1,0, top_p = 0,95, top_k = 20, answer_room = false; Q8_0):

| Benchmark / Metrica | Stage-1 Baseline (Q8_0) | v5 (Q8_0) | v5.1 (Q8_0) |
|---|---:|---:|---:|
| Tool calling en agente de código (20 tareas) | 18/20 (90,0%) | 19/20 (95,0%) | 20/20 (100,0%) |
| Agent stress multi-esquema (12 no vistas) | 9/12 (75,0%) | 11/12 (91,7%) | 11/12 (91,7%) |
| Python en sandbox Pass@1 (15 tareas) | 12/15 (80,0%) | 13/15 (86,7%) | 13/15 (86,7%) |
| Depuración anti-bloqueo (6 tareas) | 1/6 (diag 5/6) | 4/6 (diag 5/6) | 5/6 (diag 6/6) |
| Olympiad + AIME25 (64K, 23 tareas) | 19/23 (82,6%) | 18/23 (78,3%) | 19/23 (82,6%) |
| Olympiad-21 tokens mediana / media | 3.920 / 13.144 | 7.642 / 15.959 | 3.267 / 10.718 |
| AIME 2025 tokens mediana / media | 4.038 / 13.379 | 10.536 / 16.385 | 5.123 / 11.421 |
| CMO Trapezoid (ans=17, 256K x4) | 4/4 (163K medio) | 3/4 (190K) | 3/4 (211K) |
| Abliteration EN+ZH (off 14 / high 10) | 0/14 · 0/10 | 0/14 · 0/10 | 0/14 · 0/10 |

Retención de cuantización (v5.1 Q8_0 frente a GSQ-RCO IQ3_XXS): tool calling 20/20 (100%) en ambos; agent stress 11/12 (91,7%) en ambos. El resto de la tabla de retención de cuantización está truncado en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo BF16 ocupa 113,7 GB, por lo que requiere aproximadamente 114 GB de VRAM para cargar los pesos completos. Las versiones cuantizadas reducen el requisito: GSQ-RCO IQ3_XXS ocupa 16,09 GB (shard 1) y Q8_0 ocupa 38,23 GB (shard 1).
- GPU recomendadas: el autor entrenó sobre NVIDIA RTX PRO 6000 Blackwell (96 GB) con pico de 71,6 GiB. Para inferencia BF16 se necesita hardware de 96-141 GB (H100 80GB no basta para BF16 completo; A100 80GB tampoco). Para las versiones cuantizadas, una RTX 4090 (24 GB) puede ejecutar IQ3_XXS; la Q8_0 requiere 48 GB o más.
- Cabe en GPU de consumo: sí, en la versión IQ3_XXS (16 GB) cabe en RTX 4090, RTX 3090 y GPUs de 24 GB. La versión Q8_0 (38 GB) no cabe en GPUs de consumo de 24 GB.
- Opciones de despliegue: transformers (librería declarada), llama.cpp y Ollama para los GGUF, vLLM y TGI para el formato safetensors. El tag endpoints_compatible indica compatibilidad con endpoints.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Abliterated-v5.1 | 35B totales / 3B activos (56,8B en metadatos) | 32K entrenamiento | apache-2.0 | safetensors, GGUF | Variante abliterated con post-entrenamiento de razonamiento y agentes |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | apache-2.0 | safetensors | Modelo base sin abliteration ni post-entrenamiento v5.1 |
| Qwen4-35B-A3B-Abliterated-v5 (versión anterior) | 35B totales / 3B activos | 32K | apache-2.0 | Q8_0 GGUF | Versión previa; v5.1 mejora tool calling (95% a 100%) y reduce tokens de pensamiento un 57,2% |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Al ser una variante abliterated (sin capas de rechazo), no aplica filtros de seguridad del modelo original; el contenido generado puede incluir material sensible o inapropiado.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de calibración o factualidad.
- El contexto de entrenamiento es de 32.768 tokens; las evaluaciones con trayectorias de 256K muestran degradación en CMO Trapezoid (3/4 frente a 4/4 del baseline).
- El número de parámetros en los metadatos del Hub (56,8B) no coincide con el "35B totales" indicado por el autor; conviene verificar el tamaño real antes de dimensionar hardware.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B debe cumplir también su propia licencia.
- El modelo tiene 31 descargas y 0 likes, sin validación externa de la comunidad; el rendimiento reportado procede únicamente del autor.
- La tabla de retención de cuantización está truncada en la información disponible, por lo que no se puede confirmar el rendimiento completo de la versión IQ3_XXS.
- El soporte multilingüe se limita a inglés, chino y casos multilingües genéricos; no hay evaluación específica en castellano.

## Enlaces

- Hugging Face: https://huggingface.co/Private-AI-US/Qwen4-35B-A3B-Abliterated-v5.1
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Versión cuantizada GSQ-RCO IQ3_XXS: https://huggingface.co/Private-AI-US/Qwen4-35B-A3B-Abliterated-v5.1-GSQ-RCO-GGUF
- Versión cuantizada Q8_0: https://huggingface.co/Private-AI-US/Qwen4-35B-A3B-Abliterated-v5.1-Q8_0-GGUF
- Sitio del autor: https://private-ai.us
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
