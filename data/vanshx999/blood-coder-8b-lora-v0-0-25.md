# Vanshx999/blood-coder-8b-lora-v0.0.25

## Resumen
`blood-coder-8b-lora-v0.0.25` es un adaptador LoRA de PEFT (r=32, 87M parámetros entrenables) publicado por el usuario Vanshx999 que especializa el modelo base `unsloth/Qwen3-8B-unsloth-bnb-4bit` en la generación de código del lenguaje Blood en su versión 0.0.25, un lenguaje de sistemas pre-alfa desarrollado en el repositorio `anomalyco/blood`. El objetivo es resolver un problema muy concreto: el modelo base apenas produce código Blood válido de forma cero-shot (2/45 tareas), mientras que el adaptador necesita aprender una sintaxis, un sistema de efectos (`needs`/`fails`), convenciones de préstamos y closures y una biblioteca estándar específicos que no aparecen en el corpus de preentrenamiento.

El entrenamiento combina SFT durante 3 épocas sobre 2.440 ejemplos ChatML (incluidos 75 pares de reparación verificados por compilador) con una fase GRPO/RLVR de 120 pasos y 6 rollouts por paso, usando el propio compilador de Blood (`blood --json check` y `blood test --json`) como verificador de recompensa. Sobre 45 tareas no vistas (25 core y 20 de algoritmos y sistemas complejos), el adaptador alcanza un 75,6 % de PASS en Pass@1 y un 82,2 % en Pass@2 con autoreparación.

