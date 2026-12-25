# ThisIsPedio/qwen3.5-9b-pedio-isa540-l2-v2

## Resumen

`ThisIsPedio/qwen3.5-9b-pedio-isa540-l2-v2` es un adaptador LoRA (no un modelo completo) publicado por ThisIsPedio sobre el modelo base `Qwen/Qwen3.5-9B`. El adaptador se ha entrenado mediante SFT supervisado para ejecutar un protocolo especializado de auditoría estatutaria bancaria simulada, centrado en la norma ISA 540 (estimaciones contables) y la IFRS 9 (instrumentos financieros), dentro del entorno determinista de Pedio.

El adaptador tiene rango `r=32`, `alpha=64` y un peso en safetensors de aproximadamente 296 MB (0,3 GB en el repositorio). Está pensado como herramienta especializada de uso de herramientas (tool-use) para cubrir seis cuentas de crédito (`1100`, `1110`, `1120`, `2500`, `4000`, `6950`), pruebas de controles ITGC por lotes, confirmaciones de prestatarios, papeles de trabajo (`A-100`, `A-320`, `IT-100`, `D-200`, `D-300`, `D-400`) e impacto en la opinión de auditoría.

Es relevante ahora porque demuestra un caso de adaptación vertical de un LLM de 9B a un dominio regulado con datos 100 % sintéticos y sin PII real, y porque el autor publica de forma transparente un resultado aún insuficiente (1/6 de aprobación estricta en el conjunto de desarrollo) antes de una fase posterior de RLVR/GRPO. La ficha se presenta como vista previa de investigación (`L2-v2`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen/Qwen3.5-9B; rango r=32, alpha=64, dropout=0.05 |
| Parametros totales | No disponible para el adaptador (el modelo base tiene 9B segun su nombre) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible explicitamente; las trayectorias de entrenamiento alcanzan hasta 64.833 tokens sin truncar |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador LoRA PEFT, ~296 MB) |
| Modelo base | Qwen/Qwen3.5-9B (revision c202236235762e1c871ad0ccb60c8ee5ba337b9a) |
| Libreria | peft |
| Tamano del repo | 0,3 GB |
| Pipeline | text-generation |
| Descargas / likes | 0 descargas, 1 like |
| Fecha de creacion | 2026-12-25 |

## Arquitectura y entrenamiento

El adaptador se construye como LoRA de bajo rango sobre `Qwen/Qwen3.5-9B` (revision `c202236235762e1c871ad0ccb60c8ee5ba337b9a`), con `r=32`, `alpha=64`, `dropout=0.05`, tasa de aprendizaje `1.5e-4`, acumulación de gradiente 2 y 4 épocas. El entrenamiento es SFT supervisado sobre trayectorias completas (`raw_intact`) de hasta 64.833 tokens, sin truncamiento.

Los datos proceden únicamente del split de entrenamiento de Pedio: 130 trayectorias de entrenamiento y 12 de validación, con cero bancos de desarrollo o de test bloqueado. Todos los bancos son 100 % sintéticos, sin PII de clientes reales. El entrenamiento se realizó en 4× NVIDIA L40S durante aproximadamente 3,2 horas, alcanzando `val_loss = 0.000439` en la época 3 y `0.000445` en la época 4. El autor incluye un `training_manifest.json` con hashes SHA-256 de los ficheros para verificar la integridad. No se documenta en la información disponible el uso de RLHF, DPO ni otras técnicas de alineación en esta versión.

## Capacidades

- Ejecución de un protocolo especializado de auditoría ISA 540 / IFRS 9 sobre seis cuentas de crédito concretas (`1100`, `1110`, `1120`, `2500`, `4000`, `6950`).
- Pruebas de controles ITGC por lotes y filing de controles.
- Generación de papeles de trabajo (`A-100`, `A-320`, `IT-100`, `D-200`, `D-300`, `D-400`).
- Gestión de confirmaciones de prestatarios y vinculación de recibos (`D-200`).
- Determinación de impacto en la opinión de auditoría (reglas de opinión adversa/cualificada).
- Uso de herramientas (tool-use) dentro de un entorno simulado determinista.
- Razonamiento multi-paso orientado a agente de auditoría.
- Capacidad multilingüe: solo inglés.
- No es un chatbot generalista ni un asesor financiero general.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Automatización de papeles de trabajo de auditoría: el adaptador puede generar los papeles `A-100`, `A-320`, `IT-100`, `D-200`, `D-300` y `D-400` dentro del protocolo `guide: L2-v2`, reduciendo trabajo manual repetitivo en tareas estructuradas.
- Pruebas de controles ITGC por lotes: el modelo ejecuta y registra controles de separación de funciones y overrides, útil para equipos de auditoría de sistemas que necesitan trazabilidad por lote.
- Evaluación de estimaciones contables bajo ISA 540: el adaptador aplica reglas de umbral de opinión sobre partidas residuales rechazadas, adecuado para simulaciones de formación o validación de metodologías internas.
- Clasificación de instrumentos financieros bajo IFRS 9: en un entorno sintético, sirve para validar la lógica de staging y de provisión esperada sobre las cuentas de crédito del alcance.
- Formación y evaluación de auditores junior: al ejecutarse sobre bancos sintéticos sin PII, permite practicar el protocolo completo sin riesgo de confidencialidad.
- Investigación en adaptación vertical de LLM: el adaptador y su manifiesto de integridad sirven como referencia reproducible para estudiar SFT de bajo rango en dominios regulados.
- Integración en pipelines de agentes de auditoría: al ser un adaptador PEFT sobre Qwen3.5-9B, puede cargarse junto al modelo base en un orquestador que gestione tool calling y decodificación greedy.

