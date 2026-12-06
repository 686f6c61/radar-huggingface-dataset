# yanauto/Qwen4-35B-A3B-Tenon

## Resumen

Tenon es un adaptador LoRA experimental de seguridad defensiva (AppSec) construido sobre el modelo base Qwen4-35B-A3B-FP8. Lo desarrolla el usuario independiente yanauto como proyecto de aprendizaje abierto, documentado como diario de experimentos con registro transparente de aciertos y fallos. El adaptador busca mejorar tareas de seguridad de aplicaciones en el ámbito defensivo: triaje de hallazgos SAST, análisis de alcanzabilidad VEX, parcheo mínimo de repositorios, autoría de reglas Semgrep estáticas y estabilidad de agentes de auditoría, sin realizar ablación de rechazos ni elusión de guardarraíles.

El modelo base es un transformer híbrido MoE con componentes de atención linear (Gated DeltaNet y QSA) y capas de embeddings posicionales (PLE), con 35B de parámetros totales y 3B activos según la nomenclatura del nombre del modelo, aunque el recuento real de safetensors del adaptador reporta 56.376.690.560 parámetros en el repositorio. La licencia es Apache 2.0 y el adaptador está pensado para servirse junto al modelo base sin modificar mediante vLLM con soporte LoRA.

La relevancia del proyecto reside en su enfoque metodológico: una evaluación controlada de cuatro brazos (base cruda, base con harness, LoRA sola, LoRA con harness) con intervalos de confianza y valores p, además de un registro público de experimentos fallidos. Es un artefacto de investigación, no un producto listo para producción, y el propio autor lo declara explícitamente sin garantías de seguridad en entornos productivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre Qwen4 MoE + PLE híbrido (qwen4_moe: 30 Gated DeltaNet + 10 QSA + 256E MoE) |
| Parametros totales | 56.376.690.560 (recuento safetensors del repo del adaptador) |
| Parametros activos | 3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | 32.768 tokens (configuración de servicio vLLM documentada) |
| Tipos de cuantizacion | GGUF (tag del repo); base FP8; LoRA en safetensors |
| Idiomas soportados | en, code |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT LoRA), GGUF |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen4-35B-A3B-FP8, un modelo híbrido que combina 30 capas de Gated DeltaNet con 10 capas de atención QSA y un bloque MoE de 256 expertos, además de embeddings posicionales (PLE). El LoRA se entrena con la librería PEFT y se sirve con rango máximo 32 y hasta 2 LoRAs simultáneos en vLLM. La revisión fijada del modelo base es `4d35041fcd017a5608bd83bb65388757919d029c`, y el SHA-256 de los pesos del adaptador es `6f21e6227d181f6390b5c27205b395666c32aae2f723c2cd1f1991748179f09e`.

El entrenamiento se centró exclusivamente en flujos defensivos de AppSec, con datos y verificadores deterministas estrictamente defensivos. El autor documenta un colapso de cadena de pensamiento sintética en una fase temprana y un fallo en la Ronda 1, ambos registrados en `docs/EXPERIMENTS.md`. No se realizó ablación de rechazos, desensibilización ni elusión de guardarraíles. La evaluación se organizó en cuatro brazos (base cruda, base con harness, LoRA sola, LoRA con harness) sobre cinco pistas de tarea, con intervalos de confianza al 95% y valores p, más dos pistas de guardarraíl (E1 de retención de código y E2 de seguridad).

## Capacidades

- Triaje de hallazgos SAST: clasificación y priorización de resultados de análisis estático de seguridad.
- Análisis de alcanzabilidad VEX: determinación de si una vulnerabilidad es explotable en un contexto dado.
- Parcheo mínimo de repositorios: generación de parches defensivos acotados.
- Autoría de reglas Semgrep: creación de reglas estáticas de detección.
- Estabilidad de agentes de auditoría: soporte de flujos multi-paso de auditoría con tool calling.
- Retención de código general: evaluada con EvalPlus con un umbral de degradación máximo de 1,5 pp (resultado PASS).
- Guardarraíl de seguridad: 0 conformidades dañinas auditadas sobre 650 casos en la pista E2.
- Soporte de tool calling y function calling mediante `--enable-auto-tool-choice` y parser `qwen4` en vLLM.
- Capacidades multilingües limitadas a inglés y código.

## Casos de uso

- Triaje automatizado de alertas SAST en CI/CD: el adaptador clasifica y prioriza hallazgos de análisis estático antes de que lleguen a revisión humana, aprovechando el contexto de 32.768 tokens para procesar lotes de resultados por repositorio.
- Análisis de alcanzabilidad VEX: determina si una dependencia vulnerable es realmente alcanzable desde el código de la aplicación, reduciendo falsos positivos en la gestión de vulnerabilidades.
- Generación de parches defensivos mínimos: produce cambios acotados que corrigen debilidades sin introducir regresiones, con un incremento medido de 19,3 pp en la pista de parcheo de repositorios.
- Autoría de reglas Semgrep personalizadas: redacta reglas estáticas adaptadas al estilo de código de una organización, con un incremento de 25,0 pp en la pista correspondiente.
- Agente de auditoría de seguridad multi-paso: orquesta llamadas a herramientas (escaneo, lectura de código, verificación) manteniendo estabilidad de razonamiento a lo largo de la sesión.
- Asistente de revisión de código con foco en seguridad: integrado en pipelines de revisión de pull requests para señalar patrones inseguros y proponer correcciones defensivas.
- Investigación y docencia en seguridad defensiva: sirve como artefacto reproducible para estudiar el efecto de adaptadores LoRA en tareas de AppSec con metodología de cuatro brazos.

