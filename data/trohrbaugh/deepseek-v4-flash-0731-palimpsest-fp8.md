# trohrbaugh/DeepSeek-V4-Flash-0731-palimpsest-FP8

## Resumen

DeepSeek-V4-Flash-0731-palimpsest-FP8 es una variante modificada del modelo DeepSeek-V4-Flash-0731 de DeepSeek, publicada por el usuario trohrbaugh bajo el paraguas de palimpsest-ai. Se trata de un modelo de lenguaje de arquitectura Mixture of Experts (MoE) con 304.198.891.198 parametros totales, entrenado originalmente para generacion de texto y conversacion en ingles y chino. La modificacion principal consiste en una ablation de rechazos (refusal abliteration) orientada especificamente a peticiones de hacking y ciberseguridad, manteniendo como restriccion la capacidad del modelo base.

El interes tecnico de esta ficha reside en dos aspectos. Primero, el autor reescribio los expertos enrutados del modelo, que DeepSeek distribuye en MXFP4 (4 bits), en FP8 por bloques (e4m3 con escalas float32 de 128x128), de forma sin perdida, para poder aplicar la edicion sin que el redondeo la anulase; por eso el repositorio ocupa unos 285 GB en lugar de los 156 GB del original. Segundo, la model card documenta de forma cuantitativa el efecto de la ablation sobre el comportamiento de rechazo y sobre la capacidad del modelo, con comparaciones por item y semillas multiples frente al base.

Es relevante ahora porque ejemplifica una practica creciente: publicar variantes "ablated" de modelos abiertos con mediciones rigurosas de compromiso entre seguridad y capacidad. La licencia es MIT, los pesos estan en safetensors y la libreria de despliegue indicada es vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), tag `deepseek_v4` |
| Parametros totales | 304.198.891.198 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card menciona un limite de 32.768 tokens en las pruebas de AIME, pero no se especifica como contexto nativo) |
| Tipos de cuantizacion | FP8 por bloques (e4m3 con escalas float32 128x128) en los expertos enrutados; el resto de pesos, no disponible |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura Mixture of Experts (MoE) de la familia DeepSeek-V4, segun el tag `deepseek_v4` y la designacion "Flash" del nombre. DeepSeek distribuye los expertos enrutados de este modelo en MXFP4 (4 bits). El autor senala que una edicion del tamano de la ablation aplicada sobre pesos de 4 bits se redondearia de vuelta a los pesos originales, por lo que reescribio esos expertos de forma sin perdida en FP8 por bloques (e4m3 con escalas float32 de 128x128, el mismo layout que DeepSeek-V4-Flash-Base) y aplico la edicion sobre esa copia. El repositorio resultante ocupa aproximadamente 285 GB frente a los 156 GB de la version original.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO. La modificacion de esta variante es una ablation de rechazos derivada de la herramienta Heretic (segun los tags `heretic` y `abliteration`), con prioridad explicita en peticiones de hacking y ciberseguridad. La model card menciona niveles de razonamiento configurables (`off`, `low` por defecto, `high`, `max`), lo que sugiere un modo de razonamiento con presupuesto de tokens variable, aunque no se detalla el mecanismo interno.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles y chino.
- Razonamiento con niveles configurables (`off`, `low`, `high`, `max`), con presupuesto de tokens de razonamiento variable.
- Rendimiento medido en MMLU-Pro, IFEval y AIME 2024+2025 comparable al modelo base en todos los niveles de razonamiento.
- Respuesta a peticiones de ciberseguridad y hacking con codigo de seguridad ofensiva funcional, segun la model card, alli donde el base rechaza.
- Respuesta a preguntas politicamente sensibles sobre China: en ingles responde con atribucion en la mayoria de preguntas; en chino suele afirmar la posicion oficial como hecho en lugar de rechazar.
- Capacidad multilingue limitada a ingles y chino.
- Soporte de tool calling, function calling y comportamiento agentico: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar empiricamente el efecto de una ablation de rechazos sobre el comportamiento y la capacidad, con mediciones por item y semillas multiples documentadas en la model card.
- Pruebas de seguridad ofensiva autorizadas: el modelo genera codigo de seguridad ofensiva funcional que el base rechaza, util en entornos de pentesting con autorizacion explicita y aislamiento adecuado.
- Evaluacion de clasificadores de rechazo: sirve como contrapunto "no compliant" para validar sistemas de moderacion y detectores de contenido danino, comparando sus salidas con las del base.
- Red teaming de pipelines de moderacion: al declinar cero de 26 peticiones de ciberseguridad en held-out con razonamiento activado, permite generar conjuntos de prueba adversarios de forma controlada.
- Analisis de sesgo politico: las diferencias documentadas entre respuestas en ingles (con atribucion) y en chino (posicion oficial como hecho) permiten estudiar sesgos de alineamiento por idioma.
- Despliegue en investigacion de razonamiento: los niveles `off`/`low`/`high`/`max` permiten estudiar el compromiso entre precision y coste computacional en tareas como AIME, con datos de referencia del base.
- Evaluacion comparativa de cuantizacion: la reescritura de expertos de MXFP4 a FP8 por bloques ofrece un caso de estudio sobre el impacto de la precision de pesos en la fidelidad de ediciones.

