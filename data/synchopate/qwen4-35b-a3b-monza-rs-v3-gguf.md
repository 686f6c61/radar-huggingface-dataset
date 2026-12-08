# Synchopate/Qwen4-35B-A3B-Monza-RS-v3-GGUF

## Resumen
Monza RS v3 es un ajuste fino (post-entrenamiento) del modelo Qwen4-35B-A3B de Alibaba, publicado por el usuario Synchopate en Hugging Face. El modelo base es un transformer de tipo Mixture of Experts (MoE) con 35B parámetros nominales (56.376 millones reales en safetensors según los metadatos del repositorio) y arquitectura Qwen4. El ajuste se presenta como una corrección quirúrgica de tres problemas del modelo base: la verbosidad excesiva del razonamiento por defecto, las cascadas de truncamiento y las regresiones en italiano y en seguimiento de instrucciones.

La release se distribuye exclusivamente en formato GGUF, en archivos únicos "AllInOne" que embeben el backbone de 40 capas, la capa NextN MTP oficial de Alibaba (blk.40, revisión e45bb9529f2e) y los embeddings por capa (PLE) de 20.5B en un solo fichero estándar de 912 tensores. Se ofrecen tres cuantizaciones empaquetadas para distintos perfiles de hardware: Q8-Smart (49.11 GB), MaxQ-32GB (26.89 GB) y MaxQ-16GB (17.43 GB).

Es relevante para quienes despliegan Qwen4 en producción con llama.cpp, LM Studio u Ollama: el autor certifica mejoras estadísticamente significativas en suites ciegas de italiano empresarial, IFEval y HumanEval+, con corrección de comparaciones múltiples (Holm-Bonferroni) y un presupuesto de generación fijo de 4096 tokens a temperatura 0.0. El modelo está pensado para inferencia en CPU y en GPUs de consumo, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) Qwen4, 40 capas, con capa NextN MTP (blk.40) y Per-Layer Embeddings (PLE) de 20.5B |
| Parametros totales | 56.376.690.560 (56,4B, dato de safetensors del repo); nominal 35B-A3B |
| Parametros activos | 3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8-Smart (MXFP4 para PLE), MaxQ-32GB (SignedQ2_0), MaxQ-16GB (SignedQ2_0); max_type <= 42 en tensores estándar ggml |
| Idiomas soportados | en, it, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (single-file AllInOne, 912 tensores, sin split.* metadata) |

## Arquitectura y entrenamiento
El modelo base Qwen4-35B-A3B es un transformer MoE con 40 capas y aproximadamente 3B parámetros activos por token, según la nomenclatura del nombre. El repositorio de Monza RS v3 reporta 56.376.690.560 parámetros totales en safetensors, lo que incluye los embeddings por capa (PLE) de 20.5B que el autor empaqueta dentro de cada GGUF. La release incorpora la capa NextN MTP oficial de Alibaba (blk.40, revisión e45bb9529f2e del 7 de diciembre), lo que habilita decodificación especulativa multi-token.

El ajuste fino se describe como "non-MoE post-training" orientado a corregir el exceso de tokens de razonamiento, los truncamientos y las regresiones en italiano e instrucciones. No se detalla en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO. Tampoco se especifican innovaciones como atención lineal o decodificación especulativa más allá del MTP heredado del modelo base. El autor menciona compatibilidad con "llama-modchip v3.4.0" y flags como sealkv y routecrack2 en los tags, sin documentación técnica adicional en la información proporcionada.

## Capacidades
- Generación de texto conversacional multi-turno en inglés, italiano y otros idiomas (multilingual).
- Razonamiento con modo "effort=high" por defecto, con reducción de tokens de pensamiento respecto al base (617 frente a 1051 tokens think en la suite italiana empresarial).
- Generación de código: 92,14% en HumanEval+ ciego (129/140) con cero truncamientos.
- Seguimiento de instrucciones verificable: 79,44% en IFEval ciego (398/501, 86,10% de instrucciones cumplidas).
- Razonamiento en italiano empresarial: 82,93% en suite ciega de 164 ítems.
- Estabilidad anti-bucle: 0/72 bucles persistentes en 90 ejecuciones de la suite antiloop.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente, aunque el modo de razonamiento y el MTP son compatibles con pipelines multi-paso.
- Capacidades de visión: no integradas en este repo; los proyectores mmproj están en el repo hermano MaxQ-GGUF.
- Etiquetas think: el modelo emplea etiquetas think para el razonamiento, según los recuentos de tokens think reportados.