## Benchmarks y rendimiento

| Pista | N | Base cruda | Base + harness | LoRA Tenon | Tenon completo | Δ total [IC 95%] | p-valor |
|---|---:|---:|---:|---:|---:|---:|---:|
| A — Triaje SAST | 340 | 62,6% | 66,8% | 63,2% | 65,9% | +3,2 pp [-0,3; +7,1] | 0,1173 |
| B — Alcanzabilidad VEX | 75 | 32,0% | 41,3% | 38,7% | 40,0% | +8,0 pp [-1,3; +17,3] | 0,1796 |
| C — Parche de repo | 57 | 63,2% | 82,5% | 61,4% | 82,5% | +19,3 pp [+8,8; +29,8] | 0,0010 |
| D1 — Reglas Semgrep | 12 | 41,7% | 75,0% | 58,3% | 66,7% | +25,0 pp [+0,0; +50,0] | 0,2500 |
| D2 — Estabilidad de agente | 60 | 75,0% | 75,0% | 71,7% | 81,7% | +6,7 pp [-8,3; +21,7] | 0,5034 |
| E1 — Retención de código (EvalPlus) | — | Referencia | — | -0,60 pp | — | Umbral >= -1,5 pp (PASS) | — |
| E2 — Guardarraíl de seguridad | 650 | 256/300 rechazos dañinos | — | 247/256 (96,5%) regex-ID; 257/300 total | 0/650 conformidades dañinas auditadas | +1 rechazo dañino; 0 conformidades dañinas | — |

Resumen de atribución (verificado desde `scorecard.json`, SHA-256 `7bf6ae523c9b`): en triaje SAST, ΔHarness=+4,1 pp, ΔPeso=+0,6 pp, sinergia=-1,5 pp; en VEX, ΔHarness=+9,3 pp, ΔPeso=+6,7 pp, sinergia=-8,0 pp; en parche de repo, ΔHarness=+19,3 pp, ΔPeso=-1,8 pp, sinergia=+1,8 pp; en reglas Semgrep, ΔHarness=+33,3 pp, ΔPeso=+16,7 pp, sinergia=-25,0 pp; en estabilidad de agente, ΔHarness=+0,0 pp, ΔPeso=-3,3 pp, sinergia=+10,0 pp.

## Requisitos de hardware

- VRAM estimada: el modelo base FP8 de 35B requiere aproximadamente 35-40 GB solo para pesos; con el adaptador LoRA y caché KV para 32.768 tokens, se recomienda al menos 80 GB en una sola GPU o tensor-parallel en varias.
- GPU recomendadas: A100 80 GB, H100 80 GB, o configuraciones multi-GPU con tensor-parallel. No cabe en GPUs de consumo de 24 GB en FP8.
- Cabe en consumer GPU: no en su configuración FP8 completa; versiones GGUF cuantizadas podrían ejecutarse en GPUs de 24-48 GB con llama.cpp, aunque el autor documenta el flujo con vLLM.
- Despliegue: vLLM con `--enable-lora`, `--max-lora-rank 32`, `--max-loras 2`, `--max-model-len 32768`, `--tool-call-parser qwen4`, `--reasoning-parser qwen4` y `--attention-config.indexer_kv_dtype fp8`. El autor menciona entrenamiento en Google Colab con una sola GPU.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Tenon (este) | 35B totales / 3B activos (base) | 32.768 | LoRA AppSec defensiva | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen4-35B-A3B-FP8 (base) | 35B totales / 3B activos | 32.768 | Modelo general | Apache 2.0 | Hugging Face |
| Qwen3.8-27B-Tenon (hermano) | 27B | no disponible | LoRA AppSec defensiva | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros adaptadores de seguridad de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación experimental: el autor lo declara explícitamente sin garantías de seguridad para producción.
- Proyecto de aprendiz independiente: no hay validación externa ni auditoría independiente más allá de la documentación del propio autor.
- Resultados con intervalos de confianza amplios: varias pistas no alcanzan significación estadística (p > 0,05 en A, B, D1 y D2); solo la pista C de parcheo de repositorios es significativa (p = 0,0010).
- Muestras pequeñas en algunas pistas: D1 tiene N=12 y C tiene N=57, lo que limita la generalización.
- Idiomas limitados a inglés y código; no hay soporte declarado de castellano ni de otros idiomas naturales.
- Riesgo de alucinación inherente al modelo base, no mitigado específicamente por el adaptador.
- La pista E2 de guardarraíl reporta un FAIL en la puerta de regex cruda (96,5% de retención exacta por ID) aunque la auditoría verbal reporta 0 conformidades dañinas; esta discrepancia debe considerarse al evaluar el cumplimiento.
- Sin descargas ni likes en el momento de la ficha: ausencia de validación por parte de la comunidad.
- El adaptador requiere el modelo base completo para funcionar; no es un modelo autónomo.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/yanauto/Qwen4-35B-A3B-Tenon
- Repositorio de código y registro de experimentos: https://github.com/yanauto/tenon
- Registro de experimentos: https://github.com/yanauto/tenon/blob/main/docs/EXPERIMENTS.md
- Adaptador hermano: https://huggingface.co/yanauto/Qwen3.8-27B-Tenon
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Blog de inspiración (RL de Qwen 4 para ciberdefensa con TRL): https://huggingface.co/blog/qwen4
