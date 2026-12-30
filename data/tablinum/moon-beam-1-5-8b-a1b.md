# tablinum/Moon-Beam-1.5-8B-A1B

## Resumen
Moon-Beam 1.5-8B-A1B (Preview, checkpoint GRPO-R3) es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por el usuario tablinum, preentrenado y afinado a partir de Moon-Beam 1.0 (merged-r2). Cuenta con 7,89 mil millones de parámetros totales y aproximadamente 1.000 millones de parámetros activos por token, con una arquitectura híbrida `bailing_hybrid` de 18 capas KDA más 6 capas MLA, 128 expertos enrutados con top-8 y un experto compartido.

El modelo está orientado a razonamiento matemático de dominio alto, con utilidades específicas de auto-verificación y orquestación multiagente (`RalphLoop`, `AdaptiveSwarm`). La versión 1.5 reduce el razonamiento en un 31 % respecto a la 1.0 (mediana de 617 frente a 894 tokens) sin degradar la precisión, y favorece una inferencia más económica en FLOPs activos durante los modos de enjambre.

Se distribuye como checkpoint completo en BF16 con licencia MIT, compatible con SGLang, vLLM y Transformers de Hugging Face. Adicionalmente existen variantes cuantizadas (GGUF, FP8, MLX). Es relevante ahora porque combina modelo abierto, tamaño reducido y buenos resultados en tareas matemáticas con self-check, lo que permite experimentar con razonamiento multi-etapa en hardware accesible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrido `bailing_hybrid` (18 capas KDA + 6 capas MLA), 128 expertos enrutados top-8 + 1 experto compartido |
| Parametros totales | 7,89B |
| Parametros activos | ~1B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, FP8 Block-128 (ue8m0), GGUF (Q8_0 hasta 1-bit LB3-IQ1_S-Ultra-Healed), MLX 4-bit/8-bit g64 |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors, GGUF, MLX |
| Tamaño del repositorio | 15,8 GB (BF16) |
| Modelo base | tablinum/Moon-Beam-8B-A1B |
| Tipo de pipeline | text-generation |
| Modo especial | MTP (Layer-24) para decodificación especulativa (0,55 GB de draft head) |

## Arquitectura y entrenamiento
El modelo emplea una arquitectura híbrida MoE de inspiración `Ling`/`bailing_hybrid`: 18 capas con atención KDA (kernel decay attention) intercaladas con 6 capas de múltiple atención con latente (MLA). El bloque de mezcla de expertos dispone de 128 expertos enrutados seleccionando los 8 de mayor peso por token más un experto compartido, lo que resulta en ~1B parámetros activos sobre 7,89B totales.

El entrenamiento parte de Moon-Beam 1.0 (`merged-r2`) y sucede a través de fases de SFT (`ScopeA`, `W2`) seguidas de RL con GRPO/DAPO (versiones R1, R2 y R3). El checkpoint publicado corresponde a GRPO-R3 (Preview). Entre las innovaciones destacadas están el bucle de auto-verificación `RalphLoop` a 2K, el modo de enjambre `AdaptiveSwarm` con early exit y un cabezal MTP de capa 24 (0,55 GB) para decodificación especulativa. Se publican además artesanos de precisión Lite-Beam v3 con corrección bit-exacta PO2 y "expert 1-bit healing".

No se especifica en la información disponible el número exacto de tokens de entrenamiento ni la composición del dataset.

## Capacidades
- Generación de texto y conversación multi-turno en inglés.
- Razonamiento matemático de nivel avanzado (GSM8K, MATH-500, HMMT Feb 2025).
- Auto-verificación (`RalphLoop`) con detección de defectos (recall 89,7 % sobre 39 casos, F1 0,667).
- Orquestación multi-agente en modo `AdaptiveSwarm` (early exit 69,2 %, media de 2,925 llamadas).
- Razonamiento en el modo de etiquetas think, con mediana de 617 tokens de razonamiento por respuesta.
- Decodificación especulativa mediante cabezal MTP en capa 24.
- Compatibilidad con tool calling no documentada explícitamente; no disponible.
- Capacidad multimodal: no disponible (solo texto).

