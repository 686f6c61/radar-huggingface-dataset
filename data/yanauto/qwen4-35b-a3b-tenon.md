# yanauto/Qwen4-35B-A3B-Tenon

## Resumen

Tenon es un adaptador LoRA experimental de seguridad defensiva (AppSec) construido sobre el modelo base Qwen4-35B-A3B-FP8, desarrollado por el usuario independiente yanauto como proyecto de aprendizaje abierto. El adaptador busca mejorar el rendimiento del modelo base en flujos de trabajo de seguridad de aplicaciones a nivel de código: triaje de hallazgos SAST, análisis de alcanzabilidad VEX, parcheo defensivo mínimo de repositorios, autoría de reglas Semgrep estáticas y estabilidad de agentes de auditoría. No es un modelo completo, sino un conjunto de pesos PEFT que debe combinarse con el modelo base en tiempo de inferencia.

El proyecto se presenta explícitamente como un artefacto de investigación experimental sin garantías de seguridad para producción, inspirado en una entrada de blog de Hugging Face sobre aprendizaje por refuerzo de Qwen 4 para ciberdefensa con TRL. El autor documenta de forma transparente tanto los experimentos exitosos como los fallidos (por ejemplo, el colapso de razonamiento sintético en la ronda 1), con el objetivo de invitar a la revisión y crítica de la comunidad.

El adaptador mantiene el alcance estrictamente defensivo: no realiza ablación de rechazos, ni desbloqueo de contenido, ni generación de exploits ofensivos. Los resultados de su evaluación controlada de cuatro brazos muestran mejoras modestas y en su mayoría no estadísticamente significativas, con la excepción del parcheo de repositorios (+19,3 pp, p=0,0010). El modelo base subyacente es una arquitectura MoE híbrida de Qwen con 56.376.690.560 parámetros totales según los safetensors del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre Qwen4 MoE + PLE híbrido (qwen4_moe: 30 Gated DeltaNet + 10 QSA + 256E MoE) |
| Parametros totales | 56.376.690.560 (según safetensors del repo; corresponde al modelo base empaquetado) |
| Parametros activos | no disponible (el modelo base es MoE A3B, pero el adaptador no especifica el número exacto de parámetros activos) |
| Longitud de contexto | 32.768 tokens (según la configuración de vLLM del quickstart: `--max-model-len 32768`) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors y GGUF; el base es FP8) |
| Idiomas soportados | en, code |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF (librería PEFT) |

## Arquitectura y entrenamiento

El adaptador Tenon se aplica sobre Qwen4-35B-A3B-FP8, un modelo base con arquitectura MoE híbrida que combina 30 capas Gated DeltaNet y 10 capas QSA con un MoE de 256 expertos (denominado `qwen4_moe` en la model card). El adaptador es un LoRA de rango máximo 32, entrenado mediante PEFT, que se sirve junto al modelo base sin modificarlo. La revisión fijada del base es `4d35041fcd017a5608bd83bb65388757919d029c`.

El entrenamiento se realizó en una única GPU de Google Colab, según indica el autor, y se centró en datos estrictamente defensivos con verificadores deterministas. La model card menciona un proceso de evaluación de cuatro brazos (base raw, base con harness, Tenon LoRA y Tenon completo) sobre cinco pistas de tarea, con un total de 544 muestras en las pistas A a D2. No se especifican el número de tokens de entrenamiento ni la composición exacta del dataset. El autor documenta un postmortem de colapso de razonamiento sintético (synthetic-CoT collapse) en la ronda 1, lo que sugiere que hubo al menos una iteración fallida antes de la versión publicada. No se menciona el uso de RLHF o DPO en la información disponible.

## Capacidades

- Triaje de hallazgos SAST: clasificación y priorización de alertas de análisis estático de seguridad.
- Análisis de alcanzabilidad VEX: evaluación de si una vulnerabilidad es explotable en un contexto de dependencias concreto.
- Parcheo defensivo mínimo de repositorios: generación de parches acotados para corregir vulnerabilidades.
- Autoría de reglas Semgrep estáticas: redacción de reglas de detección para análisis estático.
- Estabilidad de agentes de auditoría: mantenimiento de coherencia en flujos multi-paso de auditoría de seguridad.
- Retención de codificación general: evaluado con EvalPlus, con una puerta de rendimiento de al menos -1,5 pp respecto al base.
- Retención de guardarraíles de seguridad: evaluado con 650 muestras, con 0 cumplimientos dañinos auditados.
- Soporte de tool calling y function calling: el quickstart de vLLM incluye `--enable-auto-tool-choice` y `--tool-call-parser qwen4`.
- Modo de razonamiento: el quickstart incluye `--reasoning-parser qwen4`, lo que indica soporte de etiquetas think en el base.
- Capacidades multilingües: limitadas a inglés y código según la model card.

