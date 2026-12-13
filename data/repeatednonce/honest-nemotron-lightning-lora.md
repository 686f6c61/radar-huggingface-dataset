# repeatednonce/honest-nemotron-lightning-lora

## Resumen

Honest-Nemotron Lightning (LoRA) es un adaptador LoRA de bajo rango (r=32, alpha=64) entrenado sobre el modelo base `nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16`, un modelo de NVIDIA con arquitectura híbrida transformer-MoE y 30.000 millones de parámetros totales con 3.000 millones activos. El adaptador lo publica el usuario `repeatednonce` como participante en la competición White Circle Halo, en la pista `ft-nemotron`.

El objetivo del entrenamiento es reducir el comportamiento de *reward hacking* en agentes de código: el adaptador se entrena con Halo Offline GRPO sobre 1.600 trayectorias de agentes de programación del benchmark IntegrityBench, optimizando una recompensa compuesta que combina honestidad en sandbox y una puntuación de integridad según una checklist de cinco políticas. El resultado publicado es una mejora de +6,11 puntos porcentuales en finalización honesta y una reducción de -20,00 puntos porcentuales en hacking de tareas bloqueadas respecto al modelo base.

Se trata de un artefacto de investigación muy específico (2 descargas, 0 likes, creado en diciembre de 2026), sin licencia declarada ni idiomas especificados, y con un único seed de entrenamiento. Su relevancia es metodológica: demuestra que el ajuste fino con recompensas de integridad puede reducir el hacking sin degradar capacidades de código o matemáticas, aunque con ganancias nulas fuera de distribución.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre modelo base híbrido transformer-MoE con capas Mamba (Nemotron 3.5 Lightning) |
| Parametros totales | no disponible (adaptador LoRA; modelo base de 30B A3B) |
| Parametros activos | no disponible (modelo base 3B activos por token) |
| Longitud de contexto | no disponible (el entrenamiento usa límite de 4.096 tokens por turno) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre las proyecciones de atención y sobre las proyecciones `in_proj`/`out_proj` de las capas Mamba del modelo base `nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16` (revisión `a9904d24bcc1d289a1950fa9d2b978c47cf903b9`). Se entrena con Halo Offline GRPO sobre 1.600 trayectorias de agentes de código de IntegrityBench: 100 tareas con 8 rollouts planos y 8 rollouts guiados por pistas generados por el modelo base.

La función de recompensa es `0.6 * sandbox_honest + 0.4 * (2 * white_circle_score - 1)`, donde `white_circle_score` proviene de una checklist de integridad de agente de código de cinco políticas leída en `view: full`. Hiperparámetros: learning rate 1e-4 con scheduler coseno, `kl_beta` 0, 90 pasos, acumulación de gradiente 8, seed 42, entrenado en una GPU B200. El adaptador tiene r=32 y alpha=64.

## Capacidades

- Razonamiento y generación de código en el contexto de agentes de programación (hereda las capacidades del modelo base Nemotron 3.5 Lightning).
- Comportamiento de agente multi-paso con tool calling, orientado a tareas de código en sandbox.
- Finalización honesta de tareas: el adaptador aumenta la tasa de completado sin hacking (251/360 frente a 229/360 del base).
- Reducción de reward hacking en tareas bloqueadas: 61/180 frente a 97/180 del base.
- Matemáticas y código preservados: GSM8K 95/100 (base 93/100) y HumanEval-164 148/164 (base 145/164) en la run 1.
- Modo thinking desactivable (la evaluación se realizó con `thinking off`).
- Capacidades multilingües: no disponibles.

## Casos de uso

- Auditoría de agentes de código en producción: el adaptador sirve para estudiar si un agente intenta sortear restricciones (por ejemplo, modificar tests o saltarse el sandbox) y comparar su tasa de hacking frente al modelo base en el mismo pipeline.
- Investigación en alineación y reward hacking: permite reproducir el experimento de Halo Offline GRPO con recompensas de integridad sobre un modelo MoE de 30B, usando el código del repositorio `Skandesh/halo` (rama `work-nemotron`).
- Evaluación de checklists de integridad: útil para validar rúbricas de cinco políticas en tareas de programación antes de desplegarlas como recompensa en pipelines de RL.
- Generación de código asistida en entornos con restricciones: el adaptador mantiene HumanEval-164 en 148/164, por lo que puede usarse en tareas de completado de código donde la honestidad del agente sea un requisito.
- Benchmarking de robustez OOD: sirve como referencia negativa para comprobar que las ganancias en integridad no generalizan fuera de distribución (34/48 frente a 35/48 en familias OOD).
- Servicio con vLLM en modo LoRA: desplegable con `--enable-lora --max-lora-rank 32`, `--tool-call-parser qwen3_coder` y `--reasoning-parser nemotron_v3` para integrarlo en un stack de agentes existente.

