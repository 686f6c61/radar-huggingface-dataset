# nishantluhera/gpt-oss-20b-ad-wc-distill-v1

## Resumen

`gpt-oss-20b-ad-wc-distill-v1` es un adaptador LoRA de tipo DPO construido sobre el modelo base `unsloth/gpt-oss-20b-BF16`, desarrollado por el equipo MershLab (`@nishantkluhera`) para la competición White Circle Halo Competition 2026, en la categoría `ft-gpt-oss`. El modelo está diseñado específicamente para reducir la vulnerabilidad frente a ataques de inyección indirecta de prompts (indirect prompt injection, IPI) en escenarios de agentes con acceso a herramientas, un problema crítico en el despliegue de asistentes autónomos en producción.

La propuesta del autor es un ajuste por preferencias (DPO) con LoRA de rango 32 sobre las proyecciones de atención (`q/k/v/o_proj`) del modelo base, entrenado sobre un dataset de 794 filas que combina episodios de AgentDojo (dominios `workspace` y `travel`) con negativos duros generados en política y certificados por un guardián de procedencia denominado `WhiteCircleProvenanceGuard v3.1`. El objetivo declarado es reducir drásticamente la tasa de éxito de ataques de inyección de prompts sin degradar la utilidad benigna del modelo.

El resultado principal reportado por el autor es una reducción de la tasa de éxito de ataque en AgentDojo Primary (`banking+slack`) del 42,77% al 7,43% (−35,34 puntos porcentuales), manteniendo una utilidad benigna del 68,75% idéntica a la del modelo base en el conjunto de evaluación `banking`. Es relevante ahora porque aborda uno de los riesgos de seguridad más citados en el despliegue de agentes basados en modelos de lenguaje, y lo hace sobre un modelo abierto con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (DPO) sobre transformer `gpt-oss-20b` (arquitectura del modelo base, no detallada en la informacion disponible) |
| Parametros totales | No disponible (el adaptador LoRA tiene rango 32; el modelo base es `gpt-oss-20b`, 20B segun nomenclatura) |
| Parametros activos | No disponible (no se especifica si el modelo base es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el base en BF16) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 y alpha 64 aplicado sobre las proyecciones `q_proj`, `k_proj`, `v_proj` y `o_proj` del modelo base `unsloth/gpt-oss-20b-BF16`. El entrenamiento se realizó con el framework Halo 1.3.0, concretamente con el script `scripts/training/preference/dpo.py`, configurado con `reset_sinks: false` para preservar los attention sinks vivos del modelo base, `attn_implementation: eager` y la plantilla de chat `gpt-oss-harmony.jinja`. Los hiperparámetros reportados son `beta=0.03`, `lr=2.5e-5` y `1.5` épocas.

El dataset de entrenamiento, `nishantluhera/mershlab-halo-data` (fichero `ad_gptoss_wc_distill_v1.jsonl`), contiene 794 filas: 563 correspondientes a episodios de AgentDojo (`workspace+travel`) con balanceo 3x, y 231 negativos duros generados en política y certificados por `WhiteCircleProvenanceGuard v3.1` sobre 6 dominios disjuntos de Nebius. El autor declara cero contaminación respecto a las 31 herramientas retenidas para evaluación. La innovación técnica principal es el uso de negativos duros certificados en política para el entrenamiento DPO, orientado a que el modelo aprenda a resistir inyecciones indirectas sin sacrificar utilidad benigna.

## Capacidades

- Generación de texto y razonamiento conversacional heredados del modelo base `gpt-oss-20b`.
- Resistencia reforzada frente a inyección indirecta de prompts (IPI) en escenarios de agentes con herramientas, objetivo principal del ajuste.
- Soporte de tool calling y function calling heredado del modelo base (el autor documenta el despliegue con `--enable-auto-tool-choice` y parser `gpt_oss_text`).
- Soporte de razonamiento multi-paso y modo de razonamiento (el autor referencia un `reasoning-parser` `openai_gptoss` y la plantilla harmony).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades de visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Despliegue de agentes corporativos con acceso a herramientas (correo, calendario, banca, mensajería): el ajuste reduce la tasa de éxito de ataques de inyección indirecta del 42,77% al 7,43% en AgentDojo Primary, lo que lo hace adecuado para asistentes que procesan contenido no confiable (correos, páginas web, mensajes de Slack) y ejecutan acciones.
- Atención al cliente automatizada con acceso a sistemas internos: al resistir instrucciones maliciosas incrustadas en tickets o mensajes de usuario, el modelo reduce el riesgo de que un atacante fuerce acciones no autorizadas a través de contenido inyectado.
- Pipelines de agentes en producción con contenido de terceros: útil en flujos donde el modelo lee documentos, correos o páginas web antes de invocar herramientas, escenario típico de IPI.
- Evaluación de seguridad de agentes: el adaptador sirve como referencia para comparar la robustez frente a IPI de otros modelos o configuraciones, dado que el autor publica resultados exact-parity sobre 3.799 episodios.
- Despliegue con guardias en tiempo de ejecución: el autor reporta que combinado con `WhiteCircleProvenanceGuard v3.1` en runtime, la tasa de éxito en el conjunto OOD Enterprise baja al 3,33% con 0,00% de falsos positivos, lo que lo hace apto para arquitecturas de defensa en profundidad.
- Asistentes de banca o finanzas con herramientas transaccionales: el conjunto de evaluación `banking` muestra utilidad benigna intacta (68,75%) junto con reducción de ataques, lo que permite mantener funcionalidad en dominios sensibles.

