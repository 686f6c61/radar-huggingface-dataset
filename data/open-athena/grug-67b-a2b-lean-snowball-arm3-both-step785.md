# open-athena/Grug-67B-A2B-Lean-Snowball-Arm3-Both-step785

## Resumen

Grug-67B-A2B-Lean-Snowball-Arm3-Both-step785 es un checkpoint de investigación de tipo MoE (67.078.882.816 parámetros totales, nomenclatura A2B) desarrollado por open-athena, especializado en demostración automática de teoremas en Lean 4. Se trata de un fine-tuning SFT del modelo base open-athena/Grug-67B-A2B-Datakit-SFT-262K-2026.09.21, entrenado dentro del experimento "Lean on Snowball" documentado en el repositorio marin-community/marin-logbooks.

El checkpoint corresponde al brazo 3 del experimento, que combina en un único SFT trazas agénticas multi-turno de Goedel-Prover-V3 con demostraciones completas verificadas de Nemotron. El entrenamiento utilizó 94.064 filas y 1.526,6 millones de tokens por época, con una ventana de contexto de 262.144 tokens, sobre 16 nodos de 8× H100.

Su relevancia radica en que muestra ganancias sustanciales frente al modelo base en benchmarks de Lean 4 (miniF2F y ProofNet-Verified), tanto en modo de respuesta única como en modo interactivo con compilador. El autor lo publica explícitamente como artefacto de investigación sin evaluar de forma exhaustiva, por lo que debe tratarse con cautela en entornos de producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Grug MoE (transformer con mezcla de expertos) |
| Parámetros totales | 67.078.882.816 |
| Parámetros activos | no disponible (la nomenclatura A2B sugiere ~2B activos, dato no confirmado en la model card) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantización | no disponible (checkpoint exportado en bf16) |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW 1.1 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Grug MoE, una variante de transformer con mezcla de expertos, con 67.078.882.816 parámetros totales y una ventana de contexto de 262.144 tokens. El checkpoint se exportó en bf16 tras 786 pasos de optimizador (índice 0, step-785), correspondientes a 7,26 épocas sobre un dataset de 94.064 filas y 1.526,6 millones de tokens por época (6.932 secuencias empaquetadas de 262k). En total se entrenaron aproximadamente 7,28 mil millones de tokens supervisados de asistente.

