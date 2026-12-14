# shreku/policyforge-ministral-3-8b-h018

## Resumen
PolicyForge-ministral-3-8b-h018 es un adaptador LoRA de rango 64 sobre el modelo Mistralai/Ministral-3-8B-Instruct-2512-BF16, desarrollado por el usuario shreku en el marco de la competición Halo (pista ft-mistral). Su propósito es muy específico: compilar una política escrita (por ejemplo, un estatuto federal enmendado) en una función determinista de Python restringido `decide(case)` que se verifica dentro de un sandbox propio (C1, con un coste declarado de 1,3 µs por caso). No es un modelo de propósito general, sino un adaptador de compilación política-a-código verificado por ejecución.

El adaptador se entrena con SMPO (una variante de optimización por preferencias con normalización de longitud) y busca resolver un problema concreto: la compilación fiable de políticas legales en código ejecutable. Según el autor, el prompting por sí solo colapsa en modelos de 8B (el control Base + H-020 baja a 45,28% con un 14,93% de código inválido), mientras que el ajuste de pesos sí aporta mejoras medibles en estatutos reales y en retención de capacidades generales.

Es relevante ahora porque demuestra, con divulgación honesta de resultados (incluidas las caídas), que un adaptador pequeño sobre un modelo de 8B puede superar a su base en una tarea de nicho exigente, manteniendo además capacidades generales como IFEval, GSM8K y MMLU-Pro. El repositorio es pequeño (0,7 GB), lo que refleja que solo se distribuyen los pesos del adaptador, no el modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (r=64) sobre transformer Mistral-3 (torre de lenguaje únicamente) |
| Parametros totales | no disponible (adaptador LoRA; el modelo base es de 8B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (max_prompt_length de entrenamiento = 1792) |
| Tipos de cuantizacion | no disponible (pesos del adaptador en BF16; merge BF16 verificado) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT; merge BF16 standalone para vLLM) |

## Arquitectura y entrenamiento
El adaptador se aplica exclusivamente sobre la torre de lenguaje del modelo base Ministral-3-8B-Instruct-2512-BF16 (commit `fb3313d27dd71163eb24636a1845883489b542f2`), con un LoRA de rango 64. El entrenamiento usa el trainer SMPO de White Circle Halo (`scripts/training/preference/smpo.py`) con `chosen_sft_ratio=1.0`, `beta=1.0`, `target_margin=0.4`, `lr=1e-5` y 2 épocas. La mezcla de entrenamiento (`h018_control.jsonl`, 593 filas, SHA-256 `c1fdd696...`) declara cero solapamiento con 28 suites firewall y 36.854 anclas.

Se documentan correcciones específicas para Ministral-3: `max_prompt_length=1792` para evitar truncamiento silencioso provocado por el system prompt nativo de 543 tokens, preservación de `[TOOL_CALLS]` de Tekken (commit `e5089f6`) y un merge BF16 standalone (`scripts/export_merged_bf16.py`) para compatibilidad con vLLM y el modelo compuesto `Mistral3ForConditionalGeneration`. El adaptador principal (`s303`) tiene SHA-256 `ee297f2c...` y un merge BF16 verificado con `cos=0.8382`, `proj=0.8448`, `ret_err=0.5626`. Existe un adaptador de replicación (`s101`) en `replication_s101/`. Se rechazó una ablación con Ministral-3-14B (`v9_4_r32`) porque GSM8K cayó de 188 a 28/200 por supresión del razonamiento en respuestas cortas.

## Capacidades
- Compilación de políticas escritas a funciones Python restringidas `decide(case)`, verificadas por ejecución en sandbox C1 (1,3 µs/caso).
- Generación de código orientada a dominios legales y de cumplimiento normativo (estatutos federales, eCFR, Catala).
- Razonamiento multi-paso para enmiendas complejas de políticas (dev-hard).
- Retención de capacidades generales: IFEval, GSM8K y MMLU-Pro mantienen o mejoran ligeramente respecto al base.
- Soporte de tool calling heredado del base (Tekken `[TOOL_CALLS]`), con retención del 96,25% en `tool_use_retention_v1`.
- Capacidades multilingües limitadas al inglés (`en`).
- No se documentan capacidades de visión, audio ni modo thinking explícito.

## Casos de uso
- Compilación de normativa a código ejecutable: dado un texto de estatuto enmendado, el adaptador genera una función `decide(case)` que se valida en sandbox; útil para equipos legales que quieren prototipar reglas ejecutables.
- Verificación de cumplimiento automatizada: integrar el código generado en pipelines de CI para comprobar que una política produce las decisiones esperadas sobre casos de prueba.
- Migración de reglamentos a sistemas deterministas: convertir documentos de política en funciones reproducibles, reduciendo ambigüedad frente a prompts largos.
- Auditoría de enmiendas: comparar la salida del adaptador con la del base para detectar regresiones en tablas cruzadas y topes marginales.
- Generación de pruebas de política: usar el adaptador para producir casos sintéticos que ejerciten ramas del código compilado.
- Investigación en ajuste fino eficiente: servir como referencia reproducible de LoRA r=64 con SMPO sobre un modelo de 8B para tareas de nicho.
- Evaluación de retención: usar la suite B6 para medir si el ajuste degrada capacidades generales antes de desplegar.

