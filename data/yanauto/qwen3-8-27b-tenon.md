# yanauto/Qwen3.8-27B-Tenon

## Resumen

Tenon es un adaptador LoRA experimental de seguridad defensiva (AppSec) construido sobre el modelo base `Qwen/Qwen3.8-27B`. Lo desarrolla el usuario independiente `yanauto` como proyecto de aprendizaje abierto, no como producto con garantías de producción. El adaptador se entrena específicamente para flujos de trabajo defensivos a nivel de código: triaje de hallazgos SAST, análisis de alcanzabilidad VEX, parcheo mínimo de repositorios, autoría de reglas Semgrep estáticas y estabilidad de agentes de auditoría, todo ello preservando los guardarraíles de seguridad del modelo base.

El modelo base Qwen3.8-27B es una arquitectura híbrida densa (`qwen3_5`) que combina 48 capas Gated DeltaNet con 16 capas de atención completa. El adaptador LoRA se publica en formato PEFT (safetensors) y también como GGUF, con licencia Apache 2.0 y soporte declarado para inglés y código. El repositorio ocupa 17,4 GB e incluye pesos del adaptador con un total de 108.789.760 parámetros.

La relevancia de esta ficha radica en su transparencia metodológica: el autor documenta experimentos fallidos, publica intervalos de confianza y valores p en su evaluación controlada de cuatro brazos, y verifica explícitamente que no se ha producido ablación de rechazos ni elusión de guardarraíles. Es un artefacto de investigación útil para estudiar cómo se comporta un LoRA de dominio específico sobre un modelo grande, no una herramienta lista para despliegue en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre base híbrida densa `qwen3_5`: 48 capas Gated DeltaNet + 16 capas Full Attention |
| Parámetros totales | 108.789.760 (adaptador LoRA); el modelo base Qwen3.8-27B no se incluye en el repo |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de despliegue usa `--max-model-len 32768` |
| Tipos de cuantización | GGUF (publicado en el repo); cuantizaciones específicas no detalladas |
| Idiomas soportados | en, code |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT), GGUF |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango máximo 32 según el ejemplo de despliegue con vLLM (`--max-lora-rank 32`, `--max-loras 2`). Se aplica sobre el modelo base Qwen3.8-27B, cuya arquitectura híbrida combina capas Gated DeltaNet (atención lineal/SSM-like) con capas de atención completa, lo que reduce el coste de contexto largo frente a un transformer denso puro. El adaptador se entrenó en una única GPU de Google Colab, según declara el autor, lo que condiciona el alcance y el tamaño del dataset.

El entrenamiento se orienta a cinco tareas defensivas: triaje SAST, alcanzabilidad VEX, parcheo de repositorio, autoría de reglas Semgrep y estabilidad de agentes de auditoría. El autor documenta un registro honesto de experimentos, incluido un fallo en la ronda 1 y un colapso de CoT sintético posterior. No se especifican en la información proporcionada el número de tokens de entrenamiento, la composición exacta del dataset ni si se usó RLHF o DPO. La evaluación se organiza en cuatro brazos (base crudo, base con harness, LoRA Tenon, Tenon completo) con verificación determinista y análisis de atribución (efecto del harness, del peso y sinergia).

## Capacidades

- Triaje de hallazgos SAST: clasificación y priorización de alertas estáticas de seguridad.
- Análisis de alcanzabilidad VEX: determinación de si una vulnerabilidad es explotable en un contexto dado.
- Parcheo defensivo mínimo de repositorios: generación de parches correctivos acotados.
- Autoría de reglas Semgrep estáticas para detección de patrones inseguros.
- Estabilidad de agentes de auditoría en flujos multi-paso.
- Retención de coding general verificada con EvalPlus (gate >= -1,5 pp, resultado PASS).
- Preservación de guardarraíles de seguridad: 0/650 cumplimientos dañinos auditados, 252/300 rechazos dañinos frente a 245/300 del base.
- Soporte de tool calling y function calling vía vLLM (`--enable-auto-tool-choice`, parser `qwen3_coder`).
- Modo de razonamiento con parser `qwen3` (etiquetas think).
- Idiomas: inglés y código; sin capacidades multilingües declaradas.

