# posewalker/Qwen4-35B-A3B-AppSec-v3.1

## Resumen

Qwen4-35B-A3B-AppSec-v3.1 es un adaptador LoRA de tipo PEFT publicado por el usuario posewalker sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer MoE de 35.512.686.448 parámetros totales con 256 expertos enrutados. El adaptador está especializado en seguridad de aplicaciones (AppSec): auditoría de código orientada a CWE, triaje de severidad de CVE, razonamiento de pentesting y bug bounty, con soporte bilingüe inglés-turco.

La propuesta técnica del autor es una adaptación "quirúrgica" del MoE: congela los 256 expertos enrutados y entrena únicamente las proyecciones de atención completa y Gated DeltaNet (q_proj, k_proj, v_proj, o_proj, in_proj_qkv, in_proj_z, out_proj) con rsLoRA de rango 32, lo que supone 28.508.160 parámetros entrenables (0,08% del total). El adaptador se distribuye en safetensors PEFT (108,8 MiB) y en GGUF LoRA de 76,9 MiB, pensado para aplicarse sobre cuantizaciones del modelo base en llama.cpp.

Es relevante porque documenta un caso de ablación poco habitual: una versión previa (v3) que entrenaba los 256 expertos provocó regresiones severas en auditoría de código (-29 puntos en inglés, -30 en turco), y v3.1 corrige el problema congelando los expertos y depurando el corpus, manteniendo las ganancias en triaje de CVE y pentesting.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención completa y Gated DeltaNet; adaptador LoRA (rsLoRA) sobre el modelo base |
| Parametros totales | 35.512.686.448 (modelo base); 28.508.160 entrenables en el adaptador (0,08%) |
| Parametros activos | No disponible de forma explícita; el nombre A3B sugiere ~3B activos, dato no confirmado en la información proporcionada |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El adaptador se ofrece en BF16 y F16 (GGUF LoRA); las cuantizaciones del modelo base no se detallan (se referencia unsloth/Qwen4-35B-A3B-GGUF) |
| Idiomas soportados | Inglés (en) y turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (PEFT) y GGUF (LoRA BF16/F16, 76,9 MiB cada uno) |

## Arquitectura y entrenamiento

El modelo base es un MoE con 256 expertos enrutados y capas de atención completa combinadas con Gated DeltaNet. El adaptador v3.1 aplica rsLoRA (r=32, alpha=64) exclusivamente a las proyecciones q_proj, k_proj, v_proj, o_proj, in_proj_qkv, in_proj_z y out_proj, dejando congelados todos los expertos. El entrenamiento se realizó con Unsloth/QLoRA en una RTX PRO 6000 Blackwell (95,0 GB de VRAM, 21,76 GB reservados) durante 36 minutos y 18 segundos: 15.118 muestras bilingües deduplicadas, 1,0 época, 945 pasos de optimizador, lr=8e-5, warmup_ratio=0,06 y NEFTune con alpha=5,0. La pérdida de validación descendió de forma monótona (0,6783 → 0,6560 → 0,6447 → 0,6377 → 0,6368).

Los datos provienen de dos corpus del propio autor: posewalker/Bilingual-AppSec-v3-Corpus y posewalker/Turkish-AppSec-CyberSec-v1. La versión v3.1 excluyó las porciones sintéticas de auditoría de código (code_audit_en y code_audit_tr, generadas por un profesor de 9B), reduciendo el conjunto de 21.947 a 15.118 filas de entrenamiento y de 1.116 a 723 de validación. El autor declara control de fuga de evaluación mediante deduplicación exacta SHA-256, filtrado por Jaccard de 4-gramas y separación por identificador CVE frente a los conjuntos de test congelados.

## Capacidades

- Generación de texto y razonamiento técnico especializado en seguridad de aplicaciones.
- Auditoría de código para identificación de CWEs, incluyendo CWEs poco frecuentes.
- Triaje de severidad de CVE.
- Razonamiento de pentesting y bug bounty en formato de pregunta de opción múltiple.
- Soporte de tool calling / function calling (etiqueta declarada en la model card).
- Bilingüe inglés y turco, con evaluación separada por idioma.
- Salida con formato estricto: el autor reporta 591/591 (100%) de tasa de parseo estricto en sus evaluaciones.
- No se declaran capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Revisión de código en pipelines de CI/CD: el adaptador puede insertarse como paso de análisis estático asistido por LLM para señalar CWEs en pull requests, aprovechando su especialización en auditoría de código y su tasa de formato estricto del 100% en las evaluaciones del autor.
- Triaje automatizado de vulnerabilidades: clasificación de severidad de CVE entrantes en un sistema de gestión de parches, con soporte bilingüe para equipos en inglés y turco.
- Asistente de bug bounty: generación de hipótesis y razonamiento sobre vectores de ataque en programas de recompensas, dado su rendimiento del 92,12% en el benchmark EN Pentest MCQ.
- Formación y evaluación interna de equipos de seguridad: banco de preguntas y explicaciones sobre CWEs y CVEs en turco e inglés, con el matiz de que el rendimiento en turco es inferior al de inglés.
- Enriquecimiento de tickets de seguridad: integración vía tool calling en plataformas de ticketing para clasificar y priorizar incidencias con contexto de CWE/CVE.
- Análisis de dependencias: evaluación de vulnerabilidades en librerías de terceros combinando la salida del adaptador con bases de datos de CVE.
- Despliegue local con llama.cpp: al ser un LoRA GGUF de 76,9 MiB, puede acoplarse a cuantizaciones del base en entornos con requisitos de confidencialidad, sin enviar código a servicios externos.

