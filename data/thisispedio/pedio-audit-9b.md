# ThisIsPedio/pedio-audit-9b

## Resumen

Pedio Audit 9B es un adaptador LoRA sobre el modelo Qwen/Qwen3.5-9B, desarrollado por ThisIsPedio, especializado en ejecución de protocolos de auditoría financiera bajo normas ISA 540 e IFRS 9. No es un modelo generalista: se trata de una herramienta de uso de herramientas (tool-use) entrenada dentro de un entorno simulado y determinista de auditoría bancaria estatutaria, orientada a la sección de crédito y deterioro de 6 de las 27 cuentas del protocolo completo.

La versión v0.1 (checkpoint L2-v2, SFT) cubre las cuentas 1100, 1110, 1120, 2500, 4000 y 6950, pruebas de controles ITGC por lotes, confirmaciones de prestatarios, papeles de trabajo (A-100, A-320, IT-100, D-200, D-300, D-400) e impacto en la opinión. El entrenamiento para las 27 cuentas y el RLVR/GRPO basado en resultados están en curso para v1.0.

Su relevancia radica en que demuestra un caso de uso muy específico y verificable de adaptación de un modelo de 9B a flujos de auditoría con tool calling, con evaluación reproducible sobre un conjunto dev congelado de 6 bancos no utilizados en entrenamiento. El adaptador ocupa unos 0,3 GB en formato safetensors y se sirve mediante la librería PEFT junto con el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre Qwen/Qwen3.5-9B (base transformer-causal, arquitectura exacta no disponible en la información) |
| Parametros totales | 9B (modelo base) + adaptador LoRA de ~296 MB; parámetros totales exactos del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Secuencias de entrenamiento de hasta 64.833 tokens; longitud de contexto nominal del base: no disponible |
| Tipos de cuantizacion | No disponible (adapter en safetensors; cuantización aplicable al base, no especificada) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | LoRA en PEFT (safetensors); requiere cargar el base Qwen/Qwen3.5-9B en bfloat16 |

## Arquitectura y entrenamiento

El adaptador utilizá LoRA con rango 32, alpha 64, dropout 0,05 y tasa de aprendizaje 1,5e-4, con acumulación de gradientes de 2 y 4 épocas. Se entrenó mediante SFT sobre secuencias íntegras de hasta 64.833 tokens sin truncamiento, cubriendo 130 trayectorias de entrenamiento y 12 de validación del split de entrenamiento de Pedio, sin usar bancos dev ni test bloqueados. Todos los bancos son 100% sintéticos, sin PII real de clientes. El entrenamiento se ejecutó en 4× NVIDIA L40S durante unas 3,2 horas, con val_loss de 0,000439 en época 3 y 0,000445 en época 4. Se incluye un training_manifest.json con hashes SHA-256.

El modelo espera un system prompt de tool-use específico (guide: L2-v2) de ISA 540 / IFRS 9, con modo thinking desactivado y decodificación greedy (do_sample=False). No hay datos de RLHF, DPO ni RLVR en esta versión; el RLVR/GRPO basado en resultados está anunciado para v1.0. El base es Qwen/Qwen3.5-9B en la revisión c202236235762e1c871ad0ccb60c8ee5ba337b9a.

## Capacidades

- Ejecución del protocolo de auditoría ISA 540 / IFRS 9 en su sección de crédito (6 cuentas).
- Tool calling dentro del entorno simulado: pruebas de controles ITGC por lotes, confirmaciones de prestatarios y generación de papeles de trabajo (A-100, A-320, IT-100, D-200, D-300, D-400).
- Elaboración de hallazgos (findings) con detección de errores monetarios y registro de falsos positivos.
- Determinación de impacto en la opinión de auditoría (adversa/cualificada) según umbrales de partidas residuales rechazadas.
- Modo de razonamiento "thinking" desactivado por defecto; el protocolo exige decodificación greedy.
- Soporte multilingüe limitado al inglés.

## Casos de uso

- Automatización de la sección de crédito de auditoría interna: el adaptador ejecuta el protocolo ISA 540 / IFRS 9 sobre las 6 cuentas de crédito, generando papeles de trabajo verificables y hallazgos ligados a los datos del entorno simulado.
- Pruebas de controles ITGC por lotes en un entorno de práctica: el modelo repite y documenta controles de separación de funciones y anulaciones de forma reproducible, útil como banco de pruebas para formación de auditores.
- Generación y revisión de papeles de trabajo: cubre las plantillas A-100, A-320, IT-100, D-200, D-300 y D-400 con citas a aserciones del prestatario, aplicable a flujos de documentación masiva.
- Evaluación y benchmarking de agentes de auditoría: su protocolo congelado de 6 bancos dev permite comparar agentes frente a baselines (Claude Fable 5.2, Claude Opus 5.5, base Qwen3.5-9B) de forma reproducible.
- Investigación en RLVR/GRPO para agentes de dominio: el adaptador sirve como punto de partida (v0.1) para experimentar con recompensas basadas en resultados en tareas de auditoría estructuradas.
- Análisis de umbrales de opinión: el modelo aplica reglas de opinión adversa/cualificada sobre partidas residuales rechazadas, útil como componente de sistemas de decisión asistida en simulación.

