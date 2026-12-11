# RheinIndustries/Qwen4-35B-A3B-MemoryCitation-LoRA

## Resumen

Qwen4-35B-A3B-MemoryCitation-LoRA es un adaptador LoRA de investigación publicado por Rhein Industries sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer de tipo Mixture-of-Experts con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token. El adaptador no modifica la arquitectura del modelo base: se distribuye como un conjunto de pesos PEFT de 11.698.176 parámetros entrenables (22,3 MB en formato PEFT y GGUF, 27,6 MB en formato MLX) que se inyectan en las capas 12 a 39 del backbone con rango 48 y rsLoRA, más adaptadores de rango 16 en cuatro capas intermedias.

El objetivo del adaptador es mejorar la memorización factual a largo plazo y la citación verbatim de URLs: el modelo aprende a reproducir enlaces exactos a releases de GitHub, páginas de documentación y noticias de 2026 sin alucinar URLs falsas. Según la model card, el adaptador M6_Soup35 alcanza un 61,33 % de Exact Verbatim URL y un 0,00 % de Fake-404 Rate sobre el benchmark propio Knowledge-Frontier 2026, frente al 2,67 % y 20,00 % respectivamente del modelo base sin adaptador.

Es relevante porque aborda un problema práctico en sistemas RAG y agentes con memoria: la tendencia de los LLM a inventar enlaces plausibles pero inexistentes. El adaptador se publica con licencia Apache 2.0, es compatible con llama.cpp, mlx-lm, Transformers, vLLM y SGLang, y funciona sin reentrenamiento sobre la actualización MTP de diciembre de 2026 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE Qwen4-35B-A3B; rsLoRA r=48 en capas 12-39, r=16 en capas 11, 15, 19 y 23 |
| Parametros totales | 11.698.176 (adaptador); modelo base: 35B totales |
| Parametros activos | ~3B en el modelo base (MoE con 256 expertos) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen4-35B-A3B) |
| Tipos de cuantizacion | Adaptador en f16 (GGUF); el modelo base admite UD-Q4_K_M, Q8_0 y BF16 |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT), GGUF (llama.cpp LoRA), MLX (mlx-lm) |

## Arquitectura y entrenamiento

El adaptador es un LoRA puro sin `modules_to_save`, lo que significa que no se reemplaza ninguna capa del modelo base y la inyección es completamente reversible. La receta M2_Shared_Peak_DropIn combina un adaptador compartido de rango 48 con rsLoRA sobre las capas 12 a 39 y adaptadores de rango 16 sobre las capas 11, 15, 19 y 23 (denominadas Mid-QSA), entrenados con SFT de 7 vistas. La variante M6_Soup35 se obtiene mediante un "rewarded soup" a coste cero: una combinación lineal de 0,65 × M2 + 0,35 × M6_AbstentionCPO, donde el segundo componente se entrena con CPO (Contrastive Preference Optimization) para forzar la abstención cuando el modelo no conoce el dato.

El entrenamiento se apoya en el benchmark Knowledge-Frontier 2026, compuesto por 278 hechos públicos de 2026: releases de SDK en GitHub, noticias mundiales de Wikipedia bajo CC BY-SA 4.0 y páginas de documentación del SDK sintético RheinForge v4.2 con conocimiento previo cero. El estudio controlado de 7 brazos incluye un perfilador de gradientes de 40 capas que compara tokens de hecho frente a tokens de URL, y un perfilador de router frío sobre los 256 expertos del MoE. El adaptador es compatible con decodificación especulativa MTP (actualización 1207 de Alibaba, commit e45bb952) sin reentrenamiento, con una mejora de velocidad de decodificación del 15-20 % reportada por el autor.

## Capacidades

- Memorización factual a largo plazo de hechos publicados en 2026: fechas de release, cambios principales y enlaces a repositorios.
- Citación verbatim de URLs: reproduce enlaces exactos a releases de GitHub y páginas de documentación, con 61,33 % de Exact Verbatim URL en el benchmark del autor.
- Abstención controlada: 40 de 40 casos de abstención correcta ante consultas sin dato conocido (0,00 % Fake-404 Rate).
- Generación de texto y razonamiento heredados del modelo base Qwen4-35B-A3B.
- Soporte de tool calling y function calling heredado del modelo base (no verificado de forma independiente en el adaptador).
- Capacidades multilingües limitadas al inglés según la model card.
- Compatibilidad con decodificación especulativa MTP y offload de Engram en llama.cpp y Unsloth.
- Despliegue en Apple Silicon mediante mlx-lm con adaptador de 27,6 MB.

## Casos de uso