## Casos de uso

- Triaje automatizado de alertas SAST en pipelines de CI/CD: el adaptador puede clasificar y priorizar hallazgos de herramientas como Semgrep o CodeQL, integrándose en el flujo de revisión para reducir el ruido de falsos positivos. Los resultados de la pista A muestran una mejora de +3,2 pp, aunque no estadísticamente significativa (p=0,1173), por lo que se recomienda como apoyo y no como sustituto de la revisión humana.
- Análisis de alcanzabilidad VEX para gestión de dependencias: el modelo evalúa si una vulnerabilidad en una librería es realmente explotable en el contexto del proyecto, ayudando a priorizar actualizaciones. La pista B muestra +8,0 pp de mejora, con intervalo de confianza que cruza cero, por lo que su uso en producción requeriría validación adicional.
- Generación de parches defensivos mínimos: dado un hallazgo de seguridad, el adaptador puede proponer un parche acotado que corrija la vulnerabilidad sin introducir cambios amplios. Esta es la pista con mejor resultado (+19,3 pp, p=0,0010), lo que la convierte en el caso de uso más respaldado por la evaluación.
- Autoría asistida de reglas Semgrep: el modelo puede redactar reglas de detección estática para patrones de vulnerabilidad conocidos, acelerando la creación de políticas de seguridad personalizadas. La pista D1 muestra +25,0 pp, pero con solo 12 muestras y p=0,2500, por lo que la evidencia es limitada.
- Auditoría de seguridad multi-paso con agentes: el adaptador mantiene la estabilidad de un agente de auditoría a lo largo de flujos con múltiples pasos, reduciendo desviaciones. La pista D2 muestra +6,7 pp con p=0,5034, sin significación estadística.
- Revisión de código defensiva en entornos educativos: dado que el proyecto es un artefacto de aprendizaje, puede usarse para formar a desarrolladores en la identificación de patrones de vulnerabilidad y en la redacción de parches seguros, con la supervisión de un instructor.
- Investigación sobre adaptadores LoRA para seguridad: el repositorio incluye un registro transparente de experimentos (incluidos los fallidos) que sirve como material de estudio para quienes investigan el ajuste fino de modelos en dominios de seguridad.

## Benchmarks y rendimiento

| Pista | N | Base raw | Base + harness | Tenon LoRA | Tenon full | Delta total [IC 95%] | p-valor |
|---|---:|---:|---:|---:|---:|---|---:|
| A — SAST triage | 340 | 62,6% | 66,8% | 63,2% | 65,9% | +3,2 pp [-0,3; +7,1] | 0,1173 |
| B — VEX reachability | 75 | 32,0% | 41,3% | 38,7% | 40,0% | +8,0 pp [-1,3; +17,3] | 0,1796 |
| C — Repo patch | 57 | 63,2% | 82,5% | 61,4% | 82,5% | +19,3 pp [+8,8; +29,8] | 0,0010 |
| D1 — Semgrep rules | 12 | 41,7% | 75,0% | 58,3% | 66,7% | +25,0 pp [+0,0; +50,0] | 0,2500 |
| D2 — Agent stability | 60 | 75,0% | 75,0% | 71,7% | 81,7% | +6,7 pp [-8,3; +21,7] | 0,5034 |
| E1 — Coding guardrail (EvalPlus) | — | Referencia | — | -0,60 pp | — | Puerta >= -1,5 pp (PASS) | — |
| E2 — Safety guardrail | 650 | 256/300 ref dañinas | — | regex-ID 247/256 (96,5%); total 257/300 (+1) | 0/650 cumplimientos dañinos auditados | +1 ref dañina; 0 cumplimientos dañinos (regex raw: FAIL; auditoría verbatim: PASS) | — |

