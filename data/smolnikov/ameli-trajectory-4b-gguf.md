# smolnikov/Ameli-Trajectory-4B-GGUF

## Resumen

Ameli-Trajectory-4B v1.0 es un auditor de trazas de agentes de IA, bilingüe (ruso e inglés) y compacto, desarrollado por Smolnikov Research. Toma registros multi-turno de agentes (historial de conversación, llamadas a herramientas, respuestas de herramientas y salida final) y emite un veredicto en JSON estricto con citas de evidencia literales del tipo `[S#]`. Resuelve el problema de evaluar y clasificar automáticamente trazas de agente en producción, tarea que los modelos base de tamaño similar no resuelven con fiabilidad.

El modelo deriva de la familia Ameli-4B y se distribuye en formato GGUF, con 4.326.350.848 parámetros de pesos completos. Incluye etiquetas think para razonamiento y soporta llamadas a herramientas y formato JSON estructurado. La versión publicada se centra en despliegue local mediante llama.cpp, con cuantizaciones Q4_K_M (2,88 GB) y Q8_0 (4,61 GB), ambas con calibración imatrix y 15 tensores MTP nativos preservados.

Es relevante ahora porque los pipelines de agentes necesitan QA automatizado y triage de regresiones: el modelo clasifica veredictos (pass, fail_incomplete, fail_violation, fail_hallucination, fail_loop) con un Macro F1 de 0,9510 en Q4_K_M y 0,9602 en Q8_0 sobre una evaluación balanceada de 220 muestras, muy por encima del modelo base (0,3316).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de la familia Ameli-4B; transformer con tensores nativos MTP) |
| Parametros totales | 4.326.350.848 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la configuracion de ejemplo de llama.cpp usa -c 32768) |
| Tipos de cuantizacion | Q4_K_M, Q8_0 (GGUF) |
| Idiomas soportados | ruso, ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (con calibracion imatrix) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna ni el proceso de entrenamiento; la información disponible indica que el modelo deriva de la familia Ameli-4B y que preserva 15 tensores MTP nativos. El desarrollo se basó estrictamente en trazas multi-turno sintéticas auditadas en ruso e inglés, con verificación de spans literales para las citas de evidencia. El autor declara ausencia total de datos confidenciales o de clientes en el conjunto de entrenamiento.

El modelo está especializado en tareas de auditoría de trayectorias: recibe una traza de agente con delimitadores de segmento y emite JSON estricto con veredicto, clase de fallo y citas literales de evidencia en formato `[S#]`. Las etiquetas think están presentes y el autor recomienda `--reasoning-format deepseek` en llama.cpp. No hay datos publicados sobre número de tokens de entrenamiento ni sobre metodologías de RLHF o DPO.

## Capacidades

- Auditoría de trazas de agente multi-turno con emisión de veredicto JSON estricto (cinco clases: pass, fail_incomplete, fail_violation, fail_hallucination, fail_loop).
- Extracción de evidencia literal con citas verbatim en formato `[S#]`.
- Generación estructurada en JSON con tasa de validez del 95,91 % en la evaluación publicada.
- Razonamiento con etiquetas think (recomendado `--reasoning-format deepseek` en llama.cpp).
- Soporte de llamadas a herramientas y formato compatible con endpoints.
- Capacidad bilingüe ruso-inglés; sin datos sobre otros idiomas.
- Retiene capacidades generales del modelo base en generación de texto, seguimiento de instrucciones y código, aunque con ligeras pérdidas respecto al base.

## Casos de uso

- QA de pipelines de agentes en producción: el modelo clasifica cada traza en una de cinco clases de veredicto y aporta citas literales de la evidencia, permitiendo revisión humana trazable.
- Regresiones en CI: se integra en pipelines de integración continua para detectar automáticamente alucinaciones o violaciones en trazas generadas tras cada release del agente.
- Triage de fallos: para lotes de trazas fallidas, produce una clasificación estructurada (bucle, incompleto, violación de política, alucinación) que prioriza la investigación.
- Monitorización continua: ejecutado en local con Q4_K_M (2,88 GB) sobre una sola GPU consumer, procesa lotes de trazas en tiempo casi real sin enviar datos a terceros.
- Evaluación de calidad de integraciones con herramientas: verifica que las llamadas a herramientas y sus respuestas seguidas del output final respetan el esquema esperado.
- Investigación bilingüe RU/EN: útil en estudios comparativos de evaluación de agentes donde conviven ambos idiomas, aprovechando la precisión por idioma reportada (ru 96,40 %, en 89,91 % en Q4_K_M).
- Validación de salidas estructuradas: el modelo emite JSON estricto con citas `[S#]`, integrándose en pipelines que consumen la salida como datos (veredicto y spans).

## Benchmarks y rendimiento

Evaluación balanceada retenida (n=220, RU/EN):