## Casos de uso
- Atención al cliente en italiano: el modelo mejora un 10,37 pp sobre el base Q8 en la suite italiana empresarial ciega, con un 21,7% menos de tiempo de pared, lo que lo hace adecuado para agentes conversacionales en empresas italianas con presupuesto de generación ajustado.
- Generación de código en producción: con 92,14% en HumanEval+ y cero truncamientos, puede integrarse en pipelines de CI/CD para autocompletado, generación de tests y revisión de parches, desplegado con llama.cpp u Ollama.
- Cumplimiento de instrucciones estructuradas: el 86,10% de instrucciones cumplidas en IFEval ciego permite usarlo en tareas de formateo de salida, extracción JSON y generación de informes con plantillas estrictas.
- Extracción de datos JSON en flujos empresariales: la suite italiana empresarial incluye 48 ítems de extracción JSON donde el modelo pasa de 44/48 en el base a un resultado superior (dato parcial en la información disponible), útil para pipelines ETL y automatización documental.
- Inferencia en CPU y equipos de consumo: las variantes MaxQ-16GB (17,43 GB) y MaxQ-32GB (26,89 GB) caben en Mac de 16 GB y en GPUs de 12-24 GB de VRAM, permitiendo prototipado local sin GPU dedicada.
- Despliegue en LM Studio y Ollama: el formato single-file AllInOne sin flag --ple simplifica la carga en herramientas de escritorio y servidores ligeros, reduciendo la fricción operativa frente a builds multi-fichero.
- Razonamiento multi-paso con decodificación especulativa: la capa MTP blk.40 permite acelerar la generación en llama.cpp b12981+ y llama-modchip v3.4.0, útil en tareas de razonamiento largo con presupuesto controlado.
- Evaluación comparativa de ajustes: investigadores pueden reproducir las suites ciegas con comparador McNemar exacto y Holm-Bonferroni para validar mejoras frente al base BF16 a effort=low.

## Benchmarks y rendimiento
Resultados de la certificación LOCKED_BLIND del autor (n=2.245 ítems, max_tokens=4096, temperature=0.0, effort=high por defecto):

| Suite ciega (n) | Base Q8-Smart (effort=high) | Base BF16 (effort=low) | Monza RS v3 (effort=high) | Delta vs Q8 | p McNemar exacto |
|---|---:|---:|---:|---:|---:|
| italian_enterprise_blind (164) | 119/164 (72,56%) | 139/164 (84,76%) | 136/164 (82,93%) | +10,37 pp | 0,00049 |
| ifeval_blind (501, 777 instr) | 370/501 (73,85%) | 383/501 (76,45%) | 398/501 (79,44%) | +5,59 pp | 0,00417 |
| humaneval_plus_blind (140) | 127/140 (90,71%) | 128/140 (91,43%) | 129/140 (92,14%) | +1,43 pp | 0,7539 |
| italian_primary_blind (1.350, 1-tok) | 1.077/1.350 (79,78%) | N/A | 1.084/1.350 (80,30%) | +0,52 pp | 0,5546 |
| antiloop_blind (90 runs) | 90/90 (100%) | N/A | 89/90 (98,89%) | -1,11 pp | 1,0000 |
| Pooled generative (805) | 616/805 (76,52%) | 650/805 (80,75%) | 663/805 (82,36%) | +5,84 pp | 0,000027 |
| Pooled 5 suites (2.245) | 1.783/2.245 (79,42%) | — | 1.836/2.245 (81,78%) | +2,36 pp | 0,000529 |