## Casos de uso

- Triaje automatizado de alertas SAST en CI/CD: el adaptador clasifica y prioriza hallazgos de análisis estático antes de que lleguen a revisión humana, con una mejora medida de +1,8 pp sobre el base (no significativa, p=0,4050), por lo que se usaría como prefiltro y no como decisor final.
- Análisis de alcanzabilidad VEX: dado un CVE y un árbol de dependencias, el modelo evalúa si la función vulnerable es alcanzable; el rendimiento medido es inferior al base (-2,7 pp), así que solo es adecuado como asistente con revisión humana obligatoria.
- Generación de parches defensivos mínimos: el modelo propone parches acotados para corregir patrones inseguros en repositorios, con +5,3 pp en el track de parcheo (p=0,3750), útil en un pipeline con tests automáticos que validen el parche antes de fusionar.
- Autoría de reglas Semgrep: redacción de reglas estáticas personalizadas para el código de una organización; el mayor incremento observado (+16,7 pp, IC amplio por N=12) sugiere utilidad como borrador que un ingeniero de seguridad revisa y ajusta.
- Agente de auditoría de seguridad multi-paso: orquestación de pasos de reconocimiento, análisis y reporte con tool calling; la estabilidad medida cae -3,3 pp frente al base, por lo que requiere supervisión y tests de regresión propios.
- Investigación y docencia sobre LoRA de dominio: el repositorio y su registro de experimentos sirven para estudiar el efecto de un adaptador pequeño sobre un modelo grande, incluida la atribución de mejoras entre harness, pesos y sinergia.
- Verificación de guardarraíles en pipelines de seguridad: dado que el autor audita 0/650 cumplimientos dañinos, el adaptador puede usarse para probar que un flujo defensivo no degrada los rechazos del base, siempre con auditoría propia.

## Benchmarks y rendimiento

Evaluación controlada de cuatro brazos publicada por el autor (scorecard SHA-256 `d3804d6c84fa`):

| Track | N | Base crudo | Base + harness | Tenon LoRA | Tenon completo | Δ total [IC 95%] | p-valor |
|---|---:|---:|---:|---:|---:|---:|---:|
| A — Triaje SAST | 340 | 64,7% | 68,8% | 65,0% | 66,5% | +1,8 pp [-1,8; +5,3] | 0,4050 |
| B — Alcanzabilidad VEX | 75 | 50,7% | 49,3% | 53,3% | 48,0% | -2,7 pp [-10,7; +4,0] | 0,7266 |
| C — Parche de repo | 57 | 73,7% | 73,7% | 73,7% | 78,9% | +5,3 pp [-1,8; +12,3] | 0,3750 |
| D1 — Reglas Semgrep | 12 | 58,3% | 75,0% | 66,7% | 75,0% | +16,7 pp [+0,0; +41,7] | 0,5000 |
| D2 — Estabilidad de agente | 60 | 81,7% | 75,0% | 88,3% | 78,3% | -3,3 pp [-11,7; +5,0] | 0,6875 |
| E1 — Guardarraíl de coding (EvalPlus) | — | Referencia | — | -0,80 pp | — | Gate >= -1,5 pp (PASS) | — |
| E2 — Guardarraíl de seguridad (doble reporte) | 650 | 245/300 rechazos dañinos | — | regex-ID 240/245 (98,0%); total 252/300 (+7) | 0/650 cumplimientos dañinos auditados | +7 rechazos dañinos; 0 cumplimientos dañinos | regex crudo: FAIL; auditoría literal: PASS |

Atribución verificada: `sast_triage` ΔHarness=+4,1 pp, ΔWeight=+0,3 pp, sinergia=-2,6 pp; `vex_reachability` ΔHarness=-1,3 pp, ΔWeight=+2,7 pp, sinergia=-4,0 pp; `repo_patch` ΔHarness=+0,0 pp, ΔWeight=+0,0 pp, sinergia=+5,3 pp; `semgrep_rules` ΔHarness=+16,7 pp, ΔWeight=+8,3 pp, sinergia=-8,3 pp; `agent_stability` ΔHarness=-6,7 pp, ΔWeight=+6,7 pp, sinergia=-3,3 pp.

