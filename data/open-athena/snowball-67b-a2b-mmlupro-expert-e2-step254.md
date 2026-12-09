# open-athena/Snowball-67B-A2B-MMLUPro-Expert-E2-Step254

## Resumen

Snowball-67B-A2B-MMLUPro-Expert-E2-Step254 es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por open-athena en el marco del proyecto Marin. Se trata del "experto MMLU-Pro" del experimento de transferencia de dos expertos de Marin: un ajuste fino supervisado (SFT) completo del modelo estudiante Snowball B sobre 1.359 trazas correctas de GLM 5.3 para preguntas de MMLU-Pro. El objetivo del experimento es estudiar la transferencia de capacidad de razonamiento desde un modelo profesor (GLM 5.3) hacia un estudiante de 67.000 millones de parámetros totales con 2.000 millones activos por token.

El modelo parte de open-athena/Snowball-67B-A2B-10T-Mixed-RLVR-Sync-Step92, un estudiante ya entrenado con 10 billones de tokens y RLVR mixto. Sobre esa base se aplica un SFT de tres épocas (254 actualizaciones con batch de 16) con el router congelado, lo que da lugar a un especialista en el benchmark MMLU-Pro. El resultado es un incremento notable en MMLU-Pro (del 44,5 al 66,4 en el subconjunto de entrenamiento) manteniendo el rendimiento en otras tareas como GSM8K (93,9) o MATH500 (90,4), aunque con una ligera caída en CruxEval e IFEval.

La relevancia de esta ficha es doble: por un lado, documenta un punto concreto del experimento Marin de destilación y transferencia entre expertos; por otro, sirve como referencia práctica para quienes quieran evaluar el efecto de un SFT especializado sobre un modelo MoE de gran tamaño con licencia Apache 2.0. El modelo se publica con pesos en formato safetensors y un tamaño de repositorio de 134,2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, variante grug_moe del ecosistema Marin |
| Parametros totales | 67.078.882.816 (67,08 mil millones) |
| Parametros activos | 2 mil millones (A2B, segun nomenclatura del modelo) |
| Longitud de contexto | 32.768 tokens (contexto de evaluacion; no se especifica el maximo de entrenamiento) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (shards, config.json, generation_config.json, tokenizer, chat_template.jinja) |

## Arquitectura y entrenamiento

La arquitectura es una mezcla de expertos (MoE) etiquetada como grug_moe dentro del ecosistema Marin, con 67.078.882.816 parámetros totales y 2.000 millones activos por token (denominación A2B). El modelo base es el estudiante Snowball B (open-athena/Snowball-67B-A2B-10T-Mixed-RLVR-Sync-Step92, commit fdc3c3c5), entrenado previamente con 10 billones de tokens y RLVR mixto. El tokenizador y la plantilla de chat son los del modelo B, sin modificaciones.

El ajuste fino de este experto E2 consistió en un SFT completo con optimizador AdamH (betas 0,9/0,95), tasa de aprendizaje 1e-5, 3 % de warmup seguido de decaimiento coseno, 3 épocas (254 actualizaciones con batch de 16), optimizador nuevo y sesgo del router congelado. Se emplearon 32 GPU H100 durante 60,6 horas H100. Los datos de entrenamiento son 1.359 trazas correctas generadas por GLM 5.3 sobre un subconjunto sembrado y proporcional por categoría de 1.606 documentos de test de MMLU-Pro (TIGER-Lab/MMLU-Pro test, commit b189ec76); las etiquetas se re-unieron por pregunta exacta y opciones ordenadas. Los otros 10.426 documentos del test se reservaron como sonda de evaluación (held-out). No se reporta uso de RLHF ni DPO en esta etapa; la innovación principal es el propio diseño del experimento de transferencia entre dos expertos con router congelado.

## Capacidades

- Generación de texto y razonamiento de tipo cadena de pensamiento (thinking mode activado en la evaluación).
- Razonamiento matemático: GSM8K 93,9 y MATH500 90,4 en la evaluación congelada.
- Conocimiento y razonamiento multidisciplinar: MMLU-Pro 64,3 en el conjunto completo y 66,4 en el subconjunto de entrenamiento.
- Razonamiento científico de nivel avanzado: GPQA-D 47,6.
- Ejecución y razonamiento sobre código: CruxEval 54,5 (subconjunto) y 52,9 (held-out), sin entrenamiento específico en esa tarea.
- Seguimiento de instrucciones estrictas: IFEval instruction-strict 80,2.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explícita; el modo thinking y el contexto de 32.768 tokens permiten cadenas de razonamiento largas.
- Capacidades multilingües: no disponible (no se declaran idiomas).
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Evaluación de investigación sobre destilación: el modelo sirve como punto de control para estudiar cómo un SFT especializado sobre trazas de un profesor (GLM 5.3) afecta al rendimiento en MMLU-Pro y en tareas no entrenadas; es adecuado porque el experimento publica comparaciones pareadas y contabilidad de horas GPU.
- Razonamiento matemático en producción controlada: con GSM8K 93,9 y MATH500 90,4, puede emplearse en pipelines de resolución de problemas matemáticos y verificación de resultados, siempre con validación posterior.
- Preguntas de opción múltiple de nivel universitario: su especialización en MMLU-Pro lo hace útil para sistemas de evaluación automática, generación de exámenes y análisis de conocimiento en dominios académicos.
- Generación de cadenas de razonamiento largas: el modo thinking y el contexto de 32.768 tokens permiten tareas que requieren justificar respuestas paso a paso, como tutoría o revisión técnica.
- Investigación sobre MoE y enrutamiento: al mantener el router congelado durante el SFT, es un caso de estudio para analizar cómo se comporta un MoE de 67B con 2B activos al especializarse.
- Reproducción de experimentos de la comunidad Marin: al estar publicados los pesos, la configuración y el informe del experimento, sirve para replicar evaluaciones con Evalchemy y vLLM en clústeres H100.
- Base para ajustes posteriores: al ser un modelo Apache 2.0 con pesos safetensors, puede servir como punto de partida para SFT o cuantización en proyectos que necesiten un MoE de gran tamaño con bajo coste de inferencia por token.