- Asistentes de documentación técnica: el adaptador permite responder con enlaces exactos a releases y páginas de SDK, reduciendo el riesgo de que el modelo invente URLs plausibles pero inexistentes en respuestas a desarrolladores.
- Verificación de fuentes en pipelines RAG: al generar citas verbatim con 0 % de Fake-404, el adaptador sirve como capa de citación sobre un recuperador existente, y el sistema puede validar automáticamente que cada URL generada responde con HTTP 200.
- Agentes de investigación con memoria episódica: la mejora en memorización factual a largo plazo (60,67 % en hechos no vistos) lo hace adecuado para agentes que deben recordar releases, versiones y cambios entre sesiones.
- Generación de changelogs y notas de versión: con un 60 % de Exact Verbatim URL en datos de SDK, puede redactar notas que enlacen directamente a cada release de GitHub citado.
- Atención al cliente sobre productos con documentación versionada: el modelo puede citar la página exacta de documentación correspondiente a una versión concreta, con abstención cuando la versión no está en su conocimiento.
- Moderación de alucinaciones en producción: el componente de abstención CPO permite desplegar el adaptador como filtro que rechaza responder cuando no dispone de un hecho verificado, en lugar de inventarlo.
- Investigación sobre mecanismos de memoria en MoE: el estudio de 7 brazos y el perfilador de router frío permiten reproducir experimentos sobre colocación de memoria y olvido catastrófico en modelos MoE.

## Benchmarks y rendimiento

Resultados reportados por el autor en el benchmark Knowledge-Frontier 2026 (278 hechos públicos de 2026):

| Modelo | Unseen Fact % | Exact Verbatim URL % | Both Fact+URL % | Fake-404 Rate % | General Ret % |
|---|---|---|---|---|---|
| M0_Base (Qwen4-35B-A3B) | 43,33 | 2,67 | 2,00 | 20,00 | 95,83 |
| M2_Shared_Peak_DropIn | 58,00 | 56,67 | 55,33 | 0,00 | 95,83 |
| M6_Soup35 | 60,67 | 61,33 | 59,33 | 0,00 | 91,67 |
| M4_ColdMoE_Router (mejor del estudio) | no disponible | 72,67 | no disponible | 0,00 | 95,83 |

El autor reporta además un 98 % de Exact Verbatim URL en la categoría de noticias de 2026 y un 60 % en la categoría de SDK para M6_Soup35. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El adaptador en sí ocupa 22,3 MB (PEFT/GGUF) o 27,6 MB (MLX); el requisito real lo determina el modelo base Qwen4-35B-A3B.
- Con cuantización UD-Q4_K_M del modelo base y offload de Engram de Unsloth, el autor reporta un consumo de 18-24 GB de VRAM o memoria unificada.
- GPU recomendadas: A100 40/80 GB, H100, RTX 4090 (24 GB) para cuantizaciones 4-bit con offload; Apple Silicon con memoria unificada suficiente para mlx-lm 4-bit.
- Cabe en GPU de consumo (RTX 4090, RTX 3090) solo con cuantización 4-bit y offload parcial.
- Opciones de despliegue: llama.cpp (`llama-server` con `--lora`), mlx-lm, Transformers con PEFT, vLLM y SGLang.
- Latencia y throughput: el autor reporta una mejora del 15-20 % en velocidad de decodificación al combinar el adaptador con decodificación especulativa MTP en llama.cpp; no se publican cifras absolutas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MemoryCitation-LoRA (M6_Soup35) | 11,7M adaptador sobre 35B MoE | no disponible | Memoria factual y citación verbatim | Apache 2.0 | Hugging Face, 87 descargas |
| Qwen4-35B-A3B (base) | 35B MoE, ~3B activos | no disponible | Modelo generalista | Apache 2.0 | Hugging Face |
| M4_ColdMoE_Router (mismo estudio) | Adaptador sobre 35B MoE | no disponible | Doc-expert con router frío | Apache 2.0 | Repositorio del estudio |
| Adaptadores LoRA genéricos de memoria | Variable | no disponible | Memoria sin citación verbatim | Variable | Variable |

No se dispone de comparativas con adaptadores de memoria de otros autores en la información proporcionada.

## Limitaciones y advertencias

- El adaptador está entrenado exclusivamente en inglés; su rendimiento en castellano u otros idiomas no está evaluado.
- El benchmark Knowledge-Frontier 2026 es de diseño propio del autor y no ha sido validado de forma independiente; los porcentajes de mejora deben interpretarse con cautela.
- La memorización de hechos de 2026 queda obsoleta a medida que se publican nuevas versiones; el adaptador no actualiza su conocimiento sin reentrenamiento.
- El modelo base puede heredar sesgos de sus datos de entrenamiento; el adaptador no los corrige y puede reforzar la confianza en hechos memorizados incorrectos.
- El 8,33 % de pérdida en retención general de M6_Soup35 (91,67 % frente a 95,83 % del base) indica un pequeño coste en capacidades generales.
- La abstención entrenada con CPO puede provocar rechazos excesivos en consultas que el modelo base respondería correctamente.
- Aunque la licencia es Apache 2.0, el uso comercial del adaptador requiere verificar también la licencia y los términos del modelo base Qwen4-35B-A3B.
- El repositorio tiene 87 descargas y 2 likes; es un release de investigación sin validación de la comunidad ni soporte de producción.

## Enlaces

- Hugging Face: https://huggingface.co/RheinIndustries/Qwen4-35B-A3B-MemoryCitation-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio del estudio de memoria a largo plazo: https://github.com/Rhein-Industries/qwen4-longterm-memory-study
- Estudio de colocación N-gram PLE y serving: https://github.com/Rhein-Industries/qwen4-ngram-placement-study
- GGUF del modelo base (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- MLX del modelo base 4-bit: https://huggingface.co/mlx-community/Qwen4-35B-A3B-4bit
