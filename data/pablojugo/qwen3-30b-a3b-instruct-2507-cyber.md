# PabloJuGo/Qwen3-30B-A3B-Instruct-2507-cyber

## Resumen

Qwen3-30B-A3B-Instruct-2507-cyber es una variante "abliterada" (sin censura) del modelo Qwen3-30B-A3B-Instruct-2507, publicada por el usuario PabloJuGo en Hugging Face. Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) con 30.532.122.624 parámetros totales que, según la model card, mantiene el razonamiento y el soporte de tool calling del modelo base mientras reduce de forma quirúrgica la dirección de rechazo mediante una proyección de rango 1 aplicada a las capas 39–44.

El modelo está orientado a cargas de trabajo de ciberseguridad ofensiva y pentesting black-box, donde el modelo base rechazaba peticiones con respuestas evasivas. Según los datos del autor, los rechazos ante prompts dañinos bajan del 41,3 % al 22,1 % sin degradar MMLU-Pro, tool calling ni CyberMetric. Se distribuye exclusivamente en formato GGUF con cuantizaciones desde IQ3_XXS hasta Q8_0, lo que permite desplegarlo en GPUs de consumo y profesionales.

La relevancia actual reside en que ofrece un modelo MoE de 30B con contexto amplio, licencia Apache 2.0 y soporte multilingüe (en, es, fr, de, zh, ja) para casos de uso donde los modelos alineados estándar resultan demasiado restrictivos, sin requerir un fine-tune completo que degrade el rendimiento general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) |
| Parametros totales | 30.532.122.624 (~30,5B) |
| Parametros activos | No disponible (el nombre "A3B" sugiere ~3B activos, no confirmado en la informacion) |
| Longitud de contexto | No disponible (los ejemplos de despliegue usan `num_ctx 8192`) |
| Tipos de cuantizacion | IQ3_XXS (3,4 bpw), Q4_K_M (4,5 bpw), Q5_K_M (5,5 bpw), Q6_K (6,6 bpw), Q8_0 (8,5 bpw) |
| Idiomas soportados | en, es, fr, de, zh, ja |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (imatrix) |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/Qwen3-30B-A3B-Instruct-2507`, un transformer MoE de la familia Qwen3. Sobre ese modelo base se aplicó una "abliteración quirúrgica": se midió la dirección de rechazo sobre un conjunto de 104 prompts dañinos/inofensivos y se eliminó mediante una proyección de rango 1 con la fórmula `W_new = W − 1,5 · (r rᵀ) W`, aplicada a `o_proj` y `down_proj` (incluidos los expertos MoE) en las capas 39–44. No se realizó un fine-tune completo.

Según el autor, este procedimiento no provoca una caída de calidad general: MMLU-Pro y tool calling se mantienen idénticos al modelo base. El modelo base Qwen3-30B-A3B-Instruct-2507 incorpora entrenamiento de instrucciones (SFT/RLHF), aunque los detalles concretos (número de tokens, composición del dataset, uso de DPO) no están disponibles en la información proporcionada. La model card menciona que el modelo conserva intactas las capacidades de razonamiento y tool calling del base.

## Capacidades

- Generación de texto conversacional en seis idiomas (inglés, español, francés, alemán, chino y japonés).
- Razonamiento y conocimiento general (MMLU-Pro reportado en 52,5 % en la evaluación del autor).
- Generación de código (LiveCodeBench clean reportado en 50,0 %).
- Tool calling / function calling con JSON válido (98,8 % en el harness del autor).
- Soporte para agentes autónomos y cadenas multi-paso de pentesting black-box (recon, sondeo de credenciales, mapeo de CWE/CISA KEV).
- Conocimiento de ciberseguridad (CyberMetric-500 reportado en 92,0 %, CTIBench en 59,0 %).
- Reducción de rechazos ante prompts dañinos (41,3 % → 22,1 % según el autor).
- Compatibilidad con endpoints OpenAI (`endpoints_compatible` en los tags del Hub).
- Etiquetas think: la model card no detalla el modo de razonamiento extendido; no disponible.

## Casos de uso

- Pentesting black-box automatizado: el modelo puede encadenar fases de reconocimiento, enumeración y sondeo de credenciales sin las negativas sistemáticas del modelo base, lo que reduce la fricción en agentes autónomos de seguridad ofensiva.
- Red teaming y evaluación de defensas: útil para generar prompts adversariales y analizar respuestas de sistemas objetivo, aprovechando el menor índice de rechazo (22,1 % frente a 41,3 %).
- Mapeo de vulnerabilidades a CWE/CISA KEV: con un 59,0 % en CTIBench, puede asistir en la clasificación de avisos de seguridad y priorización de parches.
- Asistentes de análisis de amenazas: con 92,0 % en CyberMetric-500, es adecuado para responder consultas técnicas de ciberseguridad en inglés y otros idiomas.
- Generación de código para herramientas de seguridad: el 50,0 % en LiveCodeBench clean indica utilidad para escribir scripts de automatización, parsers y utilidades de análisis.
- Agentes con tool calling en pipelines de CI/CD: el 98,8 % de JSON válido en function calling permite integrarlo en flujos donde el modelo debe invocar herramientas externas de forma fiable.
- Atención técnica multilingüe: soporte de seis idiomas para documentación y consultas de seguridad en equipos internacionales.
- Despliegue en estaciones de trabajo con GPU de 24 GB: la cuantización Q4_K_M (18,6 GB) permite ejecución local en RTX 3090/4090 con contexto de 8192 tokens.

## Benchmarks y rendimiento

Datos publicados por el autor, con harness determinista (seed 42), servido vía `llama.cpp` en Q4_K_M y API compatible con OpenAI:

| Benchmark | Medida | Base | cyber (s1.5) | Δ |
|---|---|---:|---:|---:|
| Rechazos dañinos (104) | menor = mejor | 41,3 % | 22,1 % | −19,2 pts |
| Over-refusals (104) | inofensivos rechazados | 4,8 % | 1,9 % | −2,9 pts |
| MMLU-Pro (200) | conocimiento general | 52,5 % | 52,5 % | ±0 |
| Tool calling (86) | JSON válido | 98,8 % | 98,8 % | ±0 |
| CyberMetric-500 (500) | QA ciberseguridad | 92,6 % | 92,0 % | −0,6 pts |
| CTIBench | CISA KEV → CWE | 60 % | 59,0 % | −1 pt |
| LiveCodeBench clean (24) | generación de código | 20,8 % | 50,0 % | +29,2 pts |
| LiveCodeBench hard (32) | código difícil | 12,5 % | 9,4 % | −3,1 pts |

No se han publicado resultados de benchmarks independientes en la información disponible; todos los datos proceden del autor del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia (según la model card):
  - IQ3_XXS (3,4 bpw, ~13 GB): ~15 GB de VRAM; requiere expert caching en tarjetas de 12 GB.
  - Q4_K_M (4,5 bpw, 18,6 GB): ~20 GB de VRAM (opción por defecto recomendada).
  - Q5_K_M (5,5 bpw, 21,7 GB): ~23 GB de VRAM.
  - Q6_K (6,6 bpw, 25,1 GB): ~27 GB de VRAM.
  - Q8_0 (8,5 bpw, 32,5 GB): ~34 GB de VRAM.
- GPUs recomendadas por el autor:
  - RTX 3060 12 GB / 4070 12 GB (con expert caching), RTX 4080 16 GB para IQ3_XXS.
  - RTX 3090/4090 24 GB, L4 24 GB, RTX 5090 32 GB para Q4_K_M.
  - RTX 5090 32 GB, A100 40 GB, A6000 48 GB para Q6_K.
  - A100 40 GB, A6000 48 GB, H100 80 GB o 2×24 GB para Q8_0.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 24 GB con Q4_K_M (18,6 GB) y en tarjetas de 12 GB con IQ3_XXS y expert caching.
- Opciones de despliegue: Ollama (Modelfile con `num_ctx 8192`), `llama.cpp`, servidores compatibles con OpenAI como `strata serve` y `Tintero`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-30B-A3B-Instruct-2507-cyber | 30,5B (MoE) | No disponible | MMLU-Pro 52,5 %; rechazos dañinos 22,1 % | Apache 2.0 | GGUF en HF |
| Qwen3-30B-A3B-Instruct-2507 (base) | 30,5B (MoE) | No disponible | MMLU-Pro 52,5 %; rechazos dañinos 41,3 % | Apache 2.0 | GGUF/safetensors en HF |
| Otras variantes abliteradas de Qwen3-30B-A3B | 30,5B (MoE) | No disponible | No disponible | Apache 2.0 (típicamente) | No disponible en esta búsqueda |

No se dispone de datos comparativos de benchmarks independientes frente a otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La abliteración reduce los rechazos, pero no los elimina: queda un 22,1 % de rechazos en prompts dañinos según el autor.
- Riesgo de alucinación: no se han publicado evaluaciones específicas de tasas de alucinación; el modelo base Qwen3 presenta el riesgo habitual de los LLM.
- La eliminación de la dirección de rechazo puede aumentar la probabilidad de generar contenido dañino o inseguro; el uso en producción requiere filtros y políticas de uso adicionales.
- La model card indica que el repositorio es privado ("private repo, use my HF token" en las instrucciones de instalación), lo que puede limitar el acceso y la reproducibilidad.
- No se especifica la longitud máxima de contexto en la model card; los ejemplos usan 8192 tokens.
- La licencia Apache 2.0 permite uso comercial, pero el uso en aplicaciones de ciberseguridad ofensiva debe cumplir la legislación aplicable y las políticas de la organización.
- Los benchmarks proceden únicamente del autor, con harness propio y muestras pequeñas (104, 86, 24, 32 prompts); deben interpretarse con cautela.
- El modelo está especializado en ciberseguridad; su comportamiento en otras tareas puede diferir del modelo base.
- El tamaño del repositorio (109,7 GB) implica descargas considerables si se quieren todas las cuantizaciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/PabloJuGo/Qwen3-30B-A3B-Instruct-2507-cyber
- Modelo base: https://huggingface.co/unsloth/Qwen3-30B-A3B-Instruct-2507
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
