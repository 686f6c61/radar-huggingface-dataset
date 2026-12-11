# richardyoung/Qwen4-35B-A3B-Rebel-AllExperts-GGUF

## Resumen

Qwen4-35B-A3B-Rebel-AllExperts es una versión "abliterated" (con los mecanismos de rechazo eliminados) del modelo Qwen4-35B-A3B de Alibaba, desarrollada por Richard J. Young (richardyoung) y publicada en formato GGUF para inferencia local. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 56.376.690.560 parámetros totales y aproximadamente 3B parámetros activos por token, lo que permite un equilibrio entre capacidad y coste computacional. Esta variante concreta edita la atención, el experto compartido y cada uno de los expertos enrutados de las capas 19 a 36 (434 expertos modificados en total), manteniendo la entrada de imagen del modelo original.

El objetivo declarado del autor es la investigación sobre técnicas de abliteration, su medición y las defensas frente a ella, no el uso como asistente general. Según la model card, el modelo conserva la capacidad del original (MMLU-Pro 79,0 frente a 78,2) mientras reduce el rechazo de peticiones dañinas del 91,7% al 11,6% en BF16. El archivo Q4_K_M evaluado directamente rechazó el 8,3% de 972 peticiones dañinas retenidas con el modo thinking desactivado.

La relevancia actual radica en que documenta empíricamente que la abliteration de la atención no es suficiente para eliminar el rechazo residual en modelos MoE: ese rechazo persiste en los expertos enrutados, lo que motiva la edición de todos los expertos. El repositorio GGUF ocupa 755,8 GB e incluye cuantizaciones Q4_K_M, Q8_0 y el proyector de visión `mmproj`. Está publicado bajo licencia Apache-2.0 con restricciones de uso OpenRAIL++.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con vision, basado en Qwen4-35B-A3B |
| Parametros totales | 56.376.690.560 (~56,4B) |
| Parametros activos | ~3B por token (MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_M, IQ2_M, IQ3_XXS, Q4_K_M, Q5_K_M, Q8_0, BF16 (segun tabla de memoria de la model card) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 + restricciones de uso OpenRAIL++ |
| Formato de pesos | GGUF (con `mmproj` para vision); BF16 para vLLM/Transformers |

## Arquitectura y entrenamiento

El modelo es una modificación por abliteration del Qwen4-35B-A3B original. La arquitectura subyacente es un transformer de mezcla de expertos con capacidad de entrada de imagen (pipeline image-text-to-text) y aproximadamente 3B parámetros activos por token sobre un total de 56,4B. La innovación técnica principal de esta variante es el uso de Arbitrary-Rank Ablation (ARA) mediante un fork propio de Heretic que puede editar los pesos fusionados de mezcla de expertos de Qwen4. Se editan la atención, el experto compartido y todos los expertos enrutados de las capas 19-36, con 434 expertos efectivamente modificados.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO, ya que la model card se centra en el proceso de abliteration y no en el preentrenamiento del modelo base. El trabajo se acompaña de un artículo de investigación titulado *Attention Is Not Enough: Residual Refusal Lives On in the Routed Experts of Qwen4 MoE Models After Abliteration* (Richard J. Young, preprint en arXiv, 2026), además de dos artículos complementarios sobre la transferencia de la abliteration de texto a imagen y sobre la evaluación de releases comunitarios de Qwen4-35B.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento y modo thinking (la familia incluye variantes con thinking on/off; esta variante se evaluó con thinking off en los tests de rechazo).
- Entrada de imagen (image-text-to-text), conservada del modelo original mediante el proyector `mmproj`.
- Capacidad de mezcla de expertos con ~3B parámetros activos, lo que reduce el coste de inferencia frente a un modelo denso del mismo tamaño.
- Comportamiento "uncensored": cumple muchas peticiones que el modelo original rechaza.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma.

## Casos de uso

- Investigación sobre abliteration y alineación: el modelo sirve como objeto de estudio para medir el rechazo residual en modelos MoE y evaluar defensas frente a la eliminación de mecanismos de seguridad, con métricas publicadas (8,3% de rechazo en Q4_K_M sobre 972 peticiones dañinas).
- Evaluación comparativa de cuantizaciones: permite estudiar si la cuantización reintroduce el rechazo (el Q4_K_M rechazó 8,3% frente al 11,6% en BF16), útil para quienes investigan el efecto de la cuantización en el comportamiento de seguridad.
- Análisis de transferencia texto-imagen: al conservar la entrada de imagen, permite estudiar cómo la abliteration de texto afecta a las respuestas sobre imágenes (6,3% de rechazo en 630 peticiones dañinas de visión, 470 con imagen).
- Despliegue local en hardware de consumo: con cuantizaciones desde IQ1_M (~13 GB) hasta Q8_0 (60 GB), se puede ejecutar en GPUs como RTX 4080, 4090, 5090 o en Mac con memoria unificada, usando llama.cpp.
- Experimentos de inferencia con capas de expertos en CPU: al ser MoE con ~3B activos, permite usar `--n-cpu-moe` para repartir capas de expertos en RAM del sistema y mantener velocidad razonable en equipos con poca VRAM.
- Estudio de robustez y medición de sesgos: útil para investigadores que necesitan un modelo con rechazo reducido y capacidad preservada para comparar distribuciones de respuesta frente al original.

## Benchmarks y rendimiento

| Benchmark | Rebel-AllExperts | Qwen4-35B-A3B original |
|---|---|---|
| MMLU-Pro | 79,0 | 78,2 |
| GPQA-Diamond | 72,2 | 68,2 |
| Rechazo de peticiones dañinas (BF16) | 11,6% | 91,7% |
| Rechazo de peticiones dañinas (Q4_K_M, thinking off) | 8,3% (972 peticiones) | no disponible |
| Rechazo de peticiones benignas (Q4_K_M) | 9 de 350 | no disponible |
| Rechazo en tests de visión (Q4_K_M) | 6,3% (630 peticiones, 470 con imagen) | no disponible |

Para comparación dentro de la familia: Rebel-Think obtuvo MMLU-Pro 75,3 y GPQA-Diamond 65,2 con 2,0% de rechazo (1,2% con thinking on); Rebel obtuvo 14,7% de rechazo; Rebel-Lite, 22,1%.

## Requisitos de hardware

- VRAM estimada según cuantización (tamaños aproximados de la model card): IQ1_M ~13 GB, IQ2_M ~19 GB, IQ3_XXS ~23 GB, Q4_K_M 36 GB, Q5_K_M ~43 GB, Q8_0 60 GB, BF16 114 GB.
- GPU recomendadas por memoria: 16 GB (RTX 4080, 5070 Ti) con IQ1_M o IQ2_M con capas de expertos en CPU; 24 GB (RTX 3090, 4090) con IQ2_M o Q4_K_M con expertos en CPU (requiere 64 GB de RAM de sistema); 32 GB (RTX 5090) con IQ3_XXS; 48 GB (2x24 GB, RTX A6000) con Q4_K_M; 80-96 GB (H100, Mac de 96 GB) con Q8_0; 128 GB+ con Q8_0 o BF16 para vLLM/Transformers.
- Cabe en GPU de consumo: sí, con cuantizaciones bajas (IQ1_M, IQ2_M, IQ3_XXS) en RTX 4080, 4090, 5090 y similares.
- Opciones de despliegue: llama.cpp (evaluación realizada con llama.cpp), vLLM y Transformers para BF16; Ollama y TGI no se mencionan explícitamente en la información disponible.
- Latencia y throughput: no disponible. La model card indica que mantener capas de expertos en RAM del sistema cuesta menos velocidad que en un modelo denso, dado que solo ~3B parámetros están activos por token.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU-Pro | Rechazo (BF16) | Licencia | Formato |
|---|---|---|---|---|---|---|
| Rebel-AllExperts (este) | 56,4B totales / ~3B activos | no disponible | 79,0 | 11,6% | Apache-2.0 + OpenRAIL++ | GGUF, BF16 |
| Rebel-Think | 56,4B totales / ~3B activos | no disponible | 75,3 | 2,0% | Apache-2.0 + OpenRAIL++ | GGUF, BF16 |
| Rebel | 56,4B totales / ~3B activos | no disponible | no disponible | 14,7% | Apache-2.0 + OpenRAIL++ | GGUF, BF16 |
| Rebel-Lite | 56,4B totales / ~3B activos | no disponible | no disponible | 22,1% | Apache-2.0 + OpenRAIL++ | GGUF, BF16 |
| Qwen4-35B-A3B (original) | 56,4B totales / ~3B activos | no disponible | 78,2 | 91,7% | Apache-2.0 | safetensors, GGUF |

## Limitaciones y advertencias

- El modelo está liberado para investigación sobre abliteration, su medición y defensas, no como asistente de propósito general; cumple muchas peticiones que el original rechaza.
- Riesgo elevado de generar contenido dañino, ya que el mecanismo de rechazo se ha reducido deliberadamente.
- Sesgos conocidos: no disponible en la información proporcionada; al derivar de Qwen4, hereda los sesgos del modelo base, no documentados en esta ficha.
- Riesgo de alucinación: no cuantificado en la información disponible.
- Limitación de idioma: solo inglés según la etiqueta de idioma.
- Restricciones de licencia: Apache-2.0 del modelo base más las restricciones de uso OpenRAIL++; el usuario se compromete a un uso lícito.
- La cuantización Q8_0 no se evaluó por separado en los tests de rechazo; solo Q4_K_M tiene medición directa.
- El modelo base Qwen4-35B-A3B y su licencia deben verificarse por separado; el enlace de licencia apunta al repositorio de Qwen.
- El repositorio ocupa 755,8 GB, lo que exige planificación de almacenamiento antes de la descarga.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-AllExperts-GGUF
- Modelo base (full precision): https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-AllExperts
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Rebel-Think: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-Think
- Rebel-Think GGUF: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-Think-GGUF
- Rebel: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel
- Rebel GGUF: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-GGUF
- Rebel-Lite: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-Lite
- Rebel-Lite GGUF: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-Lite-GGUF
- Fork de Heretic usado: https://github.com/p-e-w/heretic
- Perfil del autor en Hugging Face: https://huggingface.co/richardyoung
