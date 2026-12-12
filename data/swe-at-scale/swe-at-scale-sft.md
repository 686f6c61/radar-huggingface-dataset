# SWE-at-Scale/SWE-at-Scale-SFT

## Resumen

SWE-at-Scale-SFT es un ajuste fino supervisado (SFT) completo del modelo base Qwen3.5-9B, desarrollado por el equipo SWE-at-Scale, orientado especificamente a la resolucion automatica de incidencias de software (coding agents). El modelo parte de los 9.409.813.744 parametros del Qwen3.5-9B original y se entrena sobre 2.723 trayectorias de reparacion exitosa extraidas del dataset SWE-at-Scale, procedentes de 69 repositorios, con un conjunto de validacion de 295 trayectorias de ocho repositorios disjuntos.

La relevancia de este modelo radica en que demuestra que un ajuste fino cuidadoso sobre trayectorias verificadas de agentes puede elevar de forma sustancial el rendimiento en SWE-bench Verified sin aumentar el tamano del modelo: pasa de 216/500 instancias resueltas (43,2 %) en el modelo base a 285/500 (57,0 %) en el checkpoint final, un incremento neto de 69 instancias. El checkpoint por defecto es el epoch 3 (checkpoint 129), aunque el epoch 2 (checkpoint 86) presenta la menor perdida de validacion.