## Casos de uso
- Razonamiento matemático asistido: el modelo resuelve problemas tipo MATH-500 (85,2 %) y HMMT Feb 2025 (52,5 %) con un coste razonable de tokens activos, adecuado para plataformas de tutoría matemática o generación de problemas.
- Verificación de soluciones: aprovechando la auto-verificación intrínseca (`RalphLoop`), se puede integrar como revisor en pipelines que validen respuestas de otro modelo antes de servirlas al usuario.
- Orquestación de agentes especializados: el modo `AdaptiveSwarm` permite ejecutar varias perspectivas sobre la misma consulta con un gasto controlado (~12 TFLOPs activos frente a 17,2 en 1.0).
- Asistentes de código con razonamiento largo: aunque no hay benchmarks de HumanEval en la información disponible, la capacidad de razonamiento y la ventana de razonamiento controlada encajan en generación de scripts con doble comprobación.
- Evaluación de métodos de cuantización: el autor publica una escalera Lite-Beam v3 desde BF16 hasta 1-bit, útil para equipos que miden degradación en tareas de razonamiento en producción.
- Despliegue en Apple Silicon: las variantes MLX (4,93 GB y 8,88 GB) permiten ejecutar el modelo en Mac con 16-24 GB de RAM unificada para prototipos locales.
- Investigación en RL (GRPO/DAPO): el checkpoint y las variantes de precisiones intermedias sirven como punto de partida para estudiar efectos del tipo de cuantización sobre razonamiento.

## Benchmarks y rendimiento
Datos medidos por el autor publicados en la model card (muestreo con T=1.0, top_p=0.95, top_k=20):

| Checkpoint | Single (n=268) | Med Tok | Swarm (n=120) | Swarm FLOP | Ralph (n=120) | Ralph FLOP | W2-Hard (n=80) | MaxVio Drift |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Moon-Beam 1.0 (`merged-r2`) | 65,67 % | 894 | 75,00 % | 17,22 T | — | — | — | base (5,4003) |
| Wave-1 SFT `ScopeA` | 71,27 % | 676 | 77,50 % | 13,72 T | — | — | — | +0,30 % |
| GRPO-R1 (`ScopeA → DAPO`) | 70,52 % | 631 | 80,00 % | 14,73 T | 71,67 % | 11,66 T | 73,75 % | +0,23 % |
| GRPO-R2 (`SFT-W2 → DAPO`) | 69,78 % | 620 | 76,67 % | 13,74 T | 75,83 % | 10,77 T | 77,50 % | +0,55 % |
| GRPO-R3 (esta preview) | 69,78 % | 617 | 79,17 % | 12,06 T | 76,67 % | 11,22 T | 80,00 % | +0,58 % |

Otras métricas declaradas por el autor: reducción del 31 % en tokens de razonamiento (894 → 617) y del 30 % en FLOPs activos en Swarm (17,22 T → 12,06 T, `early_exit=69,2 %`, `mean_calls=2,925`). En auto-verificación intrínseca a 2K: recall 89,7 % (35/39), especificidad 61,7 %, F1 0,667 y +9,2 puntos de recuperación sobre Pass@1.

Porcentajes del resumen gráfico (Moon-Beam 1 → 1.5): Swarm held-out 75,0 % → 79,2 %; un solo intento 65,7 % → 69,8 %; GSM8K 95,5 % → 95,3 %; MATH-500 86,0 % → 85,2 %; HMMT Feb 2025 52,9 % → 52,5 %. El autor indica que las diferencias están dentro del ruido de muestreo.

Resultados de self-check por precisión (primer intento → tras self-check): BF16 67,5 % → 76,7 %; Q4_K_M 66,1 % → 78,6 %; LB3-IQ2_XXS 50,0 % → 62,5 %; LB3-IQ1_M-Healed 39,3 % → 51,8 %; LB3-IQ1_S-Ultra-Healed 32,1 % → 48,2 %.

No hay datos públicos de MMLU, HumanEval ni AIME cerrados en la información disponible; el autor los declara "en curso".

