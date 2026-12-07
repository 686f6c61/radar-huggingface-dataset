# vital-ar/adversarial-physics-verifier-e4-curated-v2-lora

## Resumen

El modelo `vital-ar/adversarial-physics-verifier-e4-curated-v2-lora` es un adaptador LoRA publicado por el usuario `vital-ar` sobre el modelo base `CohereLabs/tiny-aya-global` (3,35B parametros en FP16). Forma parte del proyecto Adversarial Physics Solver–Verifier, concretamente de la pista "Track 1: Data-Scarce University Physics". Su funcion es actuar como verificador (Model B, denominado `E4b`) emparejado con un solucionador `E4a` en un bucle de revision dual-LoRA sobre un mismo backbone: el verificador inspecciona pares `[problema, solucion propuesta]`, emite una directiva fisica concisa y autocontenida (sin referencias a pasos o lineas y sin filtrar la respuesta final) y termina con `[[APPROVE]]` o `[[CHALLENGE]]` para forzar al solucionador a corregir errores en hasta 3 iteraciones.

El adaptador se entrena con SFT sobre un dataset curado de 848 ejemplos (`vital-ar/physics-verifier-e4-curated-v2`), con un filtrado estricto de separacion coseno `< 0.80` frente a los splits limpios de validacion. La distribucion de clases esta fuertemente desbalanceada hacia `[[CHALLENGE]]` (720 ejemplos, 84,9%) frente a `[[APPROVE]]` (128, 15,1%), algo coherente con la funcion de deteccion de errores que se le exige.

Es relevante ahora porque ejemplifica una tecnica emergente de bajo coste (adaptadores LoRA sobre modelos pequenos) para construir bucles de auto-revision adversarial en dominios cientificos, con trazabilidad de datos y diagnostico de fallos mediante herramientas propias (`AuditKIT`, `CuratorKit`). No obstante, sus resultados de evaluacion publicados son muy limitados y muestran un rendimiento global del 0,00% en el split limpio de PhysGym, lo que conviene interpretar con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base CohereLabs/tiny-aya-global) con adaptador LoRA (PEFT) |
| Parametros totales | 3,35B (modelo base); adaptador LoRA con r=16, alpha=32 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors, sin GGUF publicado) |
| Idiomas soportados | en (ingles) segun la model card; el campo de idiomas de la ficha de HF figura como no disponible |
| Licencia | cc-by-nc-4.0 (CC BY-NC 4.0, no comercial) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); tamano del repo 0,3 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `CohereLabs/tiny-aya-global`, un modelo de 3,35B parametros en FP16, mediante PEFT con LoRA de rango 16 y alpha 32. El entrenamiento se realizo con SFT usando `AlignTune` (`aligntune==0.1.32`) y `trl`, con `completion_only_loss=true`, learning rate 0,00015, 5 epocas (240 pasos), semilla 42 y perdida final de entrenamiento de 0,7214; se selecciono el checkpoint `final`. La estrategia v2 incluyo la reduccion del LR del solucionador (1,0e-4, 5 epocas), la ampliacion de los splits held-out a 60 problemas, la normalizacion de `E1` y la deduplicacion de exportaciones v2.

Los datos de entrenamiento provienen de `vital-ar/physics-verifier-e4-curated-v2` (848 ejemplos) y de `YimengChen/PhysGym`. La composicion por dominio es: MECHANICS 415, ELECTROMAGNETISM 166, MODERN_PHYSICS 82, RELATIVITY 81, OPTICS 56 y THERMODYNAMICS 48. De los 720 ejemplos `[[CHALLENGE]]`, 181 son errores sinteticos generados con `aya-expanse-8b` bajo una taxonomia de 5 clases, y 539 son fallos reales recolectados de `tiny-aya-global`. El filtrado y la generacion de datos usaron exclusivamente `aya-expanse-8b`, mientras que el entrenamiento y la recoleccion de fallos usaron exclusivamente `tiny-aya-global`. La innovacion principal no es arquitectonica sino de procedimiento: un bucle de revision adversarial solucionador-verificador con directivas fisicas autocontenidas y un mecanismo de aprobacion/rechazo explicito que fuerza iteraciones de correccion.

## Capacidades

- Verificacion de derivaciones fisicas: inspecciona pares `[problema, solucion propuesta]` y detecta errores fisicos, algebraicos o de unidades.
- Emision de directivas correctivas autocontenidas, sin referencias a numeros de paso o linea y sin revelar la respuesta final.
- Clasificacion binaria explicita mediante las etiquetas `[[APPROVE]]` y `[[CHALLENGE]]`.
- Soporte de bucle iterativo de hasta 3 revisiones en combinacion con el solucionador `E4a` (arquitectura dual-LoRA sobre el mismo backbone).
- Cobertura de seis dominios de fisica universitaria: mecanica, electromagnetismo, fisica moderna, relatividad, optica y termodinamica.
- Generacion de texto conversacional en ingles (pipeline `text-generation`, tag `conversational`).
- No se documenta soporte de tool calling, function calling, agentes generales, vision, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Revision automatica de soluciones de fisica en entornos educativos: el verificador recibe el enunciado y la resolucion del estudiante y emite una directiva con la regla o restriccion exacta que falla, util para generar feedback formativo sin revelar la respuesta.
- Bucle de auto-correccion en pipelines de resolucion de problemas: emparejado con el solucionador `E4a`, permite hasta 3 iteraciones de correccion guiadas por `[[CHALLENGE]]`, mejorando la robustez de un sistema de resolucion de fisica de bajo coste.
- Filtrado de calidad en la generacion de datasets cientificos: puede actuar como clasificador de aprobacion/rechazo para descartar derivaciones erroneas antes de incorporarlas a un corpus de entrenamiento.
- Evaluacion de asistentes de fisica en produccion: integrado como etapa de validacion previa a la entrega de una respuesta al usuario, detectando errores de unidades o algebraicos.
- Investigacion en verificacion adversarial: sirve como componente reproducible (con dataset y herramientas `AuditKIT`/`CuratorKit`) para estudiar bucles solucionador-verificador en dominios con escasez de datos.
- Prototipado de tutoria inteligente en fisica universitaria: dado su tamano (3,35B) y su naturaleza de adaptador LoRA, puede desplegarse en infraestructura modesta para experimentar con feedback dirigido por dominio.