## Benchmarks y rendimiento

| Métrica (RTX 6000 PRO, halo:vllm-0.32.0-1.3.0) | Base E0 | H-018 s303 | Δ vs Base |
|---|---:|---:|---:|
| real_statutes (17 eCFR + Catala) B1 | 61,86% | 84,64% | +22,78 pp |
| dev-hard 3-Seed Mean B1 (303/101/202) | 10,12% | 25,16% | +15,04 pp |
| screen_v2 (24 hechos a mano) B1 | 42,19% | 49,48% | +7,29 pp |
| B6 IFEval (42) | 30/42 (71,4%) | 35/42 (83,3%) | +11,9 pp |
| B6 GSM8K (200) | 183/200 (91,5%) | 187/200 (93,5%) | +2,0 pp |
| B6 MMLU-Pro (200) | 115/200 (57,5%) | 118/200 (59,0%) | +1,5 pp |
| dev 3-Seed Mean B1 (caveat) | 93,97% | 93,15% | -0,82 pp |
| tool_use_retention_v1 Overall (caveat) | 98,75% (FAR 3,1%) | 96,25% (FAR 9,4%, 100% llamadas válidas) | -2,50 pp |
| Sealed 24-AST fresh_blind_v5 Macro B1 (divulgación honesta) | 56,06% | 51,25% (CI [-18,24, +5,33] pp) | -4,81 pp |
| v5 Invalid Program Rate (menor es mejor) | 6,60% | 4,17% | -2,43 pp |
| marginal_brackets_and_caps | 52,81% | 56,87% | +4,06 pp |
| Base + H-020 control de prompt | 56,06% | 45,28% (inválido 14,93%) | -10,78 pp (H-018 supera al prompt en +5,97 pp) |

Replicación con 2 semillas en Colab L4 con vLLM: Gate-A Macro 0,7295 ± 0,0007 (+8,33 pp vs Base); real_statutes 0,7656 / 0,8368; tool_use 77/80 y 76/80.

## Requisitos de hardware
- VRAM estimada: el adaptador pesa 0,7 GB; el modelo base de 8B en BF16 requiere aproximadamente 16 GB de VRAM, y en cuantización de 8 bits o 4 bits baja de forma significativa (no se documentan cifras exactas).
- GPU recomendadas: RTX 6000 PRO (usada en la evaluación oficial) y L4 (replicación en Colab); también cabría en A100, H100 y RTX 4090 con el base en BF16.
- Cabe en GPU de consumo: sí, con el modelo base cuantizado (por ejemplo, RTX 4090 de 24 GB en BF16 o configuraciones de 4 bits en GPUs de 12-16 GB).
- Despliegue: vLLM (`halo:vllm-0.32.0-1.3.0`) con merge BF16 standalone; compatible con `Mistral3ForConditionalGeneration`. No se documentan recetas para llama.cpp, Ollama o TGI.
- Latencia y throughput: el sandbox C1 declara 1,3 µs/caso para la verificación; no se publican cifras de throughput de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| policyforge-ministral-3-8b-h018 | 8B (base) + LoRA r=64 | no disponible | real_statutes 84,64%; fresh_blind_v5 51,25% | apache-2.0 | Hugging Face (adaptador) |
| Ministral-3-8B-Instruct-2512 (base) | 8B | no disponible | real_statutes 61,86%; fresh_blind_v5 56,06% | no disponible en la información | Hugging Face |
| Base + H-020 (control de prompt) | 8B | no disponible | fresh_blind_v5 45,28% (14,93% inválido) | no disponible | no disponible |
| Ministral-3-14B v9_4_r32 (ablación rechazada) | 14B | no disponible | GSM8K 28/200 (rechazado) | no disponible | no disponible |

## Limitaciones y advertencias
- El rendimiento en el conjunto sellado `fresh_blind_v5` cae -4,81 pp respecto al base, impulsado por `cross_table_multi_key_lookup` (82,92% → 61,77%); no debe asumirse mejora universal.
- La retención de tool use baja -2,50 pp y la tasa de falsos positivos sube del 3,1% al 9,4%.
- El `dev` 3-Seed Mean B1 baja -0,82 pp, lo que indica una ligera regresión en ese conjunto.
- Solo soporta inglés; no hay soporte multilingüe declarado.
- Riesgo de alucinación en la generación de código de política: aunque la tasa de programas inválidos baja a 4,17%, sigue existiendo y requiere verificación en sandbox.
- El adaptador depende del modelo base `mistralai/Ministral-3-8B-Instruct-2512-BF16`; no es autónomo y necesita el merge BF16 para vLLM.
- La licencia apache-2.0 del adaptador no exime de revisar la licencia del modelo base para uso comercial.
- Los benchmarks son declarados por el autor (`verified: false`) y no han sido validados de forma independiente.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia de uso en producción.

## Enlaces
- Hugging Face: https://huggingface.co/shreku/policyforge-ministral-3-8b-h018
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Repositorio de código y recetas: https://github.com/shrreku/halo (subdirectorio `sub/ft-mistral`)
- No se han encontrado otros enlaces (papers, blogs, demos) en la información disponible.
