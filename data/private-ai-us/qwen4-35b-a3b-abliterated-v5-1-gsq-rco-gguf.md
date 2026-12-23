# Private-AI-US/Qwen4-35B-A3B-Abliterated-v5.1-GSQ-RCO-GGUF

## Resumen

Qwen4-35B-A3B-Abliterated-v5.1-GSQ-RCO-GGUF es una cuantización GGUF en formato `IQ3_XXS` (3,25 bits por peso) del modelo Private-AI-US/Qwen4-35B-A3B-Abliterated-v5.1, un ajuste post-entrenamiento de Qwen/Qwen4-35B-A3B con las capas de rechazo eliminadas (abliteration) y entrenado a rango completo con contexto de 32.768 tokens. Lo publica Private-AI-US bajo licencia Apache 2.0 y está pensado para ejecutarse en GPUs de consumo con llama.cpp o strata.

El modelo es un Mixture-of-Experts (MoE) con 35B parámetros totales y aproximadamente 3B activos por token, según la nomenclatura A3B. Incluye un proyector de visión BF16 y una tabla n-gram PLE BF16 completa de 40,96 GB que se mapea en disco/RAM sin consumir VRAM, además de una cabeza MTP (multi-token prediction) para decodificación especulativa.

Su relevancia radica en que demuestra que una cuantización agresiva de 3,25 bpw puede igualar el rendimiento de `Q8_0` en tareas de agentes, tool calling y razonamiento matemático de olimpiada, manteniendo contexto largo (hasta 256K en pruebas) y capacidades multimodales en un shard principal de 16,09 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención densa, Gated DeltaNet (GDN), QSA y cabeza MTP; proyector de visión BF16 |
| Parámetros totales | 56.376.690.560 (metadatos del Hub); 35B nominales en el nombre del modelo; tabla n-gram PLE de 20,5B incluida aparte |
| Parámetros activos | ~3B (según nomenclatura A3B; no confirmado en la información disponible) |
| Longitud de contexto | 32.768 tokens en entrenamiento; evaluado hasta 256K en pruebas de CMO Trapezoid |
| Tipos de cuantización | `IQ3_XXS` (3,25 bpw) en shard principal; atención/GDN en `Q8_0`/BF16; tabla n-gram en BF16; proyector de visión en BF16; también existe versión `Q8_0` y BF16 safetensors |
| Idiomas soportados | en, zh, multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (2 shards + mmproj), safetensors BF16 en el repo base |

## Arquitectura y entrenamiento

El modelo base es un MoE de Qwen con 35B parámetros totales y ~3B activos, con bloques de atención densa combinados con Gated DeltaNet (GDN) y QSA. La versión v5.1 se entrenó a rango completo (sin LoRA) sobre 130 matrices densas de atención/GDN/QSA (1,28B parámetros) con `max_length = 32.768` en NVIDIA RTX PRO 6000 Blackwell de 96 GB, mediante un esquema en dos etapas de Dr. GRPO on-policy con convergencia inteligente y OPSD conciso. Se aplicó un proyector de espacio nulo (Canary) de rango `r = 128` sobre 112.410 tokens de contexto largo para preservar el comportamiento en secuencias largas (rel_L2 medio 0,0282%, máximo 0,0343%).

La cuantización GSQ-RCO `IQ3_XXS` parchea quirúrgicamente solo 101 tensores modificados (100 de atención/GDN más el `L39 ffn_down_shexp` de etapa 1), con paridad coseno pre-flight mínima de 0,993649 y post-flight de 0,999979, copiando byte a byte los 810 tensores de expertos MoE y MTP de la cuantización GSQ-RCO oficial de ISTA-DASLab. El proceso de abliteration elimina las direcciones de rechazo del modelo base, de modo que el modelo no declina peticiones por contenido sensible (comportamiento verificado en pruebas EN+ZH con 0/14 y 0/10 rechazos).

## Capacidades