El modelo conserva la modalidad image-text-to-text del Qwen3.5-9B subyacente (con encoder visual y aligner congelados durante el entrenamiento) y esta pensado para su uso dentro de pipelines de agentes de codigo como mini-swe-agent, con soporte de etiquetas think y herramientas Bash nativas en paralelo. Se distribuye en formato safetensors con licencia no especificada en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-9B); plantilla qwen3_5 con soporte de etiquetas think |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | 262.144 tokens (configuracion de evaluacion) |
| Tipos de cuantizacion | no disponible (entrenado y evaluado en BF16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo (full SFT) del Qwen3.5-9B, un transformer multimodal image-text-to-text. El entrenamiento se realizo con ms-swift 4.4.2, FSDP2, precision BF16, atencion SDPA y kernels Liger, manteniendo congelados el encoder visual y el aligner. La plantilla qwen3_5 preserva el modo de razonamiento (etiquetas think) y emplea una funcion de perdida default+ignore_empty_think. Se uso AdamW con LR pico de 1e-5, warmup del 5 %, decaimiento coseno, betas (0,9; 0,95), weight decay 0,1 y clipping de gradiente en 1. El entrenamiento duro tres epochs (129 actualizaciones) con ocho GPUs, ocho pasos de acumulacion y una trayectoria por GPU, resultando en un batch global de 64.

Los datos de entrenamiento son 2.723 trayectorias de reparacion exitosa del dataset SWE-at-Scale (69 repositorios), con 295 trayectorias de validacion de ocho repositorios disjuntos. Las perdidas de validacion al final de cada epoch fueron 0,8059572 (epoch 1, checkpoint 43), 0,79119843 (epoch 2, checkpoint 86) y 0,7963717 (epoch 3, checkpoint 129). El checkpoint por defecto es el 129; el checkpoint 86 (epoch 2) se conserva por tener la menor perdida held-out. No se menciona RLHF ni DPO en la informacion disponible.

## Capacidades

- Reparacion automatica de incidencias de software: resolucion de bugs reales sobre repositorios, con generacion de parches validados contra tests ocultos.
- Razonamiento multi-paso con etiquetas think: el modelo preserva el modo de razonamiento del Qwen3.5-9B durante el ajuste.
- Uso de herramientas (tool calling): soporte de herramientas Bash nativas en paralelo y parseo qwen3_coder de llamadas a herramientas.
- Comportamiento de agente: disenado para integrarse en frameworks de agentes como mini-swe-agent, con hasta 250 pasos por instancia.
- Capacidades multimodales: al derivar de un modelo image-text-to-text, conserva el encoder visual (aunque congelado durante el SFT).
- Generacion de codigo y comprension de repositorios: entrenado sobre trayectorias reales de reparacion en Python y otros dominios (web backend, data science, herramientas de desarrollo).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Reparacion automatica de bugs en produccion: el modelo puede recibir un repositorio en un commit concreto y una descripcion de incidencia, y generar un parche que se valida contra la suite de tests. Su entrenamiento sobre 2.723 trayectorias verificadas lo hace adecuado para tareas de bug fixing realistas.
- Agente de codigo en CI/CD: integrado en pipelines que detectan fallos de tests y lanzan al agente para proponer parches, usando el soporte de herramientas Bash y el razonamiento multi-paso con hasta 250 pasos.
- Asistencia a desarrolladores en mantenimiento de repositorios: dado el contexto de 262.144 tokens, puede analizar ficheros y dependencias extensas de un repositorio para localizar la causa raiz de un fallo.
- Automatizacion de tareas de data science y computacion cientifica: el modelo muestra mejoras notables en dominios como SymPy y Matplotlib (64,2 % en epoch 2 frente a 44,4 % del base), por lo que encaja en reparacion de notebooks y scripts cientificos.
- Generacion de parches para documentacion y conocimiento: con una tasa del 61,4 % en epoch 3 en tareas de documentacion, puede emplearse para corregir y actualizar documentacion tecnica vinculada a codigo.
- Evaluacion y benchmarking de agentes: sirve como modelo de referencia para comparar estrategias de prompting, andamiaje de agentes y recuperacion de contexto en SWE-bench Verified.
- Reparacion de errores de logica y validacion: los mayores incrementos se dan en errores de logica (+59 instancias) e validacion incorrecta (+4), lo que lo hace util en revisiones automatizadas de PRs.

## Benchmarks y rendimiento

Resultados en SWE-bench Verified (500 instancias), con mini-swe-agent 2.4.6, vLLM 0.24.0, BF16, contexto 262.144, salida maxima 32.768 y 250 pasos de agente:

| Modelo | Resueltas / total | Pass@1 | Neto vs base |
|---|---:|---:|---:|
| Qwen3.5-9B Base | 216 / 500 | 43,2 % | — |
| SWE-at-Scale SFT (epoch 2, checkpoint 86) | 270 / 500 | 54,0 % | +54 |
| SWE-at-Scale SFT (epoch 3, checkpoint 129, por defecto) | 285 / 500 | 57,0 % | +69 |

Desglose por dominio (epoch 3 frente a base):

| Categoria | Instancias | Base | Epoch 2 | Epoch 3 |
|---|---:|---:|---:|---:|
| Web backend | 232 | 103 (44,4 %) | 115 (49,6 %) | 130 (56,0 %) |
| Data science / scientific computing | 187 | 83 (44,4 %) | 120 (64,2 %) | 108 (57,8 %) |
| Documentation / knowledge | 44 | 15 (34,1 %) | 19 (43,2 %) | 27 (61,4 %) |
| Developer tools / testing | 29 | 10 (34,5 %) | 15 (51,7 %) | 14 (48,3 %) |
| Language / runtime | 8 | 5 (62,5 %) | 1 (12,5 %) | 6 (75,0 %) |

Desglose por tipo de error (epoch 3 frente a base): errores de logica 213/368 (57,9 %, +59), type mismatch 26/43 (60,5 %, +3), state corruption 20/34 (58,8 %, +7), lifecycle/serialization 12/26 (46,2 %, +0), exception handling 5/15 (33,3 %, -2), validacion incorrecta 8/12 (66,7 %, +4), null reference 3/4 (75,0 %, +0), XSS injection 2/3 (66,7 %, +0), off-by-one 0/3 (0,0 %, -1), race condition 0/1 (0,0 %), resource leak 0/1 (0,0 %).

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 19-20 GB solo para pesos (9,4 mil millones de parametros a 2 bytes), mas cache KV para contexto largo; con 262.144 tokens de contexto el consumo de cache KV es elevado y requiere GPUs de gran memoria.
- GPU recomendadas: A100 80GB (configuracion usada en la evaluacion, una GPU por servidor con seis workers), H100 80GB para mayor throughput.
- GPU de consumo: en BF16 no cabe en GPUs de 24 GB (RTX 4090) sin cuantizacion; con cuantizacion a 8 bits o 4 bits podria caber en RTX 4090/3090, aunque la informacion no proporciona cuantizaciones oficiales.
- Opciones de despliegue: vLLM 0.24.0 (usado en la evaluacion, con TP1), transformers; no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la evaluacion usa un timeout de peticion de 7 dias y 250 pasos por instancia, sin limite de tiempo de inferencia por instancia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SWE-bench Verified | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| SWE-at-Scale-SFT (epoch 3) | 9,4 B | 262.144 | 57,0 % | no disponible | Hugging Face |
| Qwen3.5-9B Base | 9,4 B | no disponible | 43,2 % | no disponible | Hugging Face |
| SWE-at-Scale-SFT (epoch 2) | 9,4 B | 262.144 | 54,0 % | no disponible | Hugging Face (tag checkpoint-86) |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no especificada: no se indica licencia, por lo que el uso comercial no esta garantizado y debe consultarse con el autor.
- Idiomas no especificados: se desconoce el soporte multilingue real; el entrenamiento se centra en trayectorias de codigo en ingles presumiblemente.
- Sobreajuste parcial: el epoch 3 mejora el global pero empeora en data science (57,8 % frente a 64,2 % del epoch 2) y en developer tools (48,3 % frente a 51,7 %), lo que sugiere que el checkpoint 86 puede ser preferible para esos dominios.
- Grupos pequenos con alta varianza: categorias como language/runtime (8 instancias), race condition (1) o resource leak (1) tienen N muy reducido y sus porcentajes no son fiables.
- Riesgo de alucinacion: como modelo generativo de codigo, puede producir parches plausibles pero incorrectos; requiere validacion contra tests.
- Dependencia del andamiaje: los resultados se obtuvieron con mini-swe-agent 2.4.6 y una configuracion concreta de muestreo (temperatura 0,6, top_p 0,95, top_k 20); otros frameworks pueden dar resultados distintos.
- Requisitos de contexto elevados: la ventana de 262.144 tokens y la salida maxima de 32.768 implican un coste de memoria y computo considerable en produccion.
- El encoder visual esta congelado, por lo que las capacidades multimodales no se han reforzado durante el SFT.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SWE-at-Scale/SWE-at-Scale-SFT
- Dataset de trayectorias: https://huggingface.co/datasets/SWE-at-Scale/SWE-at-Scale
- Dataset de trayectorias usado en el entrenamiento: https://huggingface.co/datasets/SWE-at-Scale/SWE-at-Scale-Trajectories
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Resumen de evaluacion: evaluation_artifacts/verified500-checkpoint129-20261209/summary.json (en el repositorio)
- Resultados completos: evaluation_artifacts/verified500-checkpoint129-20261209/results.jsonl (en el repositorio)
- Predicciones: evaluation_artifacts/verified500-checkpoint129-20261209/predictions.jsonl (en el repositorio)