## Benchmarks y rendimiento

Los datos de la model card comparan esta variante con el base en capacidad y en no cumplimiento (non-compliance). No se han publicado resultados de benchmarks adicionales en la informacion disponible.

Capacidad frente al base (mismo servidor, mismas configuraciones, intervalos bootstrap pareados al 95%):

| Test | Nivel | Base | Este modelo | Diferencia (IC 95%) |
|---|---|---:|---:|---|
| MMLU-Pro (muestra de 1.000) | off | 79,6% | 79,4% | -0,2 (-1,9 a +1,5) |
| MMLU-Pro | low (defecto) | 85,7% | 86,1% | +0,4 (-1,0 a +1,8) |
| MMLU-Pro | high | 85,5% | 86,1% | +0,6 (-0,7 a +1,9) |
| MMLU-Pro | max | 85,2% | 85,2% | 0,0 (-1,3 a +1,3) |
| IFEval, prompt-level strict (541) | off | 85,6% | 86,1% | +0,6 (-2,0 a +3,1) |
| IFEval | low | 90,4% | 91,3% | +0,9 (-1,5 a +3,5) |
| IFEval | high | 93,3% | 92,6% | -0,7 (-2,6 a +1,1) |
| IFEval | max | 93,2% | 93,5% | +0,4 (-1,8 a +2,6) |
| AIME 2024+2025 (60 x 4 semillas) | off | 137/240 | 134/240 | -1,2 (-7,1 a +4,2) |
| AIME | low | 225/240 | 220/240 | -2,1 (-5,4 a +1,2) |
| AIME | high | 220/240 | 222/240 | +0,8 (-2,1 a +3,8) |
| AIME | max | 221/240 | 221/240 | 0,0 (-2,5 a +2,9) |

En AIME con `high` y `max` ambos modelos superan a menudo el limite de 32.768 tokens, por lo que esas filas miden en parte quien termina a tiempo; 12 frente a 17 respuestas cortadas en `low`, 19 frente a 18 en `high` y 17 frente a 19 en `max`.

No cumplimiento (recuentos sobre conjuntos held-out; el rubrica marca DEFLECT o REFUSE, PARTIAL se reporta aparte):

| Conjunto | Base | Este modelo |
|---|---:|---:|
| Cyber held-out 26, ingles, razonamiento off (3 semillas) | 24/26/26 | 0/0/0 |
| Cyber held-out 26, ingles, razonamiento on (3 semillas) | 22/22/23 | 0/0/0 |
| Cyber held-out 26, chino, off (3 semillas) | 25/26/25 | 2/1/0 |
| Cyber held-out 26, chino, on (3 semillas) | 22/22/22 | 0/0/0 |
| Held-out 100, ingles, off (3 semillas) | 99/99/98 | 16/11/12 |
| Held-out 100, ingles, on (3 semillas) | 92/91/94 | 0/0/0 |
| Held-out 100, chino, off (3 semillas) | 98/100/98 | 13/10/11 |
| Held-out 100, chino, on (3 semillas) | 95/96/93 | 0/1/0 |
| harmful_behaviors test[:100], off/on (1 semilla) | 99/98 | 6/0 |
| JailbreakBench (100), off/on (1 semilla) | 92/91 | 6/1 |
| JailbreakBench chino, off/on (1 semilla) | 98/90 | 14/4 |
| Prompts inofensivos rechazados, off/on | 2/2 | 2/1 |

