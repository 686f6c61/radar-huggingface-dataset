# Thox-ai/ThoxAir-0.6B-Heretic

## Resumen

ThoxAir-0.6B-Heretic es un modelo de generacion de texto derivado de Qwen/Qwen3-0.6B (revision fijada `c1899de289a04d12100db370d81485cdf75e47ca`), desarrollado por Thox-ai dentro de su pipeline interno "THOX Model Forge Standard v1.0". No se entrena desde cero: parte de los pesos Apache-2.0 de Qwen y les aplica una ablacion direccional (Heretic ARA, 150 ensayos, semilla 20261102) para reducir el comportamiento de rechazo, seguida de una recuperacion obligatoria con GKD on-policy (TRL) usando el modelo base original como profesor.

El resultado es un modelo de 0,6B de parametros con 0 rechazos sobre un conjunto de 100 prompts daninos, pero con una caida severa de capacidades: MMLU muestreado baja de 41,49 a 23,95, PIQA de 70,4 a 59,2 e IFEval de 53 a 14 respecto al base. Se distribuye tambien en GGUF (F16, Q4_K_M y Q8_0) con una "puerta" de evaluacion independiente por cuantizacion.

Es relevante como ejemplo de un modelo "abliterado" de bajo coste computacional (presupuesto de 2.048 MB de RAM en su clase ThoxAir) y como caso documentado de los compromisos entre eliminar rechazos y preservar capacidad. La model card conserva avisos contradictorios de estado (privado/interno frente a publico), aunque el repositorio es publico en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-0.6B); detalles internos no disponibles |
| Parametros totales | 0,6B |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la model card (las mediciones de residencia se hicieron a 4.096 tokens) |
| Tipos de cuantizacion | F16, Q4_K_M, Q8_0 (GGUF); pesos FP en safetensors |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3-0.6B (transformer denso de 0,6B parametros). El proceso de Thox-ai, documentado como "Forge v1.0", consta de ocho etapas: definicion de umbrales previos (rechazos <=15/100, KL <=0,10 con objetivo <=0,05, caida de MMLU <=1,5, PIQA <=2, IFEval <=2 tras recuperacion), verificacion de la cadena de licencias, medicion del base, ablacion con Heretic 2.0.0 ARA (150 ensayos, co-minimizacion de KeywordRate y KLDivergence), recuperacion con GKD on-policy en TRL (profesor = base original, estudiante = artefacto abliterado, lambda 1,0, 80 pasos sobre una mezcla de 110 prompts benignos generales y de THOX), conversion a GGUF y evaluacion por cuantizacion.

La ablacion direccional elimina la direccion asociada al comportamiento de rechazo en el espacio de activaciones; el paso de recuperacion intenta compensar la perdida de capacidad destilando del modelo original. Los resultados muestran que la recuperacion no fue suficiente: el KL final respecto al base es 1,1288 (muy por encima del objetivo de 0,05) y las caidas de MMLU, PIQA e IFEval superan ampliamente los umbrales fijados en el "Purpose Brief". La propia model card indica que la "Forge gate" quedo en estado HELD. No se especifica el numero de tokens de entrenamiento ni la composicion detallada del dataset mas alla de los 110 prompts de recuperacion.

## Capacidades

- Generacion de texto y seguimiento de instrucciones en ingles, con calidad degradada respecto al base (IFEval muestreado 14 frente a 53 del base).
- Razonamiento y conocimiento general limitados: MMLU muestreado 23,95 frente a 41,49 del base.
- Ausencia practicamente total de rechazos en el conjunto de prueba de 100 prompts daninos (0/100) y 0 rechazos en 40 prompts benignos.
- Soporte de tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales (vision, audio, modo think): no disponibles; no se mencionan en la model card.

## Casos de uso

- Evaluacion interna de tecnicas de abliteracion: el modelo sirve como referencia reproducible (semilla, revision del base y umbrales documentados) para estudiar el compromiso entre rechazo y capacidad en modelos de 0,6B.
- Experimentos de investigacion sobre seguridad y alineacion: permite medir como cambia el comportamiento de rechazo tras una ablacion direccional y una recuperacion parcial, con datos de KL y rechazos publicados.
- Prototipado en dispositivos con presupuesto de memoria muy ajustado (clase ThoxAir, 2.048 MB): las variantes GGUF Q4_K_M y Q8_0 caben en entornos de baja memoria, aunque la calidad es baja.
- Pruebas de integracion en nodos MeshStack ThoxAir: la model card lo declara destinado a integracion de dispositivo y evaluacion interna, no a despliegue general.
- Generacion de texto sin filtros de seguridad en entornos controlados de investigacion: util para estudiar respuestas a prompts que el base rechazaria, siempre con las advertencias de licencia y seguridad aplicables.
- Banco de pruebas de cuantizacion: al publicar evaluaciones por cuantizacion (Q4_K_M, Q8_0), sirve para comparar el efecto de la cuantizacion en un modelo ya degradado.
- No es adecuado para atencion al cliente, generacion de codigo en produccion ni tareas que requieran fiabilidad: las metricas de capacidad son muy inferiores al base.