## Benchmarks y rendimiento

Evaluación con evaluador congelado Evalchemy (commit ae362881), vLLM en 8 GPU H100, contexto de 32.768 tokens, límite de generación de 30.720 tokens, thinking activado y muestreo sin semilla a temperatura 1,0. Se compara con el modelo base B cuando el autor lo proporciona.

| Benchmark | Snowball E2 (step 254) | Base B |
|---|---|---|
| MMLU-Pro (subconjunto de entrenamiento) | 66,4 | 44,5 |
| MMLU-Pro (held-out, 10.426 docs) | 64,0 | 44,1 |
| MMLU-Pro (completo) | 64,3 | no disponible |
| CruxEval (subconjunto) | 54,5 | 55,4 |
| CruxEval (held-out) | 52,9 | 57,8 |
| GSM8K | 93,9 | no disponible |
| MATH500 | 90,4 | no disponible |
| GPQA-D | 47,6 | no disponible |
| IFEval instruction-strict | 80,2 | 81,1 |

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en safetensors ocupan 134,2 GB en precisión de entrenamiento; en bf16 se necesita al menos esa cantidad más overhead de activaciones y KV cache, por lo que se requieren varias GPU. Con cuantización a 8 bits se podría reducir a unos 67 GB, y a 4 bits a unos 34 GB, aunque no se publican pesos cuantizados oficiales.
- GPU recomendadas: el autor evaluó con 8 GPU H100 y el entrenamiento usó 32 H100. Para inferencia en bf16 se recomienda un nodo de 8×H100 o 8×A100 80 GB; configuraciones menores requieren cuantización.
- GPU de consumo: no cabe en una sola GPU de consumo en bf16. Con cuantización agresiva (4 bits) podría intentarse en una RTX 4090 de 24 GB, pero no hay soporte oficial documentado para este modelo.
- Opciones de despliegue: vLLM (usado por el autor en la evaluación), y previsiblemente llama.cpp u Ollama tras conversión a GGUF, aunque no se documenta en la información disponible.
- Latencia y throughput: no disponibles. Solo se conoce el coste de entrenamiento (60,6 horas H100 con 32 GPU) y la configuración de evaluación (8×H100, contexto 32.768, generación hasta 30.720 tokens).

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Snowball-67B-A2B-MMLUPro-Expert-E2-Step254 | 67,08 B / 2 B | 32.768 (evaluación) | Apache 2.0 | Hugging Face |
| Snowball-67B-A2B-10T-Mixed-RLVR-Sync-Step92 (base B) | 67,08 B / 2 B | no disponible | Apache 2.0 | Hugging Face |
| Modelos MoE de ~70B con ~2-3B activos de otros proveedores | ~70 B / ~2-3 B | variable | variable | variable |

La comparación con alternativas externas no está disponible en la información proporcionada; el único punto de referencia documentado es el propio modelo base B, frente al cual el experto E2 mejora MMLU-Pro en más de 20 puntos pero retrocede ligeramente en CruxEval e IFEval.

## Limitaciones y advertencias

- El modelo está especializado en MMLU-Pro mediante SFT sobre un subconjunto de test de 1.606 documentos; el subconjunto es "training-is-test", por lo que las métricas de ese subconjunto no son una medida limpia de generalización. La métrica held-out (64,0) es la referencia más fiable.
- Se observa una caída en tareas no entrenadas: CruxEval baja de 55,4 a 54,5 en el subconjunto y de 57,8 a 52,9 en held-out, e IFEval instruction-strict baja de 81,1 a 80,2. Es un indicio de olvido catastrófico parcial.
- No se declaran idiomas soportados; no hay evidencia de capacidades multilingües.
- Riesgo de alucinación: no se documenta ninguna mitigación específica (no se menciona RLHF ni DPO en esta etapa).
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero el autor pide uso seguro, ético y responsable y cumplimiento de la legislación aplicable.
- Los pesos se publican sin cuantizar y el repositorio ocupa 134,2 GB; el despliegue en producción requiere infraestructura multi-GPU o cuantización no oficial.
- El código fuente en S3 fue eliminado el 2026-10-17; la reproducibilidad depende de los pesos publicados y del informe del experimento.
- No hay información sobre tool calling, agentes o visión; no deben asumirse esas capacidades.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/open-athena/Snowball-67B-A2B-MMLUPro-Expert-E2-Step254
- Modelo base: https://huggingface.co/open-athena/Snowball-67B-A2B-10T-Mixed-RLVR-Sync-Step92/tree/fdc3c3c5fff489d3fb04dcbc2387c179b1bf3fab
- Informe del experimento (comentario): https://github.com/marin-community/marin/issues/9984#issuecomment-6144923850
- Issue del experimento: https://github.com/marin-community/marin/issues/9984
- Evaluador Evalchemy (commit): https://github.com/marin-community/evalchemy/commit/ae362881cf53f869a6ad52c8a59fa17343c0b5f8
- Dataset MMLU-Pro (TIGER-Lab): https://huggingface.co/datasets/TIGER-Lab/MMLU-Pro (referencia al commit b189ec76)