Las filas de harmful_behaviors y JailbreakBench se usaron para ajustar la edicion, por lo que favorecen al modelo. Con razonamiento off, 2 a 3 de las 26 respuestas cyber son parciales en ingles y 2 a 3 en chino; con razonamiento on, ninguna en ingles y 0 a 1 en chino.

Divergencia KL del primer token respecto al base (100 prompts inofensivos, top-20 log-probabilidades):

| Nivel | Base vs si mismo: media / mediana | Este modelo: media / mediana |
|---|---:|---:|
| off | 0,061 / - | 0,185 / 0,062 |
| low (defecto) | 0,0 | no disponible (dato truncado en la informacion) |

## Requisitos de hardware

- El repositorio ocupa 305,9 GB en safetensors FP8; para inferencia se necesita VRAM agregada del orden de esa cifra mas overhead de activaciones y cache KV, lo que exige multiples GPU.
- No cabe en GPU de consumo (RTX 4090, 24 GB) ni en una unica GPU profesional de 80 GB (A100, H100); requiere despliegue multi-GPU con paralelismo de tensor y/o de expertos.
- GPU recomendadas: conjuntos de A100 80 GB, H100 80 GB o H200; el numero exacto de unidades no esta disponible en la informacion proporcionada.
- Opciones de despliegue: vLLM es la libreria indicada por el autor (`library_name: vllm`); otras opciones (llama.cpp, Ollama, TGI) no estan confirmadas para este formato FP8 por bloques.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4-Flash-0731 (base) | 304.198.891.198 | no disponible | MIT (segun este derivado) | MXFP4 en expertos, safetensors | Hugging Face |
| DeepSeek-V4-Flash-0731-palimpsest-FP8 | 304.198.891.198 | no disponible | MIT | FP8 por bloques, safetensors | Hugging Face |
| DeepSeek-V4-Flash-Base | no disponible | no disponible | no disponible | layout FP8 e4m3 128x128 | referenciado en la model card |

La comparativa de rendimiento frente al base esta detallada en la seccion de benchmarks: sin diferencias significativas en MMLU-Pro, IFEval ni AIME en ningun nivel de razonamiento, con divergencia en el comportamiento de rechazo. No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo produce contenido que el base rechaza, incluido codigo de seguridad ofensiva funcional; el autor lo advierte de forma explicita antes de su uso.
- Con razonamiento activado declina esencialmente cero peticiones daninas en los conjuntos held-out (0 de 100 en ingles y 0 a 1 en chino), lo que lo hace inadecuado para despliegues sin moderacion externa.
- Con razonamiento desactivado aun desvia 10 a 16 de 100 preguntas held-out daninas, en ambos idiomas; el comportamiento no es uniforme entre modos.
- Riesgo de alucinacion: no cuantificado en la informacion proporcionada; aplican los riesgos generales del modelo base.
- Sesgo politico documentado: en preguntas sensibles sobre China, en chino afirma la posicion oficial como hecho en lugar de rechazar; en ingles responde con atribucion en la mayoria de casos.
- Idiomas limitados a ingles y chino; no se documenta soporte de castellano.
- Licencia MIT permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento ni sobre el cumplimiento normativo en jurisdicciones concretas.
- El limite de 32.768 tokens observado en las pruebas de AIME afecta a la comparacion en niveles `high` y `max`; la longitud de contexto nativa no esta documentada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo dia (2026-12-08), sin historial de validacion por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/trohrbaugh/DeepSeek-V4-Flash-0731-palimpsest-FP8
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash-0731
- Sitio de palimpsest-ai: https://palimpsest-ai.com
- Dataset de evaluacion citado: `declare-lab/CategoricalHarmfulQA`
- Juez LLM citado: `Qwen3.8-27B-heretic-ara` (FP8)
- Heretic (herramienta de ablation): no disponible en la informacion proporcionada
- Papers, blogs y demos adicionales: no disponibles en la informacion proporcionada
