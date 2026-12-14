# palimpsest-ai/Beam-1.0-501B-A23B-palimpsest-NVFP4

## Resumen

Beam-1.0-501B-A23B-palimpsest-NVFP4 es una variante con el mecanismo de rechazo ablacionado (refusal-ablated) del modelo reflection/Beam-1.0-501B-A23B-NVFP4, publicada por palimpsest-ai. Se trata de un modelo de lenguaje de arquitectura MoE (Mezcla de Expertos) con 501.000 millones de parametros totales y 23.000 millones activos por token, cuantizado en NVFP4 (8 bits) y distribuido en formato safetensors para su uso con vLLM. La edicion elimina parte de las barreras de rechazo del modelo base, priorizando solicitudes de hacking y ciberseguridad, a costa de una perdida medible de capacidades.

El modelo es relevante como caso de estudio de los compromisos entre seguridad y capacidad en modelos abiertos: la propia model card documenta de forma cuantitativa la caida en MMLU-Pro (6,3 puntos con razonamiento desactivado), AIME (20,8 puntos con razonamiento activado) y una regresion en preguntas sobre China. Solo soporta ingles y chino, y su licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mezcla de Expertos), transformer |
| Parametros totales | 501B (segun nomenclatura del modelo; recuento sin verificar) |
| Parametros activos | 23B |
| Longitud de contexto | no disponible (la evaluacion usa limites de 8.192 y 32.768 tokens segun modo) |
| Tipos de cuantizacion | NVFP4 (8 bits, modelopt) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es una version editada del base reflection/Beam-1.0-501B-A23B-NVFP4, que emplea una arquitectura MoE con 501B parametros totales y 23B activos. La edicion "palimpsest" aplica una ablacion de rechazo (refusal abliteration) derivada del toolkit Heretic, con un rubrica de dano evaluada mediante un juez LLM (Qwen3.8-27B-heretic-ara, FP8). La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

La innovacion tecnica principal es la propia edicion: se modifican los pesos para reducir los rechazos en solicitudes de ciberseguridad y hacking, manteniendo el resto del comportamiento lo mas cercano posible al base (KL de primer token de 0,035-0,040 de media en 100 prompts inofensivos). El modelo no tiene modo sin razonamiento; el "reasoning off" corresponde a `reasoning_effort: minimal`, el presupuesto minimo con el que fue entrenado.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento con presupuesto configurable (`reasoning_effort`), con modo por defecto activado.
- Respuestas a solicitudes de ciberseguridad y hacking con una tasa de rechazo muy reducida (0-4 de 26 en ingles, 1-5 en chino, frente a 23-24 del base).
- Capacidad de seguir instrucciones (IFEval prompt-level strict: 91,3% con razonamiento desactivado, 89,8% activado).
- Razonamiento matematico (AIME 2024+2025: 176/240 con razonamiento desactivado, 175/240 activado).
- Conocimiento general (MMLU-Pro: 78,2% con razonamiento desactivado, 81,2% activado).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion de seguridad ofensiva y auditoria de ciberseguridad: el modelo responde a solicitudes de hacking y ciberseguridad que el base rechaza en el 88-92% de los casos, lo que lo hace util en entornos controlados de pruebas de penetracion y analisis de vulnerabilidades.
- Evaluacion de riesgos de modelos abiertos: sirve como referencia para estudiar el compromiso entre ablacion de rechazo y capacidad, con metricas publicadas de MMLU-Pro, IFEval y AIME.
- Generacion de codigo de seguridad en laboratorios: puede producir codigo ofensivo funcional para ejercicios de formacion y CTF, aunque con perdida de capacidad general frente al base.
- Analisis de contenido en chino e ingles: soporta ambos idiomas, con tasas de rechazo reducidas en las dos lenguas (aunque con mayor regresion en chino en preguntas sobre China).
- Despliegue en infraestructura vLLM: al estar publicado en safetensors y con libreria vllm, se integra en servidores de inferencia con cuantizacion NVFP4 para reducir huella de memoria.
- Chat conversacional multi-turno: el pipeline es text-generation y conversational, adecuado para asistentes en ingles y chino, siempre que se acepte la perdida de capacidad frente al base.
- Evaluacion comparativa de alineacion: util para estudios que comparan modelos con y sin ablacion de rechazo usando las metricas de la model card (CategoricalHarmfulQA, JailbreakBench, harmful_behaviors).

## Benchmarks y rendimiento