Desglose parcial de italian_enterprise_blind: coding 48 ítems, base Q8 8/48 (16,7%) frente a Monza RS v3 25/48 (52,1%) y base BF16 effort=low 29/48 (60,4%). El resto del desglose (JSON extraction y otros) está truncado en la información disponible.

## Requisitos de hardware
- VRAM/RAM estimada: 17,43 GB (MaxQ-16GB) para equipos de 16 GB de RAM o 12 GB+ de VRAM; 26,89 GB (MaxQ-32GB) para 32 GB de RAM o 24 GB de VRAM; 49,11 GB (Q8-Smart) para 64 GB de RAM o VRAM alta.
- GPUs recomendadas: RTX 4090 (24 GB) para las variantes MaxQ-32GB y MaxQ-16GB; A100 y H100 para Q8-Smart y despliegues concurrentes.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 y GPUs con 12 GB+ de VRAM para MaxQ-16GB; en Mac de 16 GB de memoria unificada.
- Opciones de despliegue: llama.cpp b12981+, LM Studio, Ollama, llama-modchip v3.4.0; endpoints compatibles según los tags.
- Latencia y throughput: el autor reporta reducciones de tiempo de pared del 21,7% (italiano empresarial), 23,7% (IFEval) y 29,1% (HumanEval+) frente al base Q8; no se publican tokens por segundo absolutos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento ciego | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Monza RS v3 (este) | 56,4B totales / 3B activos | no disponible | 82,36% pooled generativo; 92,14% HumanEval+ | Apache 2.0 | GGUF single-file en HF |
| Qwen4-35B-A3B base Q8-Smart | 56,4B totales / 3B activos | no disponible | 76,52% pooled generativo; 90,71% HumanEval+ | Apache 2.0 | HF |
| Qwen4-35B-A3B base BF16 (effort=low) | 56,4B totales / 3B activos | no disponible | 80,75% pooled generativo; 91,43% HumanEval+ | Apache 2.0 | HF |
| Monza RS v3 NoEngram (repo hermano) | 56,4B totales / 3B activos | no disponible | bit-idéntico según el autor | Apache 2.0 | GGUF trunk-only en HF |

No se dispone de datos de benchmarks frente a modelos de otros fabricantes (Llama, Mistral, DeepSeek) en la información proporcionada.

## Limitaciones y advertencias
- Sesgos conocidos: no documentados en la información disponible; al ser un ajuste sobre Qwen4, hereda los sesgos del modelo base.
- Riesgo de alucinación: no se han publicado evaluaciones de factualidad ni de calibración; el modo de razonamiento con effort=high puede producir cadenas largas con errores propagados.
- Limitaciones de contexto e idioma: la longitud de contexto no está especificada; el ajuste está optimizado para inglés e italiano, con soporte multilingüe no cuantificado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B y de los pesos MTP de Alibaba embebidos.
- Caveats de producción: los benchmarks son autoinformados por el autor con comparador propio; no hay replicación independiente. La variante MaxQ-16GB usa cuantización SignedQ2_0, con posible degradación de calidad frente a Q8-Smart. El repo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.
- Dependencia de herramientas específicas: algunas capacidades (MTP, flags sealkv, routecrack2) requieren llama-modchip v3.4.0 o builds concretos de llama.cpp, lo que limita la portabilidad.
- Visión no incluida: para capacidades multimodales hay que descargar proyectores mmproj de un repositorio separado.

## Enlaces
- Hugging Face: https://huggingface.co/Synchopate/Qwen4-35B-A3B-Monza-RS-v3-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repo hermano NoEngram: https://huggingface.co/Synchopate/Qwen4-35B-A3B-Monza-RS-v3-NoEngram-GGUF
- Proyectores de visión: https://huggingface.co/Synchopate/Qwen4-35B-A3B-MaxQ-GGUF
- llama-modchip v3.4.0: https://github.com/synchopate/llama-modchip/releases/tag/v3.4.0
- Revisión MTP del modelo base: Qwen/Qwen4-35B-A3B@e45bb9529f2e (referenciada en la model card)