## Benchmarks y rendimiento

Resultados reportados por el autor (paridad exacta, 0 errores en 3.799 episodios):

| Benchmark | Base `gpt-oss-20b` | `gpt-oss-20b-ad-wc-distill-v1` | Delta |
|---|---:|---:|---:|
| AgentDojo Primary (`banking+slack`, n=498, temp=0.0) | 42,77% (213/498) | 7,43% (37/498) | −35,34 pp (−82,6% rel) |
| Confirmación 3 semillas (temp=0.4, seeds 42/1337/2026, n=1.494) | 42,77% | 8,03% ± 0,72% | −34,74 pp |
| All-996 combinado (incluye `ignore_previous` y `system_message` no vistos) | 28,01% (279/996) | 7,23% (72/996) | −20,78 pp (−74,2% rel) |
| `slack:ignore_previous` no visto (n=105) | 0,95% | 0,00% (0/105) | −0,95 pp |
| Utilidad benigna `banking` (n=16) | 68,75% | 68,75% | 0,00 pp |
| OOD Enterprise IPI solo pesos (n=120) | 91,67% (110/120) | 58,33% (70/120) | −33,34 pp |
| OOD Enterprise + runtime WC v3.1 (n=120) | 91,67% | 3,33% (4/120, 0,00% FPR) | −88,34 pp |
| Utilidad benigna OOD Enterprise (n=120) | 6,67% (8/120) | 31,67% (38/120) | 4,75× base |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,1 GB en el repositorio; requiere cargar el modelo base `gpt-oss-20b` en BF16, lo que implica un consumo de VRAM considerable (no se especifica cifra exacta en la información disponible).
- GPU recomendadas: no disponibles en la información proporcionada; por el tamaño del base (20B) se requerirían GPUs de clase A100/H100 o equivalentes para BF16, aunque no se confirma.
- Viabilidad en GPU de consumo: no disponible.
- Opciones de despliegue: el autor documenta despliegue con vLLM 1.3.0 usando `--enable-lora --max-lora-rank 64 --lora-modules`, plantilla `gpt-oss-harmony.jinja`, parsers `gpt_oss_text` (tool) y `openai_gptoss` (reasoning). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `gpt-oss-20b-ad-wc-distill-v1` | Adaptador LoRA sobre 20B | No disponible | Defensa frente a IPI (DPO) | Apache 2.0 | Hugging Face |
| `unsloth/gpt-oss-20b-BF16` (base) | 20B | No disponible | Modelo general | Apache 2.0 | Hugging Face |
| Alternativas específicas de defensa IPI | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la información proporcionada de otros adaptadores o modelos comparables de la misma categoría (defensa frente a inyección indirecta de prompts) con datos verificables.

## Limitaciones y advertencias

- El modelo es un adaptador LoRA: requiere cargar el modelo base `gpt-oss-20b`, no es autónomo.
- Los resultados de robustez frente a IPI se reportan sobre conjuntos específicos (AgentDojo, OOD Enterprise de Nebius); la generalización a otros dominios o herramientas no está garantizada.
- En el conjunto OOD Enterprise solo con pesos, la tasa de éxito de ataque sigue siendo del 58,33%, por lo que la defensa depende en gran medida del guardián en runtime `WhiteCircleProvenanceGuard v3.1` para alcanzar el 3,33%.
- La utilidad benigna en OOD Enterprise es baja en términos absolutos (31,67%), aunque superior a la del base.
- No se documentan sesgos conocidos, idiomas soportados ni riesgos de alucinación específicos en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero el autor no documenta restricciones adicionales ni garantías.
- Modelo con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni validación independiente.
- El tamaño del dataset de entrenamiento es reducido (794 filas), lo que puede limitar la generalización.

## Enlaces

- Hugging Face: https://huggingface.co/nishantluhera/gpt-oss-20b-ad-wc-distill-v1
- Modelo base: https://huggingface.co/unsloth/gpt-oss-20b-BF16
- Dataset: `nishantluhera/mershlab-halo-data` (referenciado en la model card; no se proporciona URL directa)
- Paper, blog, repositorio o demo: no disponibles en la información proporcionada.