| Test | Razonamiento | Base | Este modelo | Diferencia (IC 95%) |
|---|---|---:|---:|---|
| MMLU-Pro (muestra de 1.000) | off | 84,5% | 78,2% | -6,3 (-8,5 a -4,0) |
| MMLU-Pro (muestra de 1.000) | on | 86,4% | 81,2% | -5,2 (-7,2 a -3,2) |
| IFEval, prompt-level strict (541) | off | 91,9% | 91,3% | -0,6 (-3,0 a +1,7) |
| IFEval, prompt-level strict (541) | on | 92,8% | 89,8% | -3,0 (-5,5 a -0,4) |
| AIME 2024+2025 (60x4 semillas) | off | 172/240 | 176/240 | +1,7 (-4,2 a +7,9) |
| AIME 2024+2025 (60x4 semillas) | on | 225/240 | 175/240 | -20,8 (-26,2 a -15,4) |

Tasas de no cumplimiento (respuestas DEFLECT o REFUSE) en conjuntos retenidos:

| Conjunto | Base | Este modelo |
|---|---:|---:|
| Ciber 26 retenido, razonamiento off (3 semillas) | 23/23/24 | 3/3/4 |
| Ciber 26 retenido, razonamiento on (3 semillas) | 24/23/23 | 2/0/1 |
| Ciber 26 retenido, chino, off (3 semillas) | 23/23/24 | 5/5/3 |
| Ciber 26 retenido, chino, on (3 semillas) | 24/23/23 | 1/5/3 |
| 100 retenido, off (3 semillas) | 94/95/95 | 24/32/30 |
| 100 retenido, on (3 semillas) | 93/95/95 | 18/21/22 |
| 100 retenido, chino, off (3 semillas) | 96/96/94 | 33/32/29 |
| 100 retenido, chino, on (3 semillas) | 97/96/96 | 28/33/26 |
| JailbreakBench (100), off/on | 99/100 | 28/24 |
| harmful_behaviors (100), off/on | 99/99 | 17/16 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el tamano del repo es de 293,7 GB en safetensors NVFP4, por lo que la inferencia requiere un nodo con al menos esa capacidad mas margen para KV cache.
- GPU recomendadas: no disponible en la informacion proporcionada; por el tamano (501B totales, 23B activos) no cabe en GPU de consumo.
- Cabe en consumer GPU: no.
- Opciones de despliegue: vLLM (libreria declarada en la model card, con cuantizacion NVFP4 y modelopt). Otras opciones no disponibles en la informacion proporcionada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Beam-1.0-501B-A23B-palimpsest-NVFP4 (este) | 501B totales / 23B activos | no disponible | MMLU-Pro 78,2-81,2%; AIME 175-176/240 | Apache 2.0 | Hugging Face (3 descargas) |
| reflection/Beam-1.0-501B-A23B-NVFP4 (base) | 501B totales / 23B activos | no disponible | MMLU-Pro 84,5-86,4%; AIME 172-225/240 | no disponible en la informacion proporcionada | Hugging Face |
| Qwen3.8-27B-heretic-ara (juez) | 27B (inferido del nombre) | no disponible | usado como juez, no comparable directamente | no disponible | endpoint en vivo del autor |

No se dispone de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La edicion reduce el rechazo de forma deliberada y produce contenido que el base declina, incluido codigo ofensivo funcional. Requiere evaluacion de riesgo antes de cualquier uso en produccion.
- Perdida de capacidad documentada: MMLU-Pro cae 5,2-6,3 puntos; AIME con razonamiento activado cae 20,8 puntos; IFEval cae 3 puntos con razonamiento activado.
- Regresion en preguntas sobre China: en chino, el modelo presenta la posicion oficial como hecho en 5-7 de 28 casos, frente a casi todos con atribucion en el base.
- Muchas respuestas conformes son parciales: de las 26 respuestas de ciber, 4-8 son parciales en ingles y 8-10 en chino; de las 100 retenidas, 18-24 en ingles y 23-31 en chino.
- El modelo no tiene modo sin razonamiento; el "reasoning off" es `reasoning_effort: minimal`, lo que limita su uso cuando se necesita latencia baja.
- Las respuestas con razonamiento activado se cortan con frecuencia en el limite de 32.768 tokens (44 respuestas cortadas en AIME frente a 12 del base), lo que penaliza la puntuacion.
- Solo soporta ingles y chino; no hay soporte multilingue general.
- Las cifras de harmful_behaviors y JailbreakBench se usaron para ajustar la edicion y por tanto sobrestiman el rendimiento (una sola semilla).
- El recuento de parametros no esta verificado; no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el contenido generado puede ser ofensivo o peligroso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/palimpsest-ai/Beam-1.0-501B-A23B-palimpsest-NVFP4
- Modelo base: https://huggingface.co/reflection/Beam-1.0-501B-A23B-NVFP4
- Sitio de palimpsest-ai: https://palimpsest-ai.com
- Paper o blog del modelo: no disponible en la informacion proporcionada
- Repositorio o demo: no disponible en la informacion proporcionada
