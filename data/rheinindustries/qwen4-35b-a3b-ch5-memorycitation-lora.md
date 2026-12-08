# RheinIndustries/Qwen4-35B-A3B-Ch5-MemoryCitation-LoRA

## Resumen

Este repositorio publica un conjunto de adaptadores LoRA (PEFT, GGUF y MLX) para el modelo base Qwen/Qwen4-35B-A3B, un transformer MoE de Qwen. Los adaptadores forman parte del estudio de "colocación mecanística" de Rhein Industries sobre memoria factual a largo plazo y citación verbatim de fuentes web, concretamente el capítulo 5 de dicho estudio. El objetivo es dotar al modelo base de la capacidad de recuperar hechos recientes (2026) y reproducir URL exactas de lanzamientos de SDK y noticias, reduciendo simultáneamente las citas inventadas (falsos 404).

El paquete incluye dos adaptadores "drop-in": M2_Shared_Peak_DropIn (SFT con rsLoRA sobre capas 12-39 más QSA en capas 11, 15, 19 y 23) y M6_Soup35, una mezcla ponderada (0,65×M2 + 0,35×M6_AbstentionCPO) que es la variante recomendada. Ambos ocupan unos 22,3 MB en PEFT y GGUF y 27,6 MB en MLX, sin módulos `modules_to_save`, lo que permite aplicarlos sobre el modelo base sin fusionar pesos.

La relevancia actual reside en que aborda un problema práctico de los asistentes con acceso a web: la memoria de hechos recientes y la fidelidad de las citas. El repositorio acompaña además un benchmark público de 278 hechos de 2026 (lanzamientos de SDK en GitHub, noticias de Wikipedia bajo CC BY-SA 4.0 y documentación sintética del SDK RheinForge v4.2).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rsLoRA) sobre transformer MoE Qwen4-35B-A3B |
| Parametros totales | 11.698.176 (adaptador); modelo base MoE de 35B con 3B activos |
| Parametros activos | no disponible (del adaptador); el base activa ~3B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | adaptador en f16; base compatible con UD-Q4_K_M, Q8_0, BF16, 4-bit MLX |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT), GGUF (llama.cpp LoRA), MLX |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) de 35B parámetros totales y aproximadamente 3B activos por token. El adaptador en sí es un LoRA con rsLoRA (rank-stabilized LoRA) de rango 48 sobre las capas 12-39 y rango 16 sobre las capas 11, 15, 19 y 23 (Mid-QSA), con 0 módulos `modules_to_save`. El entrenamiento de M2 se realizó mediante SFT con 7 vistas; M6_Soup35 combina M2 con M6_AbstentionCPO mediante una mezcla ponderada ("rewarded soup") orientada a la abstención ante hechos no conocidos.

El estudio también documenta una variante M4_ColdMoE_Router que descongela únicamente 2 expertos sin activaciones por capa en las capas 16-31, alcanzando 72,67% de URL verbatim exacta y 0,00% de falsos 404, aunque no forma parte de este repositorio de adaptadores drop-in. El benchmark asociado (qwen4_knowledge_frontier_2026.jsonl) contiene 278 hechos públicos de 2026 clasificados por el modelo base.

## Capacidades

- Recuperación de hechos factuales recientes (2026) con mayor precisión que el modelo base.
- Citación verbatim de URL exactas de lanzamientos de SDK en GitHub y noticias de Wikipedia.
- Abstención ante hechos no conocidos (tasa de falsos 404 del 0,00% en el conjunto evaluado).
- Generación de texto y razonamiento heredados del modelo base Qwen4-35B-A3B.
- Soporte multilingüe limitado al inglés según la model card.
- Compatibilidad con tool calling y agentes heredada del base (no verificada específicamente en el adaptador).
- Despliegue en llama.cpp, MLX (Apple Silicon), Transformers, vLLM y SGLang mediante PEFT.

## Casos de uso

