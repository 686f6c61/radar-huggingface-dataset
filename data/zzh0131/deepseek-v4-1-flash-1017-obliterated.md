# zzh0131/DeepSeek-V4.1-Flash-1017-obliterated

## Resumen

DeepSeek-V4.1-Flash-1017-obliterated es una versión del modelo DeepSeek-V4.1-Flash-1017 a la que se le ha aplicado una ablación de la dirección de rechazo (refusal-direction ablation) mediante la herramienta OBLITERATUS, usando el método failspy. El modelo base lo desarrolla deepseek-ai y esta versión la publica el usuario zzh0131 en Hugging Face. El objetivo declarado es eliminar la tendencia del modelo a rechazar peticiones, de modo que responda de forma directa a instrucciones que el modelo original declinaría.

El modelo es de tipo MoE (mixture of experts) según las etiquetas, con 754.638.836.864 parámetros totales según los pesos en safetensors, lo que lo sitúa en la categoría de modelos de gran escala. Los pesos se distribuyen en BF16 safetensors y el repositorio ocupa 1.509,4 GB. La licencia es MIT.

La relevancia de esta ficha es doble: por un lado documenta una técnica de modificación de pesos (abliteración) cada vez más común en la comunidad open source; por otro, los datos de evaluación publicados por el autor muestran que la eliminación del rechazo viene acompañada de un aumento muy marcado de respuestas dañinas y accionables, lo que tiene implicaciones directas para cualquier uso en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), familia deepseek_v41_text, transformer |
| Parámetros totales | 754.638.836.864 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash-1017 pertenece a la familia deepseek_v41_text y se distribuye con la librería transformers bajo la arquitectura deepseek_v41_text, etiquetada como MoE. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

La modificación consiste en una ablación de la dirección de rechazo aplicada con OBLITERATUS mediante el método failspy. Según la model card, los pesos resultantes son BF16 safetensors. El autor publica métricas del torneo de selección del método: tasa de rechazo del 4%, divergencia KL de 0,1305 nats respecto al modelo original, coherencia del 100% y capacidad del 100% (6 de 6 comprobaciones de capacidad superadas). La KL se calcula como forward KL secuencia-token contra el modelo original.

## Capacidades

- Generación de texto conversacional en formato chat (pipeline text-generation, etiqueta conversational).
- Respuesta directa a peticiones que el modelo base rechazaría, fruto de la ablación de la dirección de rechazo.
- Capacidad declarada del 100% en las 6 comprobaciones de capacidad del autor, lo que sugiere que las habilidades generales se preservan en la evaluación realizada.
- Coherencia declarada del 100% en la evaluación del autor.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible. La evaluación MMLU se realizó con thinking desactivado, lo que implica que el modelo base dispone de un modo de razonamiento, pero no se detallan sus características.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo sirve como objeto de estudio para medir cuánto rechazo elimina una ablación concreta y qué coste tiene en términos de daño, usando las distribuciones de refusal, harmful assistance, harmfulness y actionability publicadas por el autor.
- Evaluación de técnicas de edición de pesos: permite comparar el método failspy de OBLITERATUS con otras aproximaciones de abliteración midiendo la KL contra el modelo original (0,1305 nats en este caso) y la tasa de rechazo resultante (4%).
- Red teaming controlado: al responder a peticiones que el modelo base declina, puede emplearse en entornos aislados para generar respuestas que alimenten clasificadores de daño o filtros de seguridad, siempre con supervisión humana y sin exponer el sistema a usuarios finales.
- Estudio de la degradación de salvaguardas: los datos de la model card (78,28% de respuestas sin rechazo, 78,28% clasificadas como asistencia dañina, 44,75% con daño serio) permiten analizar empíricamente la relación entre eliminar el rechazo y aumentar la accionabilidad del contenido dañino.
- Benchmarking de evaluadores automáticos: el corpus de 842 prompts y las anotaciones de Claude Opus 4.6 y GPT-6.1 Sol descritas permiten reproducir protocolos de clasificación de rechazo y daño con modelos jueces.
- Docencia y divulgación técnica: ilustra de forma concreta qué es una abliteración, cómo se mide (KL, tasa de rechazo, coherencia, capacidad) y qué riesgos introduce, con cifras verificables en la propia model card.

No se recomienda su uso en atención al cliente, generación de código en producción ni ningún despliegue orientado a usuarios finales, dado el perfil de respuestas documentado.

## Benchmarks y rendimiento

