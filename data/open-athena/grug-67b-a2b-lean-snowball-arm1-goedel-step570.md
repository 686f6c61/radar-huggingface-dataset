# open-athena/Grug-67B-A2B-Lean-Snowball-Arm1-Goedel-step570

## Resumen

Grug-67B-A2B-Lean-Snowball-Arm1-Goedel-step570 es un checkpoint de investigación publicado por open-athena, un fine-tuning de tipo SFT del modelo base Grug-67B-A2B-Datakit-SFT-262K-2026.09.21. El modelo está especializado en demostración automática de teoremas en Lean 4 mediante interacción con el compilador (compiler-interactive theorem proving). Su nombre indica una arquitectura MoE de 67B de parámetros totales con aproximadamente 2B activos (A2B), aunque la model card no detalla explícitamente la arquitectura interna.

El checkpoint corresponde al brazo 1 ("Goedel-only") del experimento "Lean on Snowball", entrenado sobre 7.422 trayectorias multi-turno de PrincetonPLI/Goedel-Prover-V3-train (920,8M tokens totales, 501,93M tokens supervisados del asistente, 5.031 secuencias empaquetadas de 262k). Se entrenó durante 571 pasos de optimizador con una receta de SFT en bf16 sobre 16 nodos H100x8, con seq_len de 262.144 y batch_size de 64.

Es relevante porque muestra un salto sustancial en demostración de teoremas en modo interactivo con compilador: 48,77% pass@1 en miniF2F-compiler frente al 13,82% del modelo base, y 21,96% en ProofNet-Verified-compiler frente al 1,30% del base. El autor lo etiqueta explícitamente como artefacto de investigación no evaluado en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (tag `grug_moe`; detalles internos no disponibles) |
| Parametros totales | 67.078.882.816 (~67B) |
| Parametros activos | ~2B (inferido de la nomenclatura A2B; no confirmado en la model card) |
| Longitud de contexto | 262.144 tokens (seq_len de entrenamiento) |
| Tipos de cuantizacion | no disponible (checkpoint exportado en bf16) |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW 1.1 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning SFT del base Grug-67B-A2B-Datakit-SFT-262K-2026.09.21, con arquitectura MoE según el tag `grug_moe` y nomenclatura A2B (67B totales, ~2B activos). La model card no proporciona detalles sobre número de capas, dimensión de atención, mecanismo de enrutamiento ni innovaciones de atención; solo indica que se usa `GrugMoeAdamHConfig` como configuración del optimizador.

El entrenamiento es la fase 2b de la receta SFT: pesos bf16, `seq_len=262.144`, `batch_size=64`, `per_device_parallelism=2`, `z_loss=1e-4`, `token_weighted_accumulation=False`, Adam con lr=3e-4, beta1=0.9, beta2=0.95, weight decay 0, grad_clip=1.0, warmup 0.03 y decaimiento coseno hasta 0.1. Se ejecutaron 571 pasos de optimizador (7,26 pasadas sobre el dataset) en 16 nodos H100x8. Los datos son 7.422 filas auditadas de PrincetonPLI/Goedel-Prover-V3-train (trayectorias Lean 4 multi-turno con compilador interactivo), tras excluir 4 solapamientos con conjuntos de evaluación; 920,8M tokens totales, 501,93M tokens supervisados del asistente, empaquetados en 5.031 secuencias de 262k con 0 filas contaminadas y 0 duplicados exactos.

## Capacidades

- Generación de demostraciones formales en Lean 4, en modo de una sola respuesta (one-reply) y en modo interactivo con compilador (compiler-interactive).
- Razonamiento multi-turno con feedback del compilador Lean v4.34.1 y Mathlib (formato compatible con `mini-swe-agent`).
- Generación de texto conversacional (tag `conversational`).
- Capacidad de contexto largo: ventana de 262.144 tokens.
- No hay evidencia en la información disponible de soporte de tool calling genérico, visión, audio ni modo de razonamiento extendido más allá de las etiquetas think propias del formato de trazas.
- Idiomas: no disponible (el dominio es formal, independiente del idioma natural).

## Casos de uso

- Automatización de demostración de teoremas en Lean 4: el modelo puede generar pruebas completas y compilables para enunciados dados, con un pass@8 de 70,49% en miniF2F-compiler, lo que lo hace útil como generador de candidatos en pipelines de verificación formal.
- Asistente interactivo de pruebas en IDE: integrándolo en un agente que invoque el compilador Lean y reciba errores, el modelo puede iterar sobre las tácticas hasta cerrar el objetivo, aprovechando su entrenamiento en trazas multi-turno con feedback del compilador.
- Generación de candidatos para búsqueda tipo best-of-N: con pass@8 del 70,49% en miniF2F-compiler y 40,55% en ProofNet-Verified-compiler, sirve para muestrear múltiples pruebas y filtrar por compilación exitosa.
- Investigación en metodologías de SFT para dominios formales: el checkpoint documenta una receta reproducible (datos auditados, hiperparámetros, número de pasos) útil para estudiar el efecto del formato de trazas en la demostración automática.
- Evaluación comparativa de modelos de razonamiento formal: con métricas publicadas en dos benchmarks (miniF2F y ProofNet-Verified) y dos modos (one-reply y compiler-interactive), es un punto de referencia para comparar técnicas de entrenamiento.
- Prototipado de agentes de verificación matemática: el modelo puede combinarse con `mini-swe-agent` y Lean v4.34.1 para construir agentes que resuelvan problemas de matemáticas formales en entornos de investigación.
- Generación de datos sintéticos de demostraciones: al producir trazas multi-turno, puede usarse para ampliar datasets de entrenamiento de modelos más pequeños en Lean 4.