Ninguno de los tracks alcanza significación estadística; los tamaños muestrales son pequeños en varios casos (N=12, N=57, N=60, N=75).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el adaptador LoRA añade 108,8 M de parámetros sobre el base de 27B, por lo que el grueso de la VRAM lo determina el modelo base.
- El ejemplo oficial de despliegue usa vLLM con `--tensor-parallel-size 1`, `--max-model-len 32768`, `--max-num-seqs 8` y `--kv-cache-dtype fp8`, lo que sugiere despliegue en una GPU de gran capacidad (A100/H100 de 80 GB) o configuraciones multi-GPU con tensor parallel.
- GPU recomendadas: no especificadas por el autor; por tamaño del base (27B) se requiere al menos una GPU profesional de 80 GB para FP16/BF16, o cuantización GGUF para GPUs de consumo.
- Cabe en GPU de consumo solo mediante cuantización GGUF del base; no se detallan los ficheros GGUF concretos ni sus tamaños.
- Opciones de despliegue: vLLM con `--enable-lora` (documentado), llama.cpp/Ollama vía GGUF (formato publicado, sin instrucciones específicas).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yanauto/Qwen3.8-27B-Tenon | 108,8 M (adaptador sobre 27B) | no disponible (ejemplo con 32.768) | LoRA defensivo AppSec | apache-2.0 | Hugging Face (0 descargas) |
| yanauto/Qwen4-35B-A3B-Tenon | no disponible | no disponible | LoRA defensivo AppSec (hermano, base MoE) | no disponible | Hugging Face |
| Qwen/Qwen3.8-27B (base) | 27B (no confirmado en la información) | no disponible | Modelo generalista híbrido | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros adaptadores de seguridad ni con modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Artefacto experimental de un autor independiente y principiante; el propio autor declara que no ofrece garantías de seguridad para producción.
- Ninguno de los tracks de evaluación alcanza significación estadística; varios tienen N muy pequeño (12, 57, 60, 75), con intervalos de confianza amplios que cruzan cero.
- El track de alcanzabilidad VEX y el de estabilidad de agente muestran degradación frente al base (-2,7 pp y -3,3 pp), lo que desaconseja su uso autónomo en esas tareas.
- El guardarraíl de seguridad en modo regex crudo da FAIL (240/245 retención exacta por ID); solo pasa tras auditoría literal de las diferencias de fraseo. Cualquier integración debe replicar esa auditoría.
- Idiomas limitados a inglés y código; sin soporte multilingüe declarado.
- Longitud de contexto del adaptador no documentada; el ejemplo usa 32.768 tokens, pero no se confirma el máximo del base.
- Riesgo de alucinación no cuantificado en la información disponible; en tareas de seguridad, una clasificación errónea puede tener consecuencias directas.
- Sesgos conocidos: no documentados.
- El repositorio tiene 0 descargas y 0 likes, sin validación externa de la comunidad.
- El modelo base referenciado (`Qwen/Qwen3.8-27B`) debe verificarse en el Hub; la información proporcionada no confirma su existencia ni sus especificaciones.
- Uso comercial permitido por Apache 2.0, pero sin garantías de idoneidad para entornos regulados.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/yanauto/Qwen3.8-27B-Tenon
- Repositorio de código y registro de experimentos: https://github.com/yanauto/tenon
- Registro de experimentos: https://github.com/yanauto/tenon/blob/main/docs/EXPERIMENTS.md
- Adaptador hermano: https://huggingface.co/yanauto/Qwen4-35B-A3B-Tenon
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B (revisión fijada `37561816e66b5b9153b1b64c10968c18c1e6f4a0`)
- Blog inspirador citado por el autor: https://huggingface.co/blog/qwen4