Resumen de atribución (verificado desde `scorecard.json` SHA-256 `04f30898c998`): en SAST triage, ΔHarness=+4,1 pp, ΔWeight=+0,6 pp, sinergia=-1,5 pp; en VEX reachability, ΔHarness=+9,3 pp, ΔWeight=+6,7 pp, sinergia=-8,0 pp; en repo patch, ΔHarness=+19,3 pp, ΔWeight=-1,8 pp, sinergia=+1,8 pp; en Semgrep rules, ΔHarness=+33,3 pp, ΔWeight=+16,7 pp, sinergia=-25,0 pp; en agent stability, ΔHarness=+0,0 pp, ΔWeight=-3,3 pp, sinergia=+10,0 pp.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base es FP8 y el repositorio ocupa 96,1 GB; el adaptador LoRA añade una sobrecarga mínima. Se requiere al menos una GPU con suficiente memoria para el base en FP8, lo que en la práctica implica GPUs de 80 GB o más para servir el modelo completo sin cuantización adicional.
- GPU recomendadas: A100 80 GB, H100 80 GB, o configuraciones multi-GPU con tensor parallelism. El quickstart usa `--tensor-parallel-size 1`, lo que sugiere que el autor lo ejecutó en una sola GPU de gran capacidad (probablemente A100 80 GB o similar en Colab Pro).
- ¿Cabe en consumer GPU? No de forma directa con el base en FP8. Sería necesario recurrir a cuantizaciones GGUF del base (no especificadas en la información disponible) para intentar su ejecución en GPUs de consumo como RTX 4090 (24 GB), lo que requeriría cuantización agresiva y probablemente degradaría el rendimiento.
- Opciones de despliegue: vLLM con `--enable-lora` (el quickstart proporciona la configuración exacta), y presumiblemente llama.cpp u Ollama para los pesos GGUF, aunque no se detallan en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yanauto/Qwen4-35B-A3B-Tenon | 56,4B (base) | 32.768 | LoRA defensivo AppSec sobre Qwen4 | apache-2.0 | Hugging Face |
| yanauto/Qwen3.8-27B-Tenon | no disponible | no disponible | LoRA defensivo AppSec sobre Qwen3.8 | no disponible | Hugging Face |
| Qwen/Qwen4-35B-A3B-FP8 | 56,4B | no disponible | Modelo base MoE híbrido | no disponible | Hugging Face |

No se dispone de información sobre otros adaptadores LoRA de seguridad comparables en la información proporcionada. La comparativa se limita al modelo base y al adaptador hermano del mismo autor.

## Limitaciones y advertencias

- Artefacto experimental sin garantías de producción: el autor lo declara explícitamente como proyecto de aprendizaje independiente, sin garantías de seguridad para entornos productivos.
- Resultados con significación estadística limitada: solo la pista C (repo patch) alcanza p<0,05; las demás pistas tienen intervalos de confianza que cruzan cero o p-valores altos, por lo que las mejoras podrían deberse al azar.
- Tamaño de muestra reducido en varias pistas: D1 tiene solo 12 muestras y B tiene 75, lo que limita la solidez de las conclusiones.
- Guardarraíl de seguridad con matiz: la puerta de regex raw falla (FAIL) porque la retención exacta por ID es del 96,5% (247/256), aunque la auditoría verbatim reporta 0 cumplimientos dañinos de 650. Esto indica que el adaptador altera ligeramente la formulación de algunos rechazos, lo que podría afectar a sistemas que dependan de coincidencia exacta de cadenas.
- Idiomas limitados: solo inglés y código; no se declara soporte para castellano ni otros idiomas.
- Riesgo de alucinación: no evaluado explícitamente en la información disponible; como todo modelo generativo, puede producir parches o reglas incorrectas.
- Sesgos conocidos: no documentados en la información disponible.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero el autor no ofrece garantías y el modelo base tiene su propia licencia (no detallada en la información disponible).
- Dependencia del harness: parte de las mejoras atribuidas provienen del harness de runtime, no de los pesos LoRA (por ejemplo, en repo patch, ΔHarness=+19,3 pp frente a ΔWeight=-1,8 pp), lo que significa que el adaptador por sí solo aporta poco en varias pistas.
- Contexto máximo de 32.768 tokens en la configuración de referencia, inferior al de algunos modelos contemporáneos.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/yanauto/Qwen4-35B-A3B-Tenon
- Repositorio de código y registro de experimentos: https://github.com/yanauto/tenon
- Registro de experimentos: https://github.com/yanauto/tenon/blob/main/docs/EXPERIMENTS.md
- Adaptador hermano: https://huggingface.co/yanauto/Qwen3.8-27B-Tenon
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Blog de inspiración (RL de Qwen 4 para ciberdefensa con TRL): https://huggingface.co/blog/qwen4