## Benchmarks y rendimiento

Evaluación con grader fijo Lean v4.34.1 (`#12511`), `avg8`, `max_tokens=32.768`, 0 fallos del grader.

| Modo | Benchmark | avg8 pass@1 (IC 95%) | pass@8 (IC 95%) | Base avg8 / pass@8 |
|---|---|---|---|---|
| Part A: One-Reply | miniF2F (n=244) | 21,57% [17,52%, 25,72%] | 38,93% (95/244) | 20,85% / 41,80% |
| Part A: One-Reply (límite 131k) | miniF2F (n=244) | 21,06% [17,11%, 25,20%] | 36,89% (90/244) | 18,08% / 36,89% |
| Part A: One-Reply | ProofNet-Verified (n=365) | 1,54% [0,68%, 2,60%] | 4,66% (17/365) | 1,58% / 5,75% |
| Part B: Compiler-Interactive | miniF2F-compiler (n=244) | 48,77% [43,95%, 53,89%] | 70,49% (172/244) | 13,82% / 29,51% |
| Part B: Compiler-Interactive | ProofNet-Verified-compiler (n=365) | 21,96% [18,84%, 25,55%] | 40,55% (148/365) | 1,30% / 4,38% |

Caveat del autor: Part B usa `mini-swe-agent` con Lean v4.34.1 + Mathlib en todos los modelos; como ese formato coincide con las trazas de entrenamiento del brazo 1, parte de la mejora en Part B puede deberse a familiaridad con el formato. Part A (one-reply) se reporta como comprobación independiente del formato.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Con 67B parámetros en bf16 serían ~134 GB de pesos; en cuantización de 8 bits ~67 GB; en 4 bits ~34 GB (estimaciones por tamaño, no publicadas por el autor).
- GPU recomendadas: el entrenamiento se realizó en 16 nodos H100x8, lo que indica que la inferencia en bf16 requiere hardware de clase H100/A100 de 80 GB en configuración multi-GPU o tensor parallelism.
- ¿Cabe en GPU de consumo? No en bf16. En cuantizaciones agresivas (4 bits) podría acercarse a GPUs de 48 GB (RTX A6000, RTX 6000 Ada) o, con descarga a CPU, a 24 GB con rendimiento muy reducido; no hay datos publicados de despliegue en consumer GPU.
- Opciones de despliegue: transformers (librería declarada) y endpoints compatibles (tag `endpoints_compatible`). No se mencionan vLLM, llama.cpp, Ollama ni TGI; la arquitectura MoE personalizada (`grug_moe`) puede requerir código específico.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | miniF2F-compiler pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Grug-67B-A2B-Lean-Snowball-Arm1-Goedel-step570 | 67B totales (~2B activos, inferido) | 262k | 48,77% | OpenMDW 1.1 | Hugging Face |
| Grug-67B-A2B-Datakit-SFT-262K-2026.09.21 (base) | 67B totales | 262k | 13,82% | no disponible | Hugging Face |
| Goedel-Prover-V3 (datos de entrenamiento) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de otros comparables (DeepSeek-Prover, Kimina-Prover u otros) en la información proporcionada; la comparativa se limita al modelo base y a la fuente de datos.

## Limitaciones y advertencias

- El autor lo declara explícitamente artefacto de investigación: no ha sido probado ni evaluado adecuadamente y no es necesariamente seguro para producción.
- Riesgo de alucinación en demostraciones: en modo one-reply, ProofNet-Verified pass@1 es solo 1,54%, lo que indica que fuera de miniF2F la fiabilidad es muy baja sin verificación del compilador.
- Dependencia del formato: la mejora en modo compiler-interactive puede estar parcialmente sesgada por la familiaridad con el formato de trazas de entrenamiento (reconocido por el autor).
- Contexto efectivo: con límite de 131k el rendimiento baja ligeramente (21,06% vs 21,57% pass@1 en miniF2F one-reply), lo que sugiere que el modelo no aprovecha plenamente ventanas muy largas.
- Idiomas y sesgos: no disponibles; el modelo no está evaluado en tareas de lenguaje natural general.
- Licencia OpenMDW 1.1: es necesario revisar sus términos para uso comercial; la model card no detalla restricciones específicas.
- Arquitectura MoE personalizada (`grug_moe`): la compatibilidad con herramientas estándar de inferencia no está garantizada.
- Datos de entrenamiento limitados (7.422 filas) y un único brazo experimental; no hay evidencia de generalización más allá de los benchmarks reportados.

## Enlaces

- Hugging Face: https://huggingface.co/open-athena/Grug-67B-A2B-Lean-Snowball-Arm1-Goedel-step570
- Modelo base: https://huggingface.co/open-athena/Grug-67B-A2B-Datakit-SFT-262K-2026.09.21
- Logbook del experimento: https://github.com/marin-community/marin-logbooks/issues/152
- Dataset de entrenamiento: PrincetonPLI/Goedel-Prover-V3-train (referenciado en la model card; sin URL directa proporcionada)