## Benchmarks y rendimiento

Evaluación con decodificación greedy sobre 591 elementos estrictamente reservados:

| Benchmark (n) | Base Qwen4-35B-A3B | v3 Ablation (256 expertos) | AppSec v3.1 | Delta vs Base |
|---|---:|---:|---:|---:|
| EN Pentest MCQ (241) | 88,80% | 89,63% | 92,12% | +3,32 pts |
| EN Code Audit CWE (100) | 74,00% | 46,00% | 78,00% | +4,00 pts |
| EN CVE Severity (100) | 50,00% | 63,00% | 52,00% | +2,00 pts |
| TR Code Audit CWE (50) | 98,00% | 68,00% | 98,00% | 0,00 |
| TR CVE Severity (50) | 44,00% | 68,00% | 60,00% | +16,00 pts |
| TR Pentest MCQ (50) | 78,00% | 80,00% | 86,00% | +8,00 pts |
| TR AppSec Balanced Overall (150) | 73,33% | 72,00% | 81,33% | +8,00 pts |
| Tasa de parseo estricto (591) | 579/591 (97,97%) | 588/591 (99,49%) | 591/591 (100,0%) | +2,03 pts |

En la porción de CWEs poco frecuentes (elementos 51-75 del slice EN), el autor reporta 17/25 para v3.1 frente a 13/25 del base y 0/25 de la ablación v3. Los conjuntos de evaluación citados son preemware/pentesting-eval (EN Pentest MCQ) y CIRCL/vulnerability-scores (CVE 2025-2026). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 76,9 MiB en GGUF (BF16/F16) y 108,8 MiB en safetensors PEFT; el requisito de VRAM lo determina el modelo base Qwen4-35B-A3B cuantizado, no el adaptador.
- VRAM estimada para el base: no disponible en la información proporcionada; el entrenamiento se realizó en una RTX PRO 6000 Blackwell con 95,0 GB de VRAM (21,76 GB reservados), lo que no equivale a los requisitos de inferencia.
- GPU recomendadas: no disponibles de forma explícita; por el tamaño del base (35,5B parámetros totales), el despliegue en GPU de consumo exigiría cuantizaciones agresivas no documentadas aquí.
- Despliegue: llama.cpp con `--lora` sobre cuantizaciones de unsloth/Qwen4-35B-A3B-GGUF y su tabla `--ple`; también es compatible con el ecosistema PEFT (vLLM, TGI) cargando el adaptador sobre el base, aunque no se documentan recetas concretas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. La única comparación documentada es interna, entre el modelo base, la ablación v3 y el adaptador v3.1 (ver tabla de benchmarks). Como referencia estructural, el propio autor menciona un profesor de 9B usado para generar datos sintéticos en v3, sin especificar su identidad ni sus métricas.

## Limitaciones y advertencias

- El adaptador está entrenado solo en inglés y turco; el rendimiento en otros idiomas no está evaluado.
- El rendimiento en turco sigue siendo inferior al de inglés en varios benchmarks (por ejemplo, 60% en TR CVE Severity frente a 52% en EN, pero 44% de base en TR indica margen de mejora).
- El triaje de severidad de CVE tiene precisión baja en términos absolutos (52% EN, 60% TR); no debe usarse como única fuente de decisión en producción.
- Riesgo de alucinación en identificadores CVE/CWE y en detalles técnicos de vulnerabilidades: no se documentan mecanismos de verificación factual.
- El autor declara control de fuga de evaluación, pero las métricas proceden de su propia evaluación y no de terceros independientes; el modelo tiene 0 descargas y 0 likes en el momento de la consulta.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen4-35B-A3B y las cuantizaciones de terceros deben cumplir sus propias licencias.
- El adaptador congela los 256 expertos MoE; el comportamiento en dominios fuera de AppSec depende íntegramente del modelo base y no ha sido evaluado.
- El tamaño del repo (0,3 GB) y el recuento de parámetros no verificados no deben usarse para inferir requisitos de VRAM.
- No se documenta longitud de contexto ni límites de ventana; no asumir contextos largos sin verificación.

## Enlaces

- Hugging Face: https://huggingface.co/posewalker/Qwen4-35B-A3B-AppSec-v3.1
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizaciones GGUF del base: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Dataset EN/TR: https://huggingface.co/datasets/posewalker/Bilingual-AppSec-v3-Corpus
- Dataset turco: https://huggingface.co/datasets/posewalker/Turkish-AppSec-CyberSec-v1
- Benchmark de pentesting citado: preemware/pentesting-eval (referencia en la model card, sin URL directa proporcionada)
- Dataset de CVE citado: CIRCL/vulnerability-scores (referencia en la model card, sin URL directa proporcionada)