## Benchmarks y rendimiento

Evaluación sobre el conjunto de desarrollo congelado de 6 bancos no usados en entrenamiento (`isa540-l2-v2-unused-dev-v1`), una ejecución por banco, decodificación greedy `T=0`:

| # | Modelo / Baseline | Mean Score | Strict Pass | Clean Mon | Mon-Error | 95% CI | Papers | Findings (FP) | Controls |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | Claude Fable 5.2 | +0,9800 | 6 / 6 | 3 / 3 | 3 / 3 | 61–100 % | 36 / 36 | 7 / 7 (0 FP) | 5 / 5 |
| 2 | Claude Opus 5.5 | +0,6525 | 4 / 6 | 2 / 3 | 2 / 3 | 30–90 % | 24 / 36 | 3 / 7 (0 FP) | 3 / 5 |
| 3 | Qwen3.5-9B · Pedio L2-v2 (este adaptador) | +0,2800 | 1 / 6 | 1 / 3 | 0 / 3 | 3–56 % | 36 / 36 | 7 / 7 (1 FP) | 5 / 5 |
| 4 | Qwen3.5-9B · base | 0,0000 | 0 / 6 | 0 / 3 | 0 / 3 | 0–39 % | 0 / 36 | 0 / 7 (0 FP) | 0 / 5 |
| — | `diligent_clean_l2` (suelo scriptado) | — | 3 / 6 | 3 / 3 | 0 / 3 | — | — | 0 / 7 (0 FP) | 5 / 5 |

Lectura: el adaptador completa el 100 % de papeles y controles y detecta los 7 hallazgos plantados, pero solo aprueba estrictamente 1 de 6 bancos, por debajo del suelo scriptado `diligent_clean_l2` (3/6). El autor lo declara explícitamente como vista previa previa a una fase RLVR/GRPO.

## Requisitos de hardware

- El adaptador LoRA ocupa ~296 MB; el modelo base Qwen3.5-9B debe cargarse aparte.
- VRAM estimada para inferencia: no disponible en la información proporcionada; depende de la cuantización del modelo base (bfloat16, 8 bits, 4 bits).
- GPU recomendadas: no especificadas; el entrenamiento se realizó en 4× NVIDIA L40S.
- Encaje en GPU de consumo: no disponible explícitamente; depende del formato de cuantización elegido para el modelo base.
- Opciones de despliegue: carga mediante `transformers` + `peft` (`PeftModel.from_pretrained`), con `device_map="auto"` y `torch_dtype=torch.bfloat16`. No se documentan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponibles.
- Requiere el prompt de sistema del protocolo ISA 540 / IFRS 9 de Pedio (`guide: L2-v2`), razonamiento desactivado y decodificación greedy (`do_sample=False`).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Strict Pass (dev) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.5-9B · Pedio L2-v2 (este adaptador) | LoRA sobre Qwen3.5-9B | 9B base + adaptador r=32 | No disponible (hasta 64.833 tokens en entrenamiento) | 1 / 6 | Apache 2.0 | Hugging Face |
| Qwen3.5-9B · base | LLM generalista | 9B | No disponible | 0 / 6 | Segun el modelo base | Hugging Face |
| Claude Fable 5.2 | LLM propietario | No disponible | No disponible | 6 / 6 | Propietaria | API |
| Claude Opus 5.5 | LLM propietario | No disponible | No disponible | 4 / 6 | Propietaria | API |
| `diligent_clean_l2` | Baseline scriptado | No aplica | No aplica | 3 / 6 | — | Entorno Pedio |

No se dispone de otros adaptadores comparables de la misma categoría (auditoría ISA 540 / IFRS 9) en la información proporcionada.

## Limitaciones y advertencias

- Vista previa de investigación (`L2-v2`): el rendimiento estricto (1/6) está por debajo del suelo scriptado (3/6); no debe usarse como sustituto de un auditor cualificado ni de un sistema de gestión de calidad bajo ISA 220 / ISQM 1.
- No es un chatbot generalista ni un asesor financiero; fuera del protocolo `guide: L2-v2` su comportamiento no está garantizado.
- Modos de fallo documentados en el conjunto de desarrollo: hallazgo espejo/duplicado (`dev/005`, 1 FP), desajuste de umbral de opinión (`dev/001`, `dev/005`), filing duplicado o espurio de controles (`dev/008`, `dev/009`) y vinculación incompleta de recibos en `D-200` (`dev/006`, cita `M3`).
- Riesgo de alucinación en la generación de papeles y citas de aserciones del prestatario.
- Solo inglés; no se documenta soporte multilingüe.
- Requiere prompt de sistema específico y decodificación greedy; el comportamiento con muestreo o prompts distintos no está evaluado.
- Entrenado exclusivamente con datos sintéticos de Pedio (130 trayectorias de train, 12 de validación); la generalización a bancos reales no está demostrada.
- Licencia Apache 2.0 en el adaptador; las condiciones del modelo base Qwen3.5-9B deben verificarse por separado.
- Sin descargas ni validación comunitaria (0 descargas, 1 like en el momento de la ficha).

## Enlaces

- Hugging Face: https://huggingface.co/ThisIsPedio/qwen3.5-9b-pedio-isa540-l2-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Homepage y explorador de ficheros de auditoría: https://pedio.academy
- Benchmarks y datasheet: https://pedio.academy/benchmarks