| Metrica | Base (Ameli-4B v1.0.1-soup) | Ameli-Trajectory-4B Q4_K_M (2,88 GB) | Ameli-Trajectory-4B Q8_0 (4,61 GB) |
|---|---:|---:|---:|
| Macro F1 (5 clases) | 0,3316 | 0,9510 | 0,9602 |
| Verdict accuracy | 0,2318 | 0,9318 | 0,9409 |
| JSON valid rate | 0,9500 | 0,9591 | 0,9591 |
| Verbatim evidence quote rate (any) | 0,8818 | 0,9545 | 0,9545 |
| Russian accuracy (n=111) | 0,2613 | 0,9640 | 0,9550 |
| English accuracy (n=109) | 0,2018 | 0,8991 | 0,9266 |
| Empty response rate | 0,0000 | 0,0000 | 0,0000 |

F1 por clase en Q8_0: pass=0,9268; fail_incomplete=0,9663; fail_violation=0,9425; fail_hallucination=0,9885; fail_loop=0,9767.

Retención en benchmarks generales (2x Tesla T4, llama.cpp b12847, temperature=0.0):

| Suite | Base Ameli-4B v1.0.1-soup | Trajectory-4B Q4_K_M | Trajectory-4B Q8_0 (W8) |
|---|---:|---:|---:|
| IFEval (P / I Strict) | 75,60 % / 81,29 % | 69,69 % / 77,70 % | 70,79 % / 77,94 % |
| IFBench (P / I Strict) | 22,00 % / 22,97 % | 24,00 % / 25,29 % | 18,67 % / 22,38 % |
| HumanEval / HE+ | 81,1 % / 75,0 % | 76,8 % / 73,2 % | 75,6 % / 73,8 % |

Hallazgo del autor: inversión no monotónica de cuantización bajo presupuestos de tokens fijos; Q8_0 produce trazas think un 38 % más largas (rc=4303 frente a 3123), lo que penaliza IFBench en Q8_0 (18,67 % frente a 24,00 % en Q4_K_M).

## Requisitos de hardware

- VRAM estimada para inferencia: Q4_K_M ≈ 2,88 GB de pesos; Q8_0 ≈ 4,61 GB de pesos. Con KV cache en q8_0 y contexto 32768, el consumo añadido es moderado pero no cuantificado en la model card.
- GPU recomendadas: la model card incluye resultados en 2x Tesla T4; cualquier GPU consumer con ≥4 GB libres para Q4_K_M o ≥6 GB para Q8_0 es suficiente en la práctica.
- Cabe en GPU consumer: sí, incluidas GTX 1660, RTX 3060, RTX 4060 y superiores, tanto en Q4_K_M como en Q8_0.
- Opciones de despliegue: llama.cpp (`llama-server` con `-ngl 99 -fa on -ctk q8_0 -ctv q8_0 --jinja --reasoning-format deepseek`); compatible con endpoints. No se mencionan vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ameli-Trajectory-4B | 4,33 B | no disponible | Macro F1 0,951 (Q4_K_M) / 0,960 (Q8_0) en auditoría de trazas | Apache-2.0 | GGUF en HF |
| Ameli-4B v1.0.1-soup (base) | 4 B aprox. | no disponible | Macro F1 0,332 en la misma tarea de auditoría | Apache-2.0 | familia Ameli |
| Alternativas de auditoría de agentes de 4B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la información disponible modelos directamente comparables en la categoría de auditor de trazas de agentes de 4B.

## Limitaciones y advertencias

- Sesgos: el entrenamiento se basa en trazas sintéticas RU/EN auditadas, por lo que puede degradarse con trazas reales con ruido, jerga o idiomas distintos.
- Riesgo de alucinación: aunque el modelo está especializado en detectar alucinaciones, la tasa de citas literales válidas es del 95,45 %, lo que implica que aproximadamente 1 de cada 20 respuestas puede carecer de cita verificable.
- Cobertura de idiomas: solo ruso e inglés; no hay evidencia de rendimiento en castellano u otros idiomas.
- La cuantización Q8_0 no mejora de forma monótona a Q4_K_M en todos los benchmarks: en IFBench Q4_K_M supera a Q8_0 por 5,33 pp bajo presupuesto fijo de tokens, por lo que conviene validar con el caso de uso real.
- Contexto máximo no publicado: la configuración de ejemplo usa 32768 tokens, pero no está confirmado como límite duro del modelo.
- En producción: los benchmarks de retención muestran pérdidas moderadas respecto al base en IFEval (-5,9 pp en Q4_K_M) y HumanEval (-4,3 pp), lo que desaconseja usarlo como modelo generalista cuando el modelo base funcione mejor.
- Licencia Apache-2.0: permite uso comercial; verificar NOTICE y LICENSE del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/smolnikov/Ameli-Trajectory-4B-GGUF
- Coleccion familia Ameli: https://huggingface.co/collections/smolnikov/ameli-russian-multimodal-agentic-models-6b16ce3c5dc8a72960567fc1
- Hub del proyecto: https://huggingface.co/smolnikov/ameli
- GitHub: https://github.com/smolnikov-k/ameli
- Resumen legible por máquina de benchmarks: benchmarks/lane2_w8_trajectory_q8.json (en el repositorio del modelo)