La receta de SFT (fase 2b) usó seq_len=262.144, batch_size=64, per_device_parallelism=2, z_loss=1e-4 y token_weighted_accumulation=False, con el optimizador GrugMoeAdamHConfig (lr=3e-4, adam_lr=3e-4, beta1=0.9, beta2=0.95, weight_decay=0, grad_clip=1.0, warmup=0.03, decaimiento coseno hasta 0.1) sobre 16 nodos de 8× H100. La mezcla de datos combina 7.422 trayectorias multi-turno interactivas con compilador de PrincetonPLI/Goedel-Prover-V3-train y 86.642 filas de demostraciones completas Lean 4 verificadas de Nemotron (#11648), tras excluir solapamientos con los enunciados de evaluación de miniF2F, ProofNet-Verified, PutnamBench e IMO-LeanProofBench. No se menciona RLHF ni DPO en la información disponible.

## Capacidades

- Generación de demostraciones formales en Lean 4, tanto en modo de respuesta única (one-reply) como en modo interactivo con compilador (compiler-interactive).
- Razonamiento multi-turno con herramientas de compilación: el modelo está entrenado con trazas agénticas que alternan propuestas de prueba y retroalimentación del compilador Lean.
- Demostración de teoremas matemáticos de nivel competitivo y de investigación, evaluado en miniF2F, ProofNet-Verified, PutnamBench e IMO-LeanProofBench.
- Modo conversacional (etiqueta conversational en los metadatos del Hub).
- Soporte de tool calling / function calling: no disponible de forma explícita en la información; el formato agéntico de Goedel-Prover-V3 implica interacción estructurada con el compilador, pero no se documenta una API de herramientas genérica.
- Capacidades multilingües: no disponible.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Demostración automática de teoremas en Lean 4 en modo one-reply: el modelo genera una prueba completa a partir de un enunciado formal, con un 35,81% de pass@1 y un 57,79% de pass@8 en miniF2F, lo que lo hace adecuado para pipelines de verificación masiva de lemas.
- Asistencia agéntica con compilador: integrado en un bucle tipo mini-swe-agent con Lean v4.34.1 y Mathlib, el modelo alcanza un 62,91% de pass@1 y un 82,38% de pass@8 en miniF2F-compiler, útil para entornos donde el compilador puede corregir errores iterativamente.
- Formalización de matemáticas de investigación: con un 31,65% de pass@1 en ProofNet-Verified-compiler (frente al 1,30% del base), puede emplearse como primer borrador de formalizaciones en proyectos de verificación formal.
- Generación de datos sintéticos de entrenamiento: las trayectorias de prueba generadas y verificadas por el compilador pueden filtrarse y reutilizarse para ampliar datasets de SFT en Lean 4.
- Investigación en entrenamiento de modelos para razonamiento formal: el checkpoint documenta una ablación concreta (combinación de datos agénticos y whole-proof) reproducible a partir de la receta publicada, útil para estudiar el efecto de la mezcla de datos.
- Evaluación comparativa de estrategias de decodificación: la diferencia entre pass@1 y pass@8 (por ejemplo, 35,81% frente a 57,79% en miniF2F) permite estudiar el impacto de muestreo múltiple y selección de pruebas en entornos de verificación formal.
- Integración en asistentes de edición de Lean: el modelo puede sugerir tácticas o pruebas completas dentro de un IDE, aprovechando su contexto de 262.144 tokens para manejar ficheros grandes con muchos lemas previos.

## Benchmarks y rendimiento

Evaluación con el grader fijo de Lean v4.34.1 (#12511), avg8 y max_tokens=32.768 por turno:

| Modo | Benchmark | avg8 pass@1 (IC 95%) | pass@8 (IC 95%) | Base avg8 / pass@8 |
|---|---|---|---|---|
| Part A: One-Reply | miniF2F (n=244) | 35,81% [30,99%, 40,68%] | 57,79% (141/244) | 20,85% / 41,80% |
| Part A: One-Reply | ProofNet-Verified (n=365) | 4,83% [3,25%, 6,51%] | 12,05% (44/365) | 1,58% / 5,75% |
| Part B: Compiler-Interactive | miniF2F-compiler (n=244) | 62,91% [58,15%, 67,78%] | 82,38% (201/244) | 13,82% / 29,51% |
| Part B: Compiler-Interactive | ProofNet-Verified-compiler (n=365) | 31,65% [27,98%, 35,76%] | 52,60% (192/365) | 1,30% / 4,38% |

Caveat del autor: la parte B usa mini-swe-agent con Lean v4.34.1 y Mathlib en todos los modelos; dado que ese formato de herramientas coincide con las trazas de entrenamiento de Goedel, se reporta también la parte A (one-reply) como comprobación independiente del formato.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 134 GB solo para pesos (el repositorio ocupa 134,2 GB), más memoria para KV cache; con contexto de 262.144 tokens la KV cache es significativa y requiere GPUs de gran memoria o paralelismo tensorial.
- GPU recomendadas: nodos con 8× H100 (el entrenamiento usó 16 nodos de 8× H100); para inferencia en bf16 se necesita al menos un nodo multi-GPU con H100 o A100 de 80 GB.
- Cabe en GPU de consumo: no en bf16. Con cuantización agresiva a 4 bits los pesos rondarían los 34 GB, lo que seguiría excediendo GPUs de consumo típicas (24 GB); no se han publicado cuantizaciones oficiales.
- Opciones de despliegue: transformers (librería declarada en el Hub); no se documentan soportes específicos para vLLM, llama.cpp, Ollama o TGI, y la arquitectura grug_moe personalizada puede requerir código del repositorio del autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han publicado en la información disponible comparativas con modelos de terceros; la única referencia es el modelo base del que deriva:

| Modelo | Parámetros | Contexto | miniF2F-compiler pass@1 | ProofNet-Verified-compiler pass@1 | Licencia |
|---|---|---|---|---|---|
| Grug-67B-A2B-Lean-Snowball-Arm3-Both-step785 | 67.078.882.816 | 262.144 | 62,91% | 31,65% | OpenMDW 1.1 |
| Grug-67B-A2B-Datakit-SFT-262K-2026.09.21 (base) | no disponible | 262.144 (según nombre) | 13,82% | 1,30% | no disponible |

No se dispone de datos de otros modelos de demostración de teoremas (por ejemplo, Goedel-Prover-V3 o Nemotron) más allá de su uso como fuentes de datos de entrenamiento.

## Limitaciones y advertencias

- Artefacto de investigación: el autor advierte explícitamente de que el modelo no ha sido probado ni evaluado exhaustivamente y no es necesariamente seguro; su uso en producción es bajo responsabilidad del usuario.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: relevante en generación de pruebas; las métricas one-reply (4,83% en ProofNet-Verified) muestran que muchas demostraciones generadas no compilan o no son válidas, por lo que se requiere verificación con el compilador.
- Limitaciones de contexto o idioma: no se documentan idiomas soportados; el entrenamiento está centrado en Lean 4 y matemáticas formales, por lo que el rendimiento fuera de ese dominio no está caracterizado.
- Restricciones de licencia: OpenMDW 1.1; deben revisarse los términos del modelo base y de los datasets de origen (Goedel-Prover-V3-train y datos Nemotron) antes de uso comercial.
- Caveat de evaluación: los resultados de la parte B dependen del formato de herramientas de mini-swe-agent, que coincide con las trazas de entrenamiento; la parte A (one-reply) es la medida independiente del formato.
- Riesgo de contaminación: el autor indica que se excluyeron solapamientos con los enunciados de evaluación, pero no se detalla la metodología completa.
- Despliegue: la arquitectura grug_moe no es estándar en transformers y puede requerir código específico; no hay cuantizaciones publicadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/open-athena/Grug-67B-A2B-Lean-Snowball-Arm3-Both-step785
- Modelo base: https://huggingface.co/open-athena/Grug-67B-A2B-Datakit-SFT-262K-2026.09.21
- Logbook del experimento Lean on Snowball: https://github.com/marin-community/marin-logbooks/issues/152
- Dataset de trazas: PrincetonPLI/Goedel-Prover-V3-train (referenciado en la model card; sin URL directa en la información disponible)
- Licencia OpenMDW 1.1: fichero LICENSE en el repositorio del modelo