## Requisitos de hardware
- VRAM estimada: BF16 ~15,8 GB en pesos; con caché y overhead realista ~18-20 GB. FP8 Block-128 ~8,43 GB. GGUF variable por cuantización (Q8_0 ~8 GB, Q4_K_M ~4-5 GB, 1-bit ~2,6 GB).
- GPU recomendadas: A100 40GB, H100 80GB o L40S 48GB para BF16 en producción con lotes medios. Variantes FP8 o cuantizadas caben en RTX 4090 (24 GB), RTX 4080/L4 16 GB (cuantizadas) y RTX 3090.
- Consumer GPU: sí, en GPUs de 24 GB con BF16 en precisión completa o en 16 GB con FP8/GGUF.
- Opciones de despliegue: SGLang, vLLM y Hugging Face Transformers (single-pass stock). llama.cpp vía GGUF. Apple Silicon vía MLX. Cabezal MTP opcional para decodificación especulativa con `0,55 GB` extra.
- Latencia y throughput: no disponible como cifra oficial; el autor reporta 30 % menos FLOPs activos en Swarm y 31 % menos tokens por respuesta que 1.0.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Rendimiento publicado | Disponibilidad |
|---|---|---|---|---|---|---|
| Moon-Beam 1.5-8B-A1B (esta preview) | 7,89B MoE | ~1B | no disponible | MIT | Ver tabla de benchmarks anterior | HF (BF16, FP8, GGUF, MLX) |
| Moon-Beam 1.0 (`merged-r2`) | 7,89B MoE | ~1B | no disponible | no disponible | 65,67 % single, 75,00 % Swarm | HF |
| inclusionAI/Ling-3.0-tiny-fp8 (referencia de layout) | no disponible | no disponible | no disponible | no disponible | no disponible | HF |
| Otros MoE ~8B activos (p. ej. Qwen3-30B-A3B) | no disponible en esta ficha | no disponible | no disponible | no disponible | no disponible | no aplica |

Nota: comparativas numéricas con modelos externos no se pueden hacer con los datos disponibles; el autor no publica resultados frente a Qwen, Llama o DeepSeek en la model card.

## Limitaciones y advertencias
- Estado Preview (Private Review): los resultados de benchmarks públicos (MATH-500, AIME 24/26, GPQA Diamond) están en ejecución; los datos presentados deben tomarse como preliminares.
- Solo inglés (`en`): no hay soporte multilingüe declarado; no es adecuado para producción en castellano ni otros idiomas.
- MoE con enrutado de 128 expertos: la calidad varía notablemente con la cuantización (de 67,5 % BF16 a 32,1 % en LB3-IQ1_S-Ultra-Healed), por lo que cuantizaciones agresivas degradan más de lo habitual en modelos densos.
- Riesgo de alucinación inherente a modelos de razonamiento de ~1B parámetros activos; conviene complementar con auto-verificación y filtros externos.
- Longitud máxima de contexto no documentada: cualquier diseño de producción que asuma ventanas mayores debe verificarse empíricamente.
- Licencia MIT (permisiva), pero el autor retiene la marca y las herramientas `RalphLoop`/`AdaptiveSwarm` en repositorios separados; conviene revisar licencias individuales de esos componentes.
- `max_vio_drift` de 0,58 % en GRPO-R3: el autor considera el drift dentro de rango, pero es mayor que R1 (0,23 %) y R2 (0,55 %), lo que implica pequeñas desviaciones respecto a la distribución base tras RL.
- Los tags `ralph-loop` y `adaptive-swarm` sugieren modos de operación específicos del ecosistema tablinum; puede ser necesario adoptar también esos scripts para reproducir los números reportados.

## Enlaces
- Modelo principal (BF16): https://huggingface.co/tablinum/Moon-Beam-1.5-8B-A1B
- GGUF + MTP: https://huggingface.co/tablinum/Moon-Beam-1.5-8B-A1B-GGUF
- FP8 Block-128: https://huggingface.co/tablinum/Moon-Beam-1.5-8B-A1B-FP8
- MLX Beam Mix: https://huggingface.co/tablinum/Moon-Beam-1.5-8B-A1B-MLX
- MLX 8-bit: https://huggingface.co/tablinum/Moon-Beam-1.5-8B-A1B-MLX-8bit
- Modelo base (Moon-Beam 1.0 `merged-r2`): https://huggingface.co/tablinum/Moon-Beam-8B-A1B
- Referencia de layout FP8 (inclusionAI/Ling-3.0-tiny-fp8): https://huggingface.co/inclusionAI/Ling-3.0-tiny-fp8 (mencionado en la model card)
