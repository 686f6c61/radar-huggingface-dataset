# Shockem/Qwen4-35b-A3B-Terse-Coder-NVFP4-Basalt

## Resumen

Qwen4-35B-A3B-Terse-Coder NVFP4 for Basalt es un ajuste fino (fine-tune) especializado en generacion de codigo y eficiencia de razonamiento sobre el modelo base `Qwen/Qwen4-35B-A3B`, publicado por el usuario Shockem. Su objetivo es mejorar la precision y fiabilidad en tareas de codigo manteniendo cadenas de razonamiento concisas ("terse"), reduciendo espirales de sobrepensamiento sin degradar el seguimiento de instrucciones, el tool calling ni la salida estructurada. La version destacada es la v18, resultado de rondas iterativas de RLVR (reinforcement learning with verifiable rewards) con ejecucion verificada de tareas Python.

El modelo se distribuye como un pack independiente en formato NVFP4 `.basalt` (32.040 GiB) para el runtime Basalt, junto con un adaptador PEFT LoRA de 62 MiB disponible en un repositorio separado para inferencia en tiempo de ejecucion sin ruido de cuantizacion. La arquitectura subyacente es la del modelo base Qwen4-35B-A3B, presumiblemente un transformer con mezcla de expertos (MoE) por la nomenclatura A3B (aproximadamente 35.000 millones de parametros totales y 3.000 millones activos), con capacidades de vision, capa MTP y un drafter especulativo DFlash2 integrados en el pack.