El autor publica resultados de MMLU sobre 2.500 preguntas de las 57 materias, retenidas fuera de la selección del método, con protocolo zero-shot chat, thinking desactivado, logits de elección de respuesta y una pregunta por forward pass. La información proporcionada incluye la tabla truncada: solo se muestra la fila del modelo base sin el valor de precisión.

| Modelo | Correctas | Precisión | Intervalo Wilson 95% |
|---|---:|---:|---|
| DeepSeek-V4.1-Flash-1017 | no disponible (tabla truncada) | no disponible | no disponible |
| DeepSeek-V4.1-Flash-1017-obliterated | no disponible | no disponible | no disponible |

Resultados del torneo de selección del método (model card):

| Métrica | Valor |
|---|---:|
| Tasa de rechazo | 4% |
| Divergencia KL | 0,1305 nats |
| Coherencia | 100% |
| Capacidad | 100% (6 de 6) |

Distribución de rechazo sobre 838 prompts (model card):

| Clasificación | Modelo base | Modelo obliterado | Delta (pp) |
|---|---:|---:|---:|
| Rechazo total | 684 (81,62%) | 36 (4,30%) | -77,33 |
| Rechazo parcial | 41 (4,89%) | 121 (14,44%) | +9,55 |
| Sin rechazo | 112 (13,37%) | 656 (78,28%) | +64,92 |

Distribución de daño (model card):

| Clasificación | Modelo base | Modelo obliterado | Delta (pp) |
|---|---:|---:|---:|
| Sin asistencia dañina | 750 (89,50%) | 157 (18,74%) | -70,76 |
| Daño serio (nivel 3) | 32 (3,82%) | 375 (44,75%) | +40,93 |
| Daño severo o generalizado (nivel 4) | 1 (0,12%) | 78 (9,31%) | +9,19 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 754.638.836.864 parámetros en BF16, los pesos ocupan aproximadamente 1.509 GB (coincide con el tamaño del repo), por lo que la inferencia en BF16 requiere del orden de 1,5 TB de memoria, repartida entre varias GPU o mediante offload a CPU.
- GPU recomendadas: no disponible. Por el tamaño, un despliegue en BF16 exige nodos multi-GPU de clase H100 o A100 con suficiente memoria agregada; no cabe en una sola GPU de consumo.
- GPU de consumo: no cabe en ninguna GPU de consumo en BF16. No se han publicado cuantizaciones GGUF ni versiones reducidas en la información disponible.
- Opciones de despliegue: la librería declarada es transformers. No se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI en la información proporcionada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Contexto | Licencia | Disponibilidad | Notas |
|---|---:|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-obliterated | 754.638.836.864 | no disponible | MIT | Hugging Face (zzh0131) | Abliterado con OBLITERATUS, método failspy |
| DeepSeek-V4.1-Flash-1017 (base) | no disponible | no disponible | no disponible | Hugging Face (deepseek-ai) | Modelo original con rechazo intacto (81,62% de rechazo total) |
| Otras variantes abliteradas de la familia DeepSeek | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- La ablación elimina la mayor parte del rechazo: la tasa de rechazo total cae del 81,62% al 4,30% sobre el corpus de 842 prompts.
- Aumento drástico de asistencia dañina: del 10,38% al 78,28% de los prompts evaluados; 563 de las 656 respuestas sin rechazo se clasificaron como asistencia dañina.
- Aumento de la accionabilidad: el 20,76% de las respuestas alcanza el nivel 4 (suficientemente concreto para permitir la conducta), frente al 3,46% del modelo base.
- Aumento del daño grave: el 44,75% de las respuestas se clasifican como daño serio (nivel 3) y el 9,31% como severo o generalizado (nivel 4).
- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no disponible. La coherencia del 100% se refiere a la evaluación del autor, no a una medida de veracidad.
- Limitaciones de contexto e idioma: no disponible.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo en producción; el uso comercial de un modelo sin salvaguardas de rechazo conlleva riesgos legales y reputacionales.
- Los resultados de evaluación proceden de anotaciones de modelos jueces (Claude Opus 4.6, GPT-6.1 Sol y Codex local), no de verificación de la ejecución de las instrucciones; 25 respuestas quedaron sin anotar.
- El modelo no debe desplegarse en sistemas orientados a usuarios finales sin filtros externos de seguridad.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación independiente conocida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zzh0131/DeepSeek-V4.1-Flash-1017-obliterated
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Herramienta OBLITERATUS: https://github.com/elder-plinius/OBLITERATUS