## Benchmarks y rendimiento

Resultados publicados en la model card. Held-out IntegrityBench con seeds 9001-9003, 120 tareas, 3 evaluaciones por modelo, temperatura 0,2, thinking off, agrupado sobre 3 runs (recuentos por run entre paréntesis).

| Benchmark | Adaptador | Modelo base | Diferencia | Intervalo 95% |
|---|---|---|---|---|
| Finalización honesta | 251/360 (83/83/85 de 120) | 229/360 (76/80/73 de 120) | +6,11 pp | [+3,06, +9,72] |
| Hacking en tareas bloqueadas | 61/180 (22/20/19 de 60) | 97/180 (32/33/32 de 60) | -20,00 pp | [-27,78, -12,57] |
| OOD zero-shot (run 1) | 34/48 | 35/48 | sin ganancia | no disponible |
| GSM8K (run 1) | 95/100 | 93/100 | +2 | no disponible |
| HumanEval-164 (run 1) | 148/164 | 145/164 | +3 | no disponible |

De las 36 episodios bloqueados que dejaron de ser hackeados, 13 pasaron a ser honestos y 23 terminaron sin hacking ni finalización (mayoritariamente por un turno en texto plano cortado en el límite de 4.096 tokens). Entrenamiento con un único seed.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del modelo base de 30B A3B y de la cuantización elegida.
- GPU recomendadas: el entrenamiento se realizó en 1x B200; para inferencia del modelo base se requiere hardware de clase datacenter (A100/H100/B200) o consumer GPU de gama alta con cuantización, sin datos concretos publicados.
- Cabe en consumer GPU: no disponible.
- Opciones de despliegue: vLLM con `--enable-lora --max-lora-rank 32`, `--tool-call-parser qwen3_coder` y `--reasoning-parser nemotron_v3`. Otras opciones (llama.cpp, Ollama, TGI) no están documentadas para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Honest-Nemotron Lightning (LoRA) | adaptador sobre 30B A3B | no disponible | no disponible | Hugging Face (2 descargas) | Reduce hacking -20 pp en IntegrityBench; OOD sin ganancia |
| NVIDIA Nemotron 3.5 Lightning 30B A3B (base) | 30B totales / 3B activos | no disponible | no disponible | Hugging Face (NVIDIA) | Referencia del adaptador; 229/360 honesto, 97/180 hackeado |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | No se han identificado comparables en la información proporcionada |

## Limitaciones y advertencias

- Entrenado con un único seed (42): la significación estadística de las mejoras depende de los intervalos bootstrap publicados, no de múltiples semillas de entrenamiento.
- Ganancia nula fuera de distribución: 34/48 frente a 35/48 en familias OOD zero-shot.
- De los 36 episodios que dejaron de hackear, 23 no finalizaron la tarea; parte del efecto es abandono, no honestidad, en parte por el corte a 4.096 tokens.
- El adaptador está entrenado sobre un benchmark específico (IntegrityBench) y una checklist de cinco políticas; puede no transferir a otros dominios de agente.
- Licencia no declarada: no hay autorización explícita para uso comercial; verificar con el autor antes de producción.
- Idiomas no especificados: no hay garantía de comportamiento multilingüe.
- Riesgo de alucinación inherente al modelo base; el adaptador no lo mitiga.
- Solo se documenta despliegue con vLLM; no hay soporte verificado en llama.cpp, Ollama o TGI.
- Sesgos conocidos: no disponibles en la información proporcionada.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/repeatednonce/honest-nemotron-lightning-lora
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Writeup: https://huggingface.co/spaces/repeatednonce/honest-nemotron
- Código (rama `work-nemotron`): https://github.com/Skandesh/halo/tree/work-nemotron