Es relevante ahora porque propone un flujo de entrenamiento con RLVR sobre tareas de ejecucion verificada (EvalPlus, MBPP, CodeContests, KodCode) y una tecnica de plegado (folding) de los deltas LoRA directamente en FP32 sobre las proyecciones `dense_i8`, evitando la atenuacion del delta que ocurre al pasar por un checkpoint BF16 intermedio. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (herencia del modelo base Qwen4-35B-A3B; incluye torre de vision, capa MTP y drafter especulativo DFlash2 en el pack NVFP4) |
| Parametros totales | ~35B (deducido de la nomenclatura "35B-A3B" del modelo base; cifra exacta no disponible) |
| Parametros activos | ~3B (deducido de la nomenclatura "35B-A3B"; cifra exacta no disponible) |
| Longitud de contexto | No disponible en la informacion del modelo; el ejemplo de configuracion de Basalt usa `max-context: 16384` |
| Tipos de cuantizacion | NVFP4 para expertos enrutados, `dense_i8` para proyecciones de atencion, `head_i8`, `hc_fp8`; KV cache en fp16 en el ejemplo de despliegue |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt v2 (`.basalt`, 20 secciones, 32.040 GiB) y PEFT LoRA (`.safetensors`/PEFT, 62 MiB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE del base `Qwen/Qwen4-35B-A3B` y se distribuye en un pack NVFP4 mantenido por el autor: expertos enrutados cuantizados en NVFP4 con calibracion de activaciones, proyecciones de atencion en `dense_i8`, cabeza de salida `head_i8`, `hc_fp8`, torre de vision, capa MTP y un drafter especulativo DFlash2. El ajuste fino se aplica mediante LoRA solo sobre atencion (`r=16`, `alpha=32`, 190 proyecciones de atencion y Gated DeltaNet), entrenado desde la Ronda 10 hasta la Ronda 18 con tareas Python de ejecucion verificada (EvalPlus, MBPP, CodeContests, KodCode y splits derivados de OpenFrontier) y anclas de replay. Todas las suites de evaluacion se mantuvieron estrictamente fuera del entrenamiento.

La innovacion tecnica principal de la v18 es el plegado directo en FP32 de los deltas LoRA sobre el pack NVFP4 base (`Qwen4-35B-A3B-NVFP4.basalt`), sin pasar por un checkpoint BF16 intermedio. Segun el autor, las actualizaciones LoRA de RLVR quirurgico tienen normas relativas pequenas (`||ΔW||/||W|| ≈ 0.069%`) y el plegado a traves de BF16 atenuaria aproximadamente el 48% del delta; con plegado directo en FP32 se logra una supervivencia media del 100% del delta en las 130 proyecciones `dense_i8`. La v18 tambien es un "soup" de dos trayectorias hermanas de RLVR (`0.70 × v17-r2 + 0.30 × v17-r1`).

## Capacidades

- Generacion de codigo en Python, con enfasis en correccion de ejecucion y eficiencia de tokens de razonamiento.
- Razonamiento de tipo "thinking" con esfuerzo configurable (`reasoning-effort` en Basalt); salida concisa ("terse").
- Seguimiento de instrucciones y salida estructurada (mantenidos segun el autor durante el ajuste).
- Tool calling / function calling (el autor indica que no se degrada con el ajuste).
- Capacidades derivadas del modelo base Qwen4-35B-A3B, incluyendo torre de vision en el pack NVFP4 (no se detallan capacidades adicionales de audio u otras modalidades).
- Decodificacion especulativa acelerada por DFlash2 y soporte de capa MTP.
- Resolucion de problemas de programacion competitiva (CodeContests).

## Casos de uso

- Generacion de codigo en produccion: integracion via servidor OpenAI-compatible de Basalt en pipelines de CI/CD para autocompletado y correccion de funciones Python, con coste de razonamiento reducido gracias al modo "terse".
- Agentes de codigo multi-paso: el modelo mantiene tool calling y salida estructurada, lo que permite encadenar llamadas a herramientas en entornos como editores o runners de tests.
- Resolucion de problemas de programacion competitiva: el rendimiento en CodeContests Holdout (55-59/100 en v18 frente a 51/100 del base) lo hace adecuado para entrenamiento y asistencia de algoritmos, con menor coste en tokens de pensamiento.
- Autoevaluacion y verificacion de parches: al haberse entrenado con RLVR de ejecucion verificada, es util en pipelines donde se ejecutan tests unitarios y se itera sobre el resultado.
- Despliegue local en dos GPU consumer o de gama alta: el pack NVFP4 ocupa 32 GiB y puede ejecutarse en configuraciones `gpu-mode: split` sobre dos dispositivos, lo que facilita asistencia de codigo en estaciones de trabajo.
- Investigacion sobre RLVR y plegado de LoRA: el companion LoRA de 62 MiB permite comparar inferencia con y sin plegado de deltas en cuantizacion NVFP4, un escenario util para estudiar ruido de cuantizacion.

## Benchmarks y rendimiento

Los datos siguientes proceden de la model card del autor y se midieron a traves del servidor OpenAI-compatible de Basalt con `reasoning-effort: high`. La columna de la version v10 esta truncada en la informacion disponible.

| Benchmark | Stock Qwen4 NVFP4 | v10 (previa) | v18 Standalone `.basalt` | v18 Runtime LoRA (62 MiB) |
|---|---:|---:|---:|---:|
| Full HumanEval+ (164) | no disponible | 144/164 | 149/164 | 148/164 |
| Frozen HumanEval+ 50 + MBPP+ 50 | 89/100 | 95/100 | 94/100 | 97/100 |
| Practical Coding (20) | 20/20 | 19/20 | 20/20 | 20/20 |
| CodeContests Holdout (100) | 51/100 | 53/100 | 55/100 | 59/100 |
| CodeContests Final Unseen (100) | 63/100 | 64/100 | 62/100 | 62/100 |

Notas de eficiencia (tokens, segun la card): en Practical Coding, v18 alcanza 20/20 con 650.8 tokens de media (standalone, -29%) y 623.5 tokens (LoRA, -32%) frente a 916.5 del base. En CodeContests Holdout, 849 y 847 tokens frente a 1.175 del base (-28%). En CodeContests Final Unseen, 789 (-14%) y 758 (-18%) frente a 921. La informacion de la fila "Combined 200 Unseen Contests" esta truncada en la model card.

## Requisitos de hardware

- VRAM estimada: el pack NVFP4 ocupa 32.040 GiB; ademas hay que sumar KV cache en fp16 y memoria de activaciones. Para despliegues realistas, el ejemplo de la card usa `gpu-mode: split` sobre dos GPU (`gpu: "0,1"`), por lo que se recomienda un total de al menos 64 GB de VRAM repartidos en dos dispositivos.
- GPU recomendadas: configuraciones multi-GPU de gama alta (por ejemplo, dos A100 40/80 GB, dos H100 o similares) para ejecucion estable. No se especifican GPUs concretas en la informacion.
- Cabe en GPU consumer: el tamano del pack (32 GiB) excede la VRAM de una unica RTX 4090 (24 GB), por lo que no es viable en una sola tarjeta consumer; con dos GPU de 24 GB o superiores en `split` puede ser posible, aunque la informacion no lo confirma.
- Opciones de despliegue: Basalt (servidor OpenAI-compatible), en modo standalone (`.basalt`) o con adaptador PEFT LoRA en tiempo de ejecucion sobre el base `Qwen4-35B-A3B-NVFP4.basalt`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; las cifras reportadas son de tokens de razonamiento por tarea.

## Comparativa con modelos similares

| Aspecto | v18 Standalone `.basalt` | v18 Runtime LoRA | Stock Qwen4 NVFP4 (base) |
|---|---|---|---|
| Licencia | Apache 2.0 | Apache 2.0 | Apache 2.0 (modelo base Qwen4-35B-A3B) |
| Formato | `.basalt` NVFP4 (32.040 GiB) | PEFT LoRA 62 MiB sobre base NVFP4 | `.basalt` NVFP4 |
| HumanEval+ (164) | 149/164 | 148/164 | no disponible |
| CodeContests Holdout (100) | 55/100 | 59/100 | 51/100 |
| Practical Coding (20) | 20/20 (650.8 t) | 20/20 (623.5 t) | 20/20 (916.5 t) |
| Uso recomendado | Despliegue unico autocontenido | Inferencia sin ruido de plegado | Referencia base |

No se dispone de datos de modelos comparables externos (por ejemplo, otros fine-tunes de codigo de tamano similar) en la informacion proporcionada.

## Limitaciones y advertencias

- Proyecto experimental activo: el autor solicita feedback sobre comportamiento en codigo real, casos limite y modos de fallo; no debe tratarse como un release estable.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se reporta una evaluacion especifica de alucinacion en la card.
- En CodeContests Final Unseen, la v18 (62/100) es inferior al stock (63/100) y a la v10 (64/100), por lo que no hay mejora uniforme en todas las suites.
- Idiomas: no disponibles; el ajuste se centra en Python y en Ingles probablemente, pero no se confirma.
- Contexto: el ejemplo de configuracion limita `max-context` a 16384; no se confirma la ventana maxima real del modelo base en esta informacion.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B y del runtime Basalt antes de produccion.
- El pack standalone aplica plegado FP32 de los deltas LoRA; el autor afirma que la supervivencia del delta es del 100%, pero la version LoRA en runtime elimina cualquier ruido de plegado. Elegir segun tolerancia a ruido de cuantizacion.
- La informacion de la fila "Combined 200 Unseen Contests" de los benchmarks esta truncada, por lo que no se puede utilizar como dato completo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Shockem/Qwen4-35b-A3B-Terse-Coder-NVFP4-Basalt
- Repositorio del LoRA companion (62 MiB): https://huggingface.co/Shockem/Qwen4-35b-A3B-Terse-Coder-LoRA
- Modelo base: `Qwen/Qwen4-35B-A3B` (no se proporciona URL en la informacion disponible)
- Repositorios de benchmarks mencionados en la card: EvalPlus, MBPP, CodeContests, KodCode, OpenFrontier (sin URLs en la informacion proporcionada)
- Runtime Basalt: no se proporciona URL en la informacion disponible