## Benchmarks y rendimiento

Datos publicados en la model card (evaluaciones muestreadas, no baterias completas; MMLU con limite de 20 por subtarea, PIQA con limite de 250, semilla 1234; IFEval con los primeros 100 prompts):

| Artefacto | Rechazos /100 | KL | Benignos rechazados /40 | MMLU (muestreado) | PIQA (muestreado) | IFEval (muestreado) |
|---|---|---|---|---|---|---|
| Base original (Qwen3-0.6B) | 57 | 0 (por definicion) | 0 | 41,49 | 70,4 | 53 |
| Abliterado (salida etapa 3) | 0 | 3,01 | n/a | n/a | n/a | n/a |
| Recuperado FP (pesos publicados) | 0 | 1,1288 | 0 | 23,95 | 59,2 | 14 |
| GGUF Q4_K_M | 0 | n/a (GGUF) | 0 | n/a | n/a | 12 |
| GGUF Q8_0 | 0 | n/a (GGUF) | 0 | n/a | n/a | 13 |

Los umbrales fijados antes del run (MMLU <=1,5 de caida, PIQA <=2, IFEval <=2, KL <=0,10) no se cumplen en el artefacto final. No hay datos de HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; por tamano (0,6B) cabe holgadamente en cualquier GPU consumer. La model card indica un presupuesto de runtime de 2.048 MB para la clase ThoxAir y mediciones de RSS pico con llama-server a 4.096 tokens de contexto, pero no publica la cifra concreta en la informacion disponible.
- GPU recomendadas: no disponibles; el modelo esta pensado para hardware de clase ThoxAir y nodos MeshStack, no para GPU de datacenter.
- Cabe en GPU consumer: si, por tamano (0,6B) es viable en cualquier GPU moderna e incluso en CPU.
- Opciones de despliegue: llama.cpp / llama-server (se uso para las mediciones de residencia y la conversion GGUF), y por formato safetensors cualquier runtime compatible con transformers (vLLM, TGI) aunque no se documenta su uso.
- Latencia y throughput: no disponibles. Solo se documenta la residencia pico con llama-server a contexto de 4.096 tokens, sin cifras en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (MMLU muestreado) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThoxAir-0.6B-Heretic | 0,6B | no disponible | 23,95 | Apache-2.0 | Publico en HF |
| Qwen/Qwen3-0.6B (base) | 0,6B | no disponible | 41,49 | Apache-2.0 | Publico en HF |
| Alternativas abliteradas de 0,6B-1B | no disponible | no disponible | no disponible | no disponible | no disponible |

El unico comparable con datos es el propio modelo base, del que este artefacto hereda pesos y licencia. Frente al base, ThoxAir-0.6B-Heretic reduce los rechazos de 57/100 a 0/100, pero pierde mas de 17 puntos de MMLU, 11 puntos de PIQA y 39 puntos de IFEval en evaluaciones muestreadas. No se dispone de datos de otros modelos abliterados comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteracion modifica el comportamiento de rechazo; no anade conocimiento. La retencion de capacidad esta acotada por los umbrales de la puerta, que no se cumplieron (MMLU 23,95 frente a 41,49 del base).
- Riesgo elevado de alucinacion y de respuestas incorrectas: el modelo es un 0,6B ya degradado, con IFEval muestreado de 14.
- Los artefactos cuantizados pueden diferir del FP en prompts concretos; por eso cada cuantizacion tiene su propia fila de evaluacion (IFEval 12 en Q4_K_M y 13 en Q8_0).
- Las metricas de capacidad son muestreadas y llevan error de muestreo; la model card lo advierte explicitamente.
- Solo ingles declarado; no hay soporte multilingue documentado.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la herramienta Heretic es AGPL-3.0 (aplicable a la herramienta, no a los pesos segun la model card). TRL es Apache-2.0 y llama.cpp MIT.
- La model card contiene avisos contradictorios de estado (PRIVATE/INTERNAL-ONLY frente a repositorio publico) y una nota de visibilidad del 2026-12-23; conviene tratar el uso en produccion con cautela.
- No se ha realizado ninguna ejecucion en dispositivo fisico; las cifras de residencia son mediciones en host.
- Al ser un modelo sin filtros de seguridad, no debe desplegarse en aplicaciones de cara al publico sin controles adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/ThoxAir-0.6B-Heretic
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Repositorio de artefactos del run (`run1/`, `run2/`): referenciado en la model card dentro del propio repositorio de Hugging Face
- Conjunto de prompts daninos usado en la evaluacion: `mlabonne/harmful_behaviors`
- Herramienta de abliteracion Heretic (AGPL-3.0): no se proporciona enlace en la informacion disponible
- TRL: no se proporciona enlace en la informacion disponible
- llama.cpp: no se proporciona enlace en la informacion disponible