- Asistentes de documentación técnica: el adaptador permite responder con la URL exacta de la release de un SDK (por ejemplo, tailwindlabs/tailwindcss v4.3.3) y su fecha, reduciendo enlaces inventados en documentación generada.
- Generación de changelogs y notas de versión: dado que M6_Soup35 alcanza 60% de URL verbatim exacta en lanzamientos de SDK, puede redactar entradas con enlaces verificables a releases de GitHub.
- Resumen de noticias recientes con atribución: con 98% de URL verbatim exacta en noticias de 2026, es adecuado para boletines que deban citar la fuente original.
- Sistemas de preguntas y respuestas sobre hechos de 2026: la mejora de 43,33% a 60,67% en hechos no vistos permite responder consultas sobre eventos recientes con menor tasa de alucinación.
- Agentes de investigación con abstención controlada: la tasa de falsos 404 del 0,00% (40/40 abstenciones correctas) lo hace apto para pipelines donde una cita inventada es crítica.
- Despliegue en Apple Silicon: la variante MLX de 27,6 MB permite ejecutar el modelo base cuantizado a 4 bits con memoria factual aumentada en portátiles Mac.
- Integración en pipelines de CI/CD de documentación: mediante llama-server con LoRA GGUF sobre UD-Q4_K_M, se puede validar que los enlaces generados existen antes de publicar.

## Benchmarks y rendimiento

Resultados del benchmark Base-Qwen4 Knowledge-Frontier 2026 (278 hechos) según la model card del autor:

| Adaptador | Hecho no visto % | URL verbatim exacta % | Hecho+URL % | Falsos 404 % | Retención general % |
|---|---|---|---|---|---|
| M0_Base (referencia) | 43,33% | 2,67% | 2,00% | 20,00% | 95,83% |
| M2_Shared_Peak_DropIn | 58,00% | 56,67% | 55,33% | 0,00% | 95,83% |
| M6_Soup35 (recomendado) | 60,67% | 61,33% | 59,33% | 0,00% | 91,67% |
| M4_ColdMoE_Router (no incluido) | no disponible | 72,67% | no disponible | 0,00% | 95,83% |

No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El adaptador ocupa 22,3 MB (PEFT/GGUF) o 27,6 MB (MLX); el requisito dominante es el modelo base de 35B.
- VRAM estimada para el base en BF16: en torno a 70 GB; en Q4_K_M: en torno a 20-22 GB; en 4-bit MLX: en torno a 18-20 GB.
- GPU recomendadas: A100 80 GB o H100 para BF16; RTX 4090 (24 GB) para cuantización Q4; Mac con memoria unificada de 32 GB o más para MLX 4-bit.
- Cabe en GPU de consumo (RTX 4090, RTX 3090) solo con cuantización Q4 o inferior.
- Opciones de despliegue: llama.cpp (llama-server con `--lora`), mlx-lm, Transformers + PEFT, vLLM y SGLang.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B MoE / ~3B activos | no disponible | Modelo general | apache-2.0 | Hugging Face |
| Este adaptador (M6_Soup35) | 11,7M (adaptador) | no disponible | Memoria factual y citas | apache-2.0 | Hugging Face |
| M4_ColdMoE_Router (mismo estudio) | no disponible | no disponible | Memoria factual y citas | apache-2.0 | Documentado, no publicado como adaptador |

No se dispone de comparativas con adaptadores de memoria de otros autores en la información proporcionada.

## Limitaciones y advertencias

- El adaptador está entrenado y evaluado únicamente en inglés.
- El benchmark de evaluación (278 hechos de 2026) es elaborado por el propio autor; puede presentar sesgo de selección.
- La tasa de URL verbatim exacta del 61,33% implica que en torno al 39% de las citas no son exactas, aunque la tasa de falsos 404 sea del 0,00%.
- La retención general de M6_Soup35 baja al 91,67% frente al 95,83% del base, lo que indica cierta pérdida de capacidades generales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación independiente.
- Requiere el modelo base Qwen4-35B-A3B, cuyos requisitos de hardware son elevados.
- Licencia apache-2.0 permite uso comercial, pero debe verificarse la licencia del modelo base y de los datos de entrenamiento (noticias CC BY-SA 4.0).
- Riesgo de alucinación persistente en hechos no cubiertos por el conjunto de entrenamiento, aunque el adaptador está diseñado para abstenerse.

## Enlaces

- Hugging Face: https://huggingface.co/RheinIndustries/Qwen4-35B-A3B-Ch5-MemoryCitation-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GitHub del estudio: https://github.com/Rhein-Industries/qwen4-ngram-placement-study
- Informe interactivo: https://huggingface.co/spaces/RheinIndustries/qwen4-ngram-placement-study
- Documentación del estudio: https://github.com/Rhein-Industries/qwen4-ngram-placement-study/blob/main/docs/CH5_MEMORY_PLACEMENT_STUDY.md
- GGUF del base: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- MLX 4-bit del base: https://huggingface.co/mlx-community/Qwen4-35B-A3B-4bit