Es relevante ahora porque documenta un flujo completo de posentrenamiento con RL verificada por compilador sobre un modelo de 8B cuantizado en 4 bits, replicable con herramientas abiertas (Unsloth, Qwen3, PEFT) y con una licencia permisiva Apache 2.0, aunque su alcance práctico está limitado a una versión concreta y pre-alfa de un lenguaje nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen3-8B; transformer decoder-only con adaptadores en todas las proyecciones lineales (r=32, alpha=32) |
| Parametros totales | 87M parámetros entrenables en el adaptador; tamaño del modelo base no disponible en la información proporcionada |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | El modelo base se entrenó y distribuye en 4-bit QLoRA (bnb-4bit); el adaptador se publica en safetensors; no se indican cuantizaciones GGUF u otras |
| Idiomas soportados | Inglés (etiqueta `en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | PEFT safetensors (adaptador LoRA sobre `unsloth/Qwen3-8B-unsloth-bnb-4bit`); tamaño del repo 0,4 GB |

## Arquitectura y entrenamiento
El adaptador se aplica sobre Qwen3-8B en su variante cuantizada de Unsloth, con rango r=32, alpha=32 y adaptadores en todas las proyecciones lineales. El entrenamiento tiene dos fases: primero SFT durante 3 épocas sobre 2.440 ejemplos en formato ChatML (140 de validación), que incluyen 75 pares de código roto → diagnóstico → código corregido verificados por el compilador; después una fase GRPO (RL con verificación, RLVR) de 120 pasos con 6 rollouts por paso sobre 70 tareas de RL verificadas con el compilador Blood 0.0.25 en vivo (`blood --json check` y `blood test --json`), con un juez en vivo que registró un 90,9 % de acierto en `check` y un 82,7 % en PASS sobre más de 2.088 rollouts.

La procedencia del compilador es `blood 0.0.25 (store vintage #e480e909)` del repositorio `anomalyco/blood` (commit `70fc7029`). El dataset y el conjunto de evaluación están publicados en el hub como `Vanshx999/blood-v0.0.25-sft-rl-eval`. El prompting recomendado por el autor exige un `system prompt` explícito que describe las reglas sintácticas de Blood (declaración `namespace` sin llaves, efectos `needs` y errores `fails` tras `-> ReturnType`, convenciones de `borrow`/`mut`/`move`, interpolación de cadenas `"$x"`, closures `{ x => ... }`, conversiones `.to_u8()`/`.to_u64()`, y la prohibición de `let mut`, `as`, lifetimes de Rust, `u64::MAX`, `Option.Some` o punto y coma finales) y desactiva el modo de razonamiento (`enable_thinking=False`).

## Capacidades
- Generación de código en Blood v0.0.25: funciones, tipos, gestión de errores con `fails`, efectos con `needs` y convenciones de ownership (`borrow`, `mut`, `move`).
- Resolución de tareas algorítmicas y de sistemas dentro de un único archivo: `gcd`, `fib`, `is_prime`, `binary_search`, `merge_sorted`, `reverse_vec`, `second_largest`, `two_sum`, `is_palindrome`, `balanced_parens`, `rle_encode`, `parse_kv`, máquina de estados, evaluador RPN de pila, libros contables y pipelines con `MemFs`/`Env.Test`/`Stdio.Capture`.
- Autoreparación entre pasos (Pass@2): el propio bucle de evaluación reintenta a partir del error de `blood check` y `blood test`.
- Diálogo multiturno en formato ChatML (la model card indica `apply_chat_template` con `add_generation_prompt=True`).
- Capacidad de seguir instrucciones de estilo estrictas de sintaxis mediante `system prompt`.
- No se documentan capacidades de tool calling, agentes, visión, audio, matemáticas generales ni multilingüismo más allá del inglés.

## Casos de uso
- Asistente de código Blood en el IDE: integrar el adaptador en un plugin que complete funciones y módulos de Blood v0.0.25 usando el `system prompt` del autor; es adecuado porque ha visto 2.440 ejemplos de sintaxis y está alineado con la salida del compilador.
- Migración automática de pseudocódigo o código de otro lenguaje al dialecto Blood: cada archivo generado se valida con `blood --json check` y, si falla, se reintenta con el diagnóstico, lo que aprovecha la tasa de autoreparación del 82,2 % en Pass@2.
- Generación de tests unitarios y casos de prueba Blood: el modelo ha sido entrenado con ejemplos que incluyen `Needs`/`fails` explícitos, lo que encaja con el estilo de pruebas de la stdlib.
- Generación verificada en un pipeline de CI: el adaptador se puede servir en un runner que ejecute `blood check` y `blood test` como paso obligatorio antes de aceptar un parche, reduciendo el 75,6 % de aciertos a una tasa de integración viable.
- Creación de material docente o documentación de Blood v0.0.25: el modelo produce fragmentos breves y verificables, útiles como borradores de ejemplo que el mantenedor revisa.
- Replicación de la metodología de RLVR con compilador: sirve como plantilla reproducible para otros lenguajes con compilador propio, ya que los scripts, el dataset y las tareas de evaluación están publicados (GitHub + hub).
- Evaluación interna de modelos base frente a un dominio especializado: el conjunto `blood-v0.0.25-sft-rl-eval` ofrece 25 tareas core y 20 complejas no vistas, con resultados base de referencia para comparar.

## Benchmarks y rendimiento

Comparativa del autor sobre 45 tareas no vistas (25 core + 20 hard), sin solapamiento declarado entre entrenamiento, RL y evaluación:

| Modelo | Documentación | Core (25) PASS | Hard (20) PASS | Total (45) PASS | `check` (45) |
|---|---:|---:|---:|---:|---:|
| Base Qwen3-8B (0-shot) | Ninguna | 2/25 (8,0 %) | 0/20 (0,0 %) | 2/45 (4,4 %) | 2/45 (4,4 %) |
| Claude Sonnet 5.6 (0-shot) | Ninguna | 12/25 (48,0 %) | 5/20 (25,0 %) | 17/45 (37,8 %) | 18/45 (40,0 %) |
| DeepSeek v4.1 Flash (0-shot) | Ninguna | 17/25 (68,0 %) | 9/20 (45,0 %) | 26/45 (57,8 %) | 26/45 (57,8 %) |
| blood-coder-8b (Pass@1) | Ninguna | 21/25 (84,0 %) | 13/20 (65,0 %) | 34/45 (75,6 %) | 38/45 (84,4 %) |
| blood-coder-8b (Pass@2) | Ninguna | 23/25 (92,0 %) | 14/20 (70,0 %) | 37/45 (82,2 %) | 43/45 (95,6 %) |
| DeepSeek v4.1 Flash + SKILL.md | +18 KB | 23/25 (92,0 %) | 16/20 (80,0 %) | 39/45 (86,7 %) | 40/45 (88,9 %) |
| Claude Sonnet 5.6 + SKILL.md | +18 KB | 24/25 (96,0 %) | 16/20 (80,0 %) | 40/45 (88,9 %) | 42/45 (93,3 %) |

Progresión del entrenamiento en el conjunto core:

| Ejecución | `blood --json check` | `blood test` PASS |
|---|---:|---:|
| Base Qwen3-8B (zero-shot) | 2/25 (8,0 %) | 2/25 (8,0 %) |
| v1 SFT (48 pasos) | 4/25 (16,0 %) | 3/25 (12,0 %) |
| v3 GRPO solo (Pass@2) | 6/25 (24,0 %) | 5/25 (20,0 %) |
| v2 SFT (41 pasos, ~0,9 ép.) | 11/25 (44,0 %) | 10/25 (40,0 %) |
| v4 SFT + GRPO (Pass@2) | 16/25 (64,0 %) | 14/25 (56,0 %) |
| v5 SFT (3 épocas) | 21/25 (84,0 %) | 19/25 (76,0 %) |
| v5 SFT + GRPO (Pass@1) | 22/25 (88,0 %) | 21/25 (84,0 %) |
| v5 SFT + GRPO (Pass@2) | 25/25 (100,0 %) | 23/25 (92,0 %) |

Conjunto hard de 20 tareas no vistas:

| Modelo | `blood --json check` | `blood test` PASS |
|---|---:|---:|
| Base Qwen3-8B (zero-shot) | 0/20 (0,0 %) | 0/20 (0,0 %) |
| v5 SFT + GRPO (Pass@1) | 16/20 (80,0 %) | 13/20 (65,0 %) |
| v5 SFT + GRPO (Pass@2) | 18/20 (90,0 %) | 14/20 (70,0 %) |

No hay resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM estimada para el adaptador: 87M parámetros entrenables, tamaño de repo 0,4 GB; el adaptador en bf16 ocupa menos de 1 GB, pero debe cargarse sobre el modelo base de 8B.
- Variante 4-bit: el modelo base `unsloth/Qwen3-8B-unsloth-bnb-4bit` cabe en GPUs de consumo de 16-24 GB (RTX 4080, RTX 4090, RTX 3090) con `device_map="auto"` y `torch_dtype=torch.bfloat16`; con cuantización 8-bit o fp16 la estimación orientativa es de 16-17 GB en bf16, no disponible como medición del autor.
- GPUs workstation y datacenter: A100 40/80 GB, H100 o L40S sobran para inferencia; no se publican latencias ni throughput medidos.
- Opciones de despliegue: el autor documenta `transformers` + `peft` con `PeftModel.from_pretrained` y `device_map="auto"`; no se mencionan vLLM, TGI, llama.cpp ni Ollama, y al tratarse de un adaptador PEFT con soporte limitado en esos servidores, la vía recomendada es la del ejemplo de la model card.
- El modo de generación del ejemplo usa `do_sample=False` y `max_new_tokens=256`, sin datos de latencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Resultado Blood (45 tareas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| blood-coder-8b (Pass@2) | 8B base + 87M LoRA | no disponible | 37/45 (82,2 %) PASS / 43/45 (95,6 %) check | Apache 2.0 | Hub + GitHub |
| Base Qwen3-8B (0-shot) | 8B | no disponible | 2/45 (4,4 %) PASS | Apache 2.0 | Hub (Qwen / Unsloth) |
| Claude Sonnet 5.6 (0-shot) | no disponible | no disponible | 17/45 (37,8 %) PASS | Propietaria | API |
| DeepSeek v4.1 Flash (0-shot) | no disponible | no disponible | 26/45 (57,8 %) PASS | Propietaria | API |
| Claude Sonnet 5.6 + SKILL.md | no disponible | no disponible | 40/45 (88,9 %) PASS | Propietaria | API |

Los datos de modelos propietarios corresponden únicamente a la evaluación del autor en el conjunto Blood; no se dispone de comparativas en benchmarks generales (HumanEval, MMLU) para este adaptador.

## Limitaciones y advertencias
- El adaptador está acoplado a pre-alfa `blood 0.0.25`; la sintaxis y la stdlib de Blood están en evolución constante, por lo que el modelo puede degradarse con actualizaciones del compilador.
- La evaluación se limita a tareas de un único archivo; no cubre aplicaciones multifichero ni proyectos con `pkg/http` o `pkg/sql`.
- Se han observado fallos residuales en el braceado de la interpolación de cadenas (la model card se corta en la enumeración de modos de fallo).
- Riesgo de alucinación de APIs inexistentes en la stdlib de Blood; se recomienda siempre validar con `blood --json check` y `blood test`.
- El modelo solo está declarado para inglés; no hay soporte multilingüe documentado.
- El adaptador requiere el `system prompt` específico del autor para obtener buenos resultados; sin él, el comportamiento no está documentado.
- Reputación muy baja en el hub (0 descargas, 0 likes en el momento de la consulta) y proyecto mantenido por un único autor; sin soporte corporativo ni garantía de actualizaciones.
- Licencia Apache 2.0 permite uso comercial, pero dicha licencia cubre el adaptador y no altera la del modelo base subyacente.
- Existen casos sin resultados estándar (MMLU, HumanEval); las cifras publicadas son las del propio autor y no han sido replicadas de forma independiente.

## Enlaces
- Hugging Face (modelo): https://huggingface.co/Vanshx999/blood-coder-8b-lora-v0.0.25
- Dataset y suite de evaluación: https://huggingface.co/datasets/Vanshx999/blood-v0.0.25-sft-rl-eval
- GitHub del proyecto (código, harness de evaluación, notebooks Colab): https://github.com/vanshx999/blood-coder-8b
- Repositorio del lenguaje Blood: https://github.com/anomalyco/blood
- Modelo base en Hugging Face: https://huggingface.co/unsloth/Qwen3-8B-unsloth-bnb-4bit