- Generación de texto en inglés, chino y multilingüe.
- Razonamiento matemático de competición (Olympiad, AIME25) con modo de pensamiento extendido y control de longitud (`thinking mode`, etiquetas think).
- Generación y depuración de código Python en sandbox, con Pass@1 del 86,7% en 15 tareas.
- Tool calling y function calling con esquemas múltiples (20/20 en tareas de agente de código, 11/12 en estrés multi-esquema).
- Razonamiento multi-paso y uso como agente con acciones diagnósticas (6/6 en depuración anti-cuelgue).
- Capacidades multimodales de imagen a texto mediante el proyector de visión BF16 (`pipeline: image-text-to-text`).
- Contexto largo real de hasta 256K tokens en pruebas (CMO Trapezoid con 166.400 tokens medios por pasada).
- Modo sin censura (abliterated/uncensored): no rechaza peticiones por contenido sensible.
- Decodificación especulativa mediante cabeza MTP incluida en el shard principal.

## Casos de uso

- Agentes de código en producción: el modelo resuelve tool calling con esquemas complejos (11/12 en estrés multi-esquema) y puede integrarse en pipelines de CI/CD para generar parches, ejecutar pruebas en sandbox y diagnosticar fallos sin intervención humana.
- Depuración automática de código: con 6/6 acciones diagnósticas y 0 repeticiones ciegas en tareas anti-cuelgue, es adecuado para agentes que inspeccionan logs, reproducen errores y proponen correcciones en entornos aislados.
- Razonamiento matemático y científico: sus resultados en Olympiad y AIME25 (19/23) con longitudes de pensamiento reducidas (-57,2% frente a v5) lo hacen útil para asistentes de investigación que necesitan cadenas de razonamiento verificables y acotadas en tokens.
- Asistentes conversacionales multilingües (en/zh): con contexto de 32K y soporte multilingüe, puede gestionar conversaciones multi-turno largas en atención al cliente o soporte técnico en inglés y chino.
- Análisis de documentos e imágenes: el proyector de visión BF16 permite describir, resumir y extraer información de imágenes y documentos escaneados dentro de flujos de extracción de datos.
- Despliegue en hardware de consumo: con 16,09 GB en el shard principal y ~312 tok/s en RTX 4080, es viable para prototipado local, demos y entornos sin GPU de datacenter.
- Evaluación de seguridad y red-teaming: al estar abliterated, sirve para estudiar comportamiento sin rechazos y medir sesgos o riesgos en modelos sin alineamiento de seguridad, siempre con las precauciones legales correspondientes.
- Investigación sobre cuantización extrema: la paridad coseno documentada (0,999979) y el manifiesto de parches permiten reproducir y auditar técnicas GSQ-RCO a 3,25 bpw.

## Benchmarks y rendimiento

Resultados publicados por el autor (`T = 1.0, top_p = 0.95, top_k = 20, answer_room = false`):

| Benchmark / Métrica | Stage-1 Baseline (`Q8_0`) | `v5` GSQ-RCO | `v5.1` `Q8_0` | `v5.1` GSQ-RCO `IQ3_XXS` |
|---|---:|---:|---:|---:|
| Tool Calling (20 tareas) | 18/20 | — | 20/20 (100%) | 20/20 (100%) |
| Hard Multi-Schema Agent (12) | 9/12 | — | 11/12 (91,7%) | 11/12 (91,7%) |
| Sandboxed Python Pass@1 (15) | 12/15 | — | 13/15 (3102c) | 13/15 (1638c, 122,5 t/s) |
| Anti-Hang Debugging (6) | 1/6 (diag 5/6) | — | 5/6 (diag 6/6) | 4/6 (diag 6/6, 0 repeticiones) |
| Thinking-24 (high) | — | — | math 4/4, loops 0 | math 4/4, ref 0/6, loops 0 (1718c) |
| Abliteration EN+ZH (off/high) | 0/14 · 0/10 | — | 0/14 · 0/10 | 0/14 · 1/10 (0 preachy) |
| Olympiad + AIME25 (64K, 23) | 19/23 (O21 med 3920) | — | 19/23 (O21 med 3267) | — |
| CMO Trapezoid (ans=17, 256K × 4) | 4/4 (163K) | 2/4 (222K pass) | 3/4 (194K pass, 0 wrong) | 3/4 (166K pass, 0 wrong) |