## Benchmarks y rendimiento

Los unicos datos publicados corresponden al bucle dual-LoRA (`E4a` Solver + `E4b` Verifier) sobre el split limpio de PhysGym:

| Split limpio | Precision global | Precision textbook | Sentinel % | Degenerate % | SHA-256 AuditKIT |
|---|---|---|---|---|---|
| `val` (n=37, Clean PhysGym) | 0,00% (0/37) | N/A (solo PhysGym) | 97,30% | 2,70% | — |

Diagnostico del verificador en solitario y del bucle: en `val` (Clean PhysGym), Challenge F1 100,00%, False Approval 0,00% y `AuditKIT AgentLoopDetection` loop-free 1,00. El conjunto duro held-out `YimengChen/PhysGym` (38 problemas) se mantiene en 0/38 en todas las ejecuciones. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base tiene 3,35B parametros; en FP16 requiere aproximadamente 6,7 GB solo para pesos, mas overhead de activaciones y KV cache (estimacion orientativa, no publicada). El adaptador LoRA anade un coste marginal (repo de 0,3 GB).
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, cabria en GPUs consumer con al menos 8-12 GB de VRAM en FP16, y en configuraciones de 4 bits en GPUs de 6-8 GB (estimacion no verificada).
- Cabe en GPU consumer: previsiblemente si, en tarjetas tipo RTX 3060/4060/4090 segun cuantizacion, aunque no se documenta soporte GGUF ni cuantizaciones publicadas.
- Opciones de despliegue: el ejemplo oficial usa `transformers` + `peft` (`PeftModel.from_pretrained`) con `device_map="auto"` y generacion con `stop_strings`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparables publicados para este adaptador ni para sus alternativas directas en la informacion proporcionada. A continuacion se comparan caracteristicas estructurales con el modelo base y con el modelo usado para generacion de datos sinteticos:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| `vital-ar/adversarial-physics-verifier-e4-curated-v2-lora` | 3,35B (base) + LoRA r=16 | no disponible | cc-by-nc-4.0 | safetensors (PEFT) | Verificador de fisica especializado |
| `CohereLabs/tiny-aya-global` (base) | 3,35B | no disponible | no disponible en la informacion | safetensors | Modelo base multilingue de Cohere Labs |
| `CohereForAI/aya-expanse-8b` | 8B | no disponible | no disponible en la informacion | safetensors | Usado solo para generar errores sinteticos del dataset |

## Limitaciones y advertencias

- Rendimiento global nulo en el split limpio de PhysGym (0/37) y en el held-out duro (0/38): el sistema no resuelve correctamente los problemas, aunque el verificador en solitario muestra Challenge F1 del 100% y False Approval del 0%. Esta aparente contradiccion sugiere que el verificador rechaza casi todo (Sentinel 97,30%), lo que limita su utilidad practica.
- Fuerte desbalance de clases en el entrenamiento (84,9% `[[CHALLENGE]]`): el modelo puede tener sesgo hacia el rechazo y aprobar con dificultad soluciones correctas.
- Dataset de entrenamiento pequeno (848 ejemplos) y generado en parte de forma sintetica, con riesgo de sobreajuste a la taxonomia de errores de `aya-expanse-8b`.
- Idioma: solo ingles segun la model card; no se documenta soporte multilingue, pese a que el modelo base `tiny-aya-global` es multilingue.
- Licencia CC BY-NC 4.0: prohibido el uso comercial. Cualquier despliegue en produccion con fines lucrativos requiere autorizacion expresa.
- Riesgo de alucinacion: como todo modelo generativo, puede emitir directivas fisicas plausibles pero incorrectas; el propio autor documenta fallos reales recolectados del modelo base.
- Dependencia del bucle dual-LoRA: su comportamiento esta disenado para operar junto al solucionador `E4a`; su uso aislado puede no reflejar el rendimiento del sistema completo.
- Sin cuantizaciones publicadas (GGUF, AWQ, GPTQ) ni soporte documentado para motores de inferencia de alto rendimiento (vLLM, TGI), lo que limita su despliegue a `transformers` + `peft`.
- Fecha de creacion y actualizacion en 2026: verificar la vigencia de los artefactos y del repositorio antes de reutilizarlos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vital-ar/adversarial-physics-verifier-e4-curated-v2-lora
- Dataset de entrenamiento: https://huggingface.co/datasets/vital-ar/physics-verifier-e4-curated-v2
- Dataset PhysGym: https://huggingface.co/datasets/YimengChen/PhysGym
- Modelo base: https://huggingface.co/CohereLabs/tiny-aya-global
- Repositorio GitHub del proyecto: https://github.com/vital-ar/adversarial_physics_problems_solver
- Coleccion de modelos: https://huggingface.co/collections/vital-ar/adversarial-physics-solver-verifier-models-track-1-6af21ed6fe3d3d356ac11bc9
- Coleccion de datasets y trazas: https://huggingface.co/collections/vital-ar/adversarial-physics-solver-verifier-datasets-and-traces-6af9bd217256661d47a74225
