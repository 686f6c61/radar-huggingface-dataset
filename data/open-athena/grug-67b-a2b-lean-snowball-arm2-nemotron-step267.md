# open-athena/Grug-67B-A2B-Lean-Snowball-Arm2-Nemotron-step267

## Resumen
Grug-67B-A2B-Lean-Snowball-Arm2-Nemotron-step267 es un checkpoint experimental de la familia Grug-67B-A2B, publicado por open-athena, resultado de un ajuste fino supervisado (SFT) sobre el modelo base open-athena/Grug-67B-A2B-Datakit-SFT-262K-2026.09.21. La especialidad del modelo es la demostración de teoremas en Lean 4 en formato de una sola respuesta (one-reply), entrenado con un conjunto de datos verificado procedente de Nemotron Lean 4.

El modelo tiene 67.078.882.816 parámetros totales y una arquitectura MoE denominada grug_moe (según las etiquetas del Hub), con un tamaño de repositorio de 134,2 GB en safetensors. Se entrenó con secuencias de 262.144 tokens durante 268 pasos de optimizador (7,26 pasadas sobre el dataset) en 16 nodos con 8 H100 cada uno. Es un artefacto de investigación: el autor advierte explícitamente de que no ha sido evaluado en profundidad ni probado en producción.

Su relevancia radica en que forma parte del experimento "Lean on Snowball" (marin-community/marin-logbooks#152) y publica resultados comparativos frente al modelo base en benchmarks de demostración formal (miniF2F y ProofNet-Verified), lo que permite evaluar el efecto del SFT específico en Lean 4 sobre un modelo de 67B.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | grug_moe (MoE, según etiquetas del Hub; detalles internos no disponibles) |
| Parámetros totales | 67.078.882.816 |
| Parámetros activos | no disponible (la nomenclatura A2B sugiere ~2B activos, dato no confirmado en la información disponible) |
| Longitud de contexto | 262.144 tokens (seq_len de entrenamiento) |
| Tipos de cuantización | no disponible (checkpoint exportado en bf16) |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento
El modelo pertenece a la arquitectura grug_moe, una variante MoE (mixture of experts) de la familia Grug-67B-A2B. No se dispone de detalles públicos sobre el número de expertos, la dimensión de las capas ni la estrategia de enrutamiento. El checkpoint se exportó en bf16 tras 268 pasos de optimizador (checkpoint indexado como step-267).

El entrenamiento consistió en una fase de SFT (Phase 2b) con seq_len=262.144, batch_size=64, per_device_parallelism=2, z_loss=1e-4 y token_weighted_accumulation=False. Se usó el optimizador GrugMoeAdamHConfig con lr=3e-4, adam_lr=3e-4, beta1=0.9, beta2=0.95, weight_decay=0, grad_clip=1.0, warmup=0.03 y decaimiento coseno hasta 0.1. El dataset fue Marin PR #11648: 86.642 filas de demostraciones Lean 4 verificadas en una sola respuesta (tras excluir 11 solapamientos con enunciados de evaluación), con 605,8M tokens totales y 501,94M tokens supervisados del asistente, empaquetados en 2.364 secuencias de 262k. Se realizaron 7,26 pasadas sobre los datos. El entrenamiento se ejecutó en 16 nodos de 8 GPU H100.

## Capacidades
- Demostración de teoremas en Lean 4 en formato de una sola respuesta (one-reply), especialidad principal del checkpoint.
- Generación de texto conversacional (etiqueta conversational en el Hub).
- Razonamiento formal y matemático orientado a pruebas verificables por el kernel de Lean v4.34.1.
- Capacidad de interacción con compilador (evaluada en modo Part B: Compiler-Interactive), aunque el entrenamiento se centró en una sola respuesta.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; la evaluación incluye un modo interactivo con compilador.
- Capacidades multilingües: no disponible (idiomas no declarados).
- Capacidades especiales: etiquetas think no mencionadas en la información disponible; sin visión ni audio declarados.

## Casos de uso
- Investigación en demostración automática de teoremas: el modelo puede generar pruebas Lean 4 de una sola respuesta para enunciados formales, evaluado en miniF2F y ProofNet-Verified, lo que lo hace adecuado como línea base experimental en proyectos de formalización matemática.
- Generación de pruebas para verificación con kernel Lean: integrable en pipelines que compilan la respuesta con Lean v4.34.1 y aceptan o rechazan la prueba, aprovechando el modo one-reply para reducir coste de interacción.
- Estudio comparativo de recetas SFT: al estar emparejado con el modelo base y con el brazo Arm 1 (matched on trained tokens), sirve para analizar el impacto de datos verificados de Nemotron Lean 4 frente a otras mezclas.
- Experimentos de escalado de contexto largo: con seq_len de 262.144 tokens, permite probar tareas que requieren contexto extenso, como formalizaciones con muchos lemas auxiliares en un único prompt.
- Evaluación de modelos MoE de 67B en dominios especializados: útil para investigadores que quieran medir el rendimiento de la arquitectura grug_moe en tareas de razonamiento formal frente a modelos densos.
- Base para ajustes posteriores en dominios matemáticos: el checkpoint puede servir como punto de partida para SFT adicional en otros lenguajes de prueba o dominios formalizables, dado que ya está especializado en Lean 4.

## Benchmarks y rendimiento
Evaluación con el grader fijo Lean v4.34.1 (#12511), avg8, max_tokens=32.768, 0 fallos de grader:

| Modo | Benchmark | avg8 pass@1 (IC 95%) | pass@8 (IC 95%) | Base avg8 / pass@8 |
|---|---|---|---|---|
| Part A: One-Reply | miniF2F (n=244) | 30,38% [26,02%, 35,04%] | 54,10% (132/244) | 20,85% / 41,80% |
| Part A: One-Reply | ProofNet-Verified (n=365) | 4,66% [3,08%, 6,37%] | 11,23% (41/365) | 1,58% / 5,75% |
| Part B: Compiler-Interactive | miniF2F-compiler (n=244) | 13,06% [10,19%, 16,29%] | 28,69% (70/244) | 13,82% / 29,51% |
| Part B: Compiler-Interactive | ProofNet-Verified-compiler (n=365) | 1,47% [0,82%, 2,23%] | 5,75% (21/365) | 1,30% / 4,38% |

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 67.078.882.816 parámetros en bf16, el peso completo ocupa aproximadamente 134 GB, por lo que la inferencia en bf16 requiere múltiples GPU (por ejemplo, 2× H100 80GB o 4× A100 80GB). En cuantización de 8 bits o 4 bits el requisito se reduce, pero no hay datos oficiales de cuantización publicados.
- GPU recomendadas: el entrenamiento se realizó en H100; para inferencia se recomiendan H100 o A100 de 80 GB en configuración multi-GPU.
- Cabe en consumer GPU: no en bf16 completo; no se dispone de versiones GGUF o cuantizadas oficiales que permitan confirmar viabilidad en RTX 4090 (24 GB) u otras consumer.
- Opciones de despliegue: transformers (librería declarada); endpoints_compatible según etiquetas del Hub. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Rendimiento Lean (miniF2F one-reply pass@1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Grug-67B-A2B-Lean-Snowball-Arm2-Nemotron-step267 | 67.078.882.816 | 262.144 | 30,38% avg8 | openmdw-1.1 | Hugging Face (95 descargas) |
| Grug-67B-A2B-Datakit-SFT-262K-2026.09.21 (base) | no disponible | 262.144 | 20,85% avg8 | openmdw-1.1 (según modelo base) | Hugging Face |
| Arm 1 (Lean on Snowball, matched on trained tokens) | no disponible | no disponible | no disponible en la información proporcionada | no disponible | no disponible |

No se dispone de datos de otros modelos comparables de la misma categoría (demostración formal en Lean 4) en la información proporcionada.

## Limitaciones y advertencias
- Artefacto de investigación: el autor declara explícitamente que el modelo no ha sido probado ni evaluado adecuadamente y que no es necesariamente seguro; uso en producción bajo responsabilidad del usuario.
- Riesgo de alucinación: las pruebas generadas deben verificarse siempre con el kernel de Lean; el pass@1 en ProofNet-Verified es bajo (4,66%), lo que indica alta tasa de fallo en enunciados complejos.
- Rendimiento modesto en modo interactivo con compilador: en Part B el modelo no supera al base en miniF2F-compiler (13,06% frente a 13,82%), por lo que el SFT one-reply no mejora la interacción multi-turno.
- Idiomas no declarados: no hay garantía de comportamiento multilingüe fuera del inglés o del lenguaje formal Lean.
- Licencia openmdw-1.1: deben revisarse las condiciones de uso comercial y atribución antes de desplegar; el autor remite a cumplir la legislación aplicable.
- Sin datos de cuantización ni de despliegue optimizado: la integración en producción requeriría trabajo adicional de conversión y validación.
- Tamaño de 134,2 GB en safetensors: requisitos de almacenamiento y memoria elevados; no apto para entornos con recursos limitados.

## Enlaces
- Hugging Face: https://huggingface.co/open-athena/Grug-67B-A2B-Lean-Snowball-Arm2-Nemotron-step267
- Modelo base: https://huggingface.co/open-athena/Grug-67B-A2B-Datakit-SFT-262K-2026.09.21
- Seguimiento del experimento (marin-logbooks #152): https://github.com/marin-community/marin-logbooks/issues/152
- Licencia OpenMDW 1.1: https://huggingface.co/open-athena/Grug-67B-A2B-Lean-Snowball-Arm2-Nemotron-step267/blob/main/LICENSE