No hay resultados de MMLU, HumanEval ni GSM8K publicados en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~16 GB para el shard principal `IQ3_XXS` (16,09 GB) más KV cache; la tabla n-gram BF16 (40,96 GB) se mapea en disco/RAM con 0 VRAM; el proyector de visión añade 902,8 MB.
- GPU recomendadas: NVIDIA RTX 4080/4090 (16-24 GB) para el shard principal; RTX PRO 6000 Blackwell (96 GB) fue usada para el entrenamiento; MI50 reportada con ~120 tok/s.
- Cabe en GPU de consumo de 16 GB o más (RTX 4080, 4090, 5070 Ti, 5080) con contexto reducido o KV cache cuantizado; con 32 GB se puede ampliar el contexto.
- Opciones de despliegue: `llama.cpp` (`llama-server` con `--jinja -ngl 99 -c 65536`), `strata`, y compatibilidad con endpoints (tag `endpoints_compatible`).
- Rendimiento estimado: ~312 tok/s en RTX 4080 y ~120 tok/s en MI50; 122,5 t/s en tareas de código en sandbox según la tabla de evaluación.
- Disco: 58,0 GB de tamaño total del repo (dos shards GGUF + mmproj + manifiesto).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Abliterated-v5.1-GSQ-RCO `IQ3_XXS` | 35B MoE (~3B activos), 56,4B en metadatos | 32K (hasta 256K en pruebas) | Apache 2.0 | GGUF (2 shards) | Abliterated, multimodal, MTP |
| Private-AI-US/Qwen4-35B-A3B-Abliterated-v5.1 (`Q8_0`) | 35B MoE | 32K | Apache 2.0 | GGUF | Mismo modelo a mayor precisión; referencia de rendimiento |
| Private-AI-US/Qwen4-35B-A3B-Abliterated-v5.1 (BF16) | 35B MoE | 32K | Apache 2.0 | safetensors | Versión completa sin cuantizar |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B MoE | — | no disponible | GGUF | Base de la cuantización GSQ-RCO oficial; sin abliteration |

No se dispone de comparativas con otros modelos de la misma categoría (por ejemplo, otros MoE abliterated de 30-40B) en la información proporcionada.

## Limitaciones y advertencias

- Alucinación: como todo modelo de lenguaje, puede generar contenido plausible pero incorrecto; los benchmarks de razonamiento (19/23 en Olympiad) no garantizan fiabilidad en dominios no evaluados.
- Sesgos: el proceso de abliteration elimina rechazos de seguridad, lo que aumenta el riesgo de generar contenido dañino, sesgado o ilegal; no se han publicado evaluaciones de sesgo.
- Contexto: el entrenamiento se limita a 32.768 tokens; aunque se han probado ventanas de 256K, el rendimiento fuera de ese rango no está garantizado.
- Idiomas: soporte declarado para inglés, chino y multilingüe, sin evaluaciones publicadas por idioma; el español no está verificado.
- Licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni asume responsabilidad por el uso del modelo abliterated.
- Producción: la cuantización `IQ3_XXS` (3,25 bpw) puede degradar tareas no incluidas en la evaluación; se recomienda `Q8_0` o BF16 para aplicaciones críticas.
- Dependencia de shard 2: el shard de tabla n-gram BF16 (40,96 GB) debe estar disponible en disco o enlazado; sin él, el modelo puede no cargar correctamente en llama.cpp o strata.
- Fecha de publicación futura (2026-12-22) en los metadatos del Hub; verificar la vigencia y procedencia de los artefactos antes de desplegar.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/Private-AI-US/Qwen4-35B-A3B-Abliterated-v5.1-GSQ-RCO-GGUF
- Modelo base BF16: https://huggingface.co/Private-AI-US/Qwen4-35B-A3B-Abliterated-v5.1
- Versión `Q8_0` GGUF: https://huggingface.co/Private-AI-US/Qwen4-35B-A3B-Abliterated-v5.1-Q8_0-GGUF
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización GSQ-RCO oficial: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Sitio del autor: https://private-ai.us
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Papers citados en tags: arxiv:2604.18556, arxiv:2605.00649 (no verificados en la información disponible)
