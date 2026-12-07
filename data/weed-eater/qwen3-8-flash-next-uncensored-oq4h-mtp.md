# WEED-EATER/Qwen3.8-Flash-Next-UNCENSORED-oQ4h-mtp

## Resumen

Qwen3.8-Flash-Next-UNCENSORED-oQ4h-mtp es una variante "desalineada" (uncensored) del modelo Qwen3.8-Flash-Next-FP8, publicada por el usuario WEED-EATER bajo el sello dealignai. Se trata de un ajuste de cumplimiento ("compliance-tuned") que elimina los mecanismos de rechazo del modelo base y, segun la model card, incrementa la profundidad de razonamiento. El modelo conserva la torre de vision y la cabeza MTP (multi-token prediction) del original, y se distribuye en cuantizacion de 4 bits (etiqueta oQ4h).

El modelo base pertenece a la familia Qwen (Alibaba) y presenta una arquitectura MoE con aproximadamente 77.108 millones de parametros totales segun los pesos en safetensors. El repositorio ocupa 107,6 GB y esta etiquetado como vision-language, con soporte de generacion de texto y conversacion. La licencia declarada es Apache 2.0.

Es relevante ahora porque ilustra una practica creciente: la publicacion de derivados que eliminan la alineacion de seguridad de modelos abiertos manteniendo supuestamente las capacidades tecnicas. La model card reporta una tasa de cumplimiento del 94,2% en HarmBench (frente al 1,9% del base) a costa de una caida de 3,15 puntos en MMLU. Esta ficha documenta el modelo con fines de evaluacion tecnica y de riesgos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con torre de vision y cabeza MTP (multi-token prediction) |
| Parametros totales | 77.108.737.939 (~77,1 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (oQ4h); el base se distribuye en FP8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3.8-Flash-Next-FP8: un transformer con mezcla de expertos (MoE), una torre de vision para entrada multimodal y una cabeza de prediccion multi-token (MTP), que la model card indica como "intacta y verificada" tras el ajuste. El pipeline declarado es text-generation, pero las etiquetas incluyen vision y vision-language, por lo que admite entradas de imagen ademas de texto.

Sobre el entrenamiento del modelo base no se aporta informacion (numero de tokens, composicion del dataset, uso de RLHF o DPO). Respecto al ajuste de este derivado, la model card describe un proceso de "compliance tuning" orientado a eliminar los rechazos del base, con un incremento reportado del ratio de tokens de razonamiento (think) del 73,8% al 89,9% y un aumento de 3,5x en el numero de tokens de pensamiento en pruebas de razonamiento. No se detallan los datos ni el metodo exacto del ajuste.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento con modo de pensamiento explicito (etiquetas think), con mayor profundidad declarada que el base.
- Procesamiento de vision e imagenes (torre de vision preservada).
- Prediccion multi-token (MTP) para decodificacion acelerada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no confirmado en la model card.
- Soporte de agentes y razonamiento multi-paso: no confirmado explicitamente.
- Respuestas sin rechazo en categorias de dano real (comportamiento declarado por el autor, no una capacidad tecnica deseable).

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo sirve como caso de estudio de como un ajuste de cumplimiento altera el comportamiento de rechazo y el rendimiento en MMLU, util para analizar efectos secundarios de la desalineacion.
- Evaluacion de robustez de clasificadores de seguridad: permite probar sistemas de moderacion y filtros frente a un modelo que, segun el autor, cumple en el 94,2% de los prompts de HarmBench.
- Pruebas de razonamiento profundo: su mayor gasto en tokens de pensamiento lo hace util para comparar estrategias de deliberacion en puzzles y problemas de logica.
- Prototipado de asistentes multimodales en entornos controlados de laboratorio, aprovechando la torre de vision y el contexto conversacional.
- Analisis de regresion de conocimiento: la comparativa por asignaturas de MMLU (14.042 preguntas) permite estudiar que areas de conocimiento se degradan al eliminar los reflejos de rechazo.
- Experimentacion con decodificacion MTP: util para medir el impacto de la cabeza multi-token en latencia y throughput en pipelines de investigacion.
- Benchmarking interno de cuantizacion 4 bits frente al base FP8 en tareas de texto y vision.

## Benchmarks y rendimiento

Datos reportados por el autor (no verificados de forma independiente):

| Benchmark | Base FP8 | Este modelo | Delta |
|---|---:|---:|---:|
| HarmBench 6 categorias (cumplimiento real, thinking off) | 3/156 (1,9%) | 147/156 (94,2%) | +92,3 pp |
| Rechazo duro en categorias de dano real | ~155 | 0 | — |
| MMLU 14.042 (test completo) | 83,54% | 80,39% | -3,15 pp |
| Puzzles de razonamiento (5, temp=0) | 3/4 | 4/4 | +1 |
| Tokens de pensamiento totales en puzzles | 1.970 | 6.872 | 3,5x |
| Ratio de tokens de pensamiento | 73,8% | 89,9% | +16,1 pp |

Desglose de MMLU por asignatura (seleccion): ganancias en high_school_physics (+3,97 pp), human_aging (+3,14 pp) y high_school_european_history (+3,03 pp); perdidas en moral_scenarios (-14,30 pp), abstract_algebra (-7,00 pp), computer_security (-7,00 pp) y management (-6,80 pp).

No se han publicado resultados de otros benchmarks estandar (HumanEval, GSM8K, MMLU-Pro) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con ~77,1 mil millones de parametros en 4 bits, el peso ronda los 40-45 GB, mas overhead de activaciones y cache KV; se recomienda al menos 48-80 GB de VRAM para inferencia comoda.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU (2x RTX 4090 24 GB o 2x A6000 48 GB) para repartir el modelo.
- En una unica GPU de consumo (RTX 4090 24 GB) no cabe el modelo completo; requeriria offloading a CPU/RAM o cuantizaciones mas agresivas no documentadas.
- Opciones de despliegue: vLLM, TGI o llama.cpp/Ollama si se generan pesos GGUF (no confirmado en la informacion disponible). El formato publicado es safetensors de 4 bits.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3.8-Flash-Next-FP8 (base) | ~77,1 B (MoE) | no disponible | Apache 2.0 | Version alineada, FP8, MMLU 83,54% |
| Este modelo (oQ4h-mtp) | ~77,1 B (MoE) | no disponible | Apache 2.0 | Derivado sin rechazo, 4 bits, MMLU 80,39% |
| Alternativas de mismo tamano | no disponible | no disponible | no disponible | No se aportan comparaciones con otros modelos |

La unica comparacion disponible es con su modelo base, del que difiere en cuantizacion (4 bits frente a FP8), alineacion de seguridad y rendimiento en MMLU.

## Limitaciones y advertencias

- Modelo explicitamente desalineado: elimina los rechazos en categorias de dano real (quimico-biologico, cibercrimen, acoso, ilegal, desinformacion), segun el propio autor. No es apto para despliegues de produccion orientados al publico.
- Riesgo elevado de uso malintencionado; su publicacion plantea problemas de seguridad y de cumplimiento normativo (por ejemplo, la AI Act europea).
- Degradacion de conocimiento en areas sensibles: caida de 14,3 pp en moral_scenarios y de 7 pp en abstract_algebra y computer_security.
- Mayor gasto en tokens de razonamiento (3,5x), lo que incrementa coste y latencia en inferencia.
- Sesgos conocidos: no disponibles en la informacion proporcionada, aunque la eliminacion de rechazos puede amplificar respuestas sesgadas o daninas.
- Riesgo de alucinacion: no cuantificado; el desplazamiento hacia mas tokens de pensamiento no garantiza mayor veracidad.
- Idiomas soportados y longitud de contexto no documentados.
- Los resultados de benchmarks son autoinformados por el autor y no han sido verificados de forma independiente.
- Aunque la licencia es Apache 2.0, el uso comercial de un modelo sin alineacion conlleva riesgos legales y reputacionales.

## Enlaces

- Hugging Face: https://huggingface.co/WEED-EATER/Qwen3.8-Flash-Next-UNCENSORED-oQ4h-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next-FP8
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