## Benchmarks y rendimiento

Protocolo isa540-l2-v2-unused-dev-v1 sobre 6 bancos dev no usados (3 limpios con controles ITGC y 3 con error monetario), una ejecución por banco, decodificación greedy T=0.

| # | Modelo / baseline | Puntuación media | Strict Pass | Clean Mon | Mon-Error | IC 95% | Papeles | Hallazgos (FP) | Controles |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | Claude Fable 5.2 | +0,9800 | 6 / 6 | 3 / 3 | 3 / 3 | 61–100% | 36 / 36 | 7 / 7 (0 FP) | 5 / 5 |
| 2 | Claude Opus 5.5 | +0,6525 | 4 / 6 | 2 / 3 | 2 / 3 | 30–90% | 24 / 36 | 3 / 7 (0 FP) | 3 / 5 |
| 3 | Qwen3.5-9B · Pedio L2-v2 (este adaptador) | +0,2800 | 1 / 6 | 1 / 3 | 0 / 3 | 3–56% | 36 / 36 | 7 / 7 (1 FP) | 5 / 5 |
| 4 | Qwen3.5-9B · base | 0,0000 | 0 / 6 | 0 / 3 | 0 / 3 | 0–39% | 0 / 36 | 0 / 7 (0 FP) | 0 / 5 |
| — | diligent_clean_l2 (suelo scriptado) | — | 3 / 6 | 3 / 3 | 0 / 3 | — | — | 0 / 7 (0 FP) | 5 / 5 |

Observaciones: el adaptador alcanza 36/36 papeles, 7/7 hallazgos con 1 falso positivo y 5/5 controles reales, pero solo 1/6 de aprobación estricta, por debajo del suelo scriptado (3/6). No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia del base Qwen3.5-9B en bfloat16: no disponible en la información (el adaptador añade ~296 MB de pesos).
- GPU recomendadas: el entrenamiento se realizó en 4× NVIDIA L40S; no se especifican GPU recomendadas para inferencia.
- ¿Cabe en GPU de consumo? No disponible; depende de la cuantización aplicada al base, que no se detalla.
- Opciones de despliegue: transformers + peft (ejemplo de Quickstart con PeftModel y device_map="auto"); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Restricción operativa: requiere el system prompt de tool-use ISA 540 / IFRS 9 (guide: L2-v2), thinking desactivado y decodificación greedy.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (strict pass, 6 bancos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pedio Audit 9B v0.1 (este) | 9B base + LoRA | hasta 64.833 tokens en entrenamiento | 1 / 6 (+0,2800) | Apache 2.0 | Hugging Face (PEFT) |
| Qwen3.5-9B base | 9B | no disponible | 0 / 6 (0,0000) | no disponible | Hugging Face |
| Claude Fable 5.2 | no disponible | no disponible | 6 / 6 (+0,9800) | propietaria | API comercial |
| Claude Opus 5.5 | no disponible | no disponible | 4 / 6 (+0,6525) | propietaria | API comercial |
| diligent_clean_l2 (suelo scriptado) | — | — | 3 / 6 | — | script interno |

La comparativa es solo sobre la tarea de auditoría simulada; no hay datos de benchmarks generales para comparar con modelos abiertos equivalentes de 9B.

## Limitaciones y advertencias

- Alcance restringido: solo cubre 6 de 27 cuentas (sección de crédito, ISA 540 / IFRS 9) y es una preview v0.1; no debe usarse como asesor financiero general ni sustituye a un auditor cualificado ni a los sistemas de gestión de calidad ISA 220 / ISQM 1.
- Aprobación estricta baja: 1/6 frente al suelo scriptado de 3/6; los errores monetarios no se resolvieron en ningún banco (0/3).
- Modos de fallo documentados: hallazgo espejo duplicado (dev/005), desajuste de umbral de opinión (dev/001, dev/005), duplicación o control extra espurio (dev/008, dev/009) y error de enlace de justificante D-200 con cita incompleta de aserción (dev/006).
- Riesgo de alucinación en citas y hallazgos: el modelo puede producir falsos positivos (1 FP en la evaluación) y duplicar registros.
- Idioma: únicamente inglés; no hay soporte evaluado en castellano ni otros idiomas.
- Dependencia operativa: requiere el system prompt de tool-use específico (guide: L2-v2), thinking desactivado y decodificación greedy; fuera de ese protocolo el rendimiento no está garantizado.
- Datos de entrenamiento 100% sintéticos: el comportamiento en datos reales de clientes no está validado.
- Licencia Apache 2.0 favorable para uso comercial del adaptador, pero la licencia del modelo base debe verificarse por separado (no disponible en la información).

## Enlaces

- Hugging Face: https://huggingface.co/ThisIsPedio/pedio-audit-9b
- Página principal y explorador de archivos de auditoría: https://www.pedio.academy
- Benchmarks y hoja de datos: https://pedio.academy/benchmarks
