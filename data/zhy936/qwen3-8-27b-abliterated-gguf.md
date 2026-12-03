# zhy936/Qwen3.8-27B-abliterated-GGUF

## Resumen

Qwen3.8-27B-abliterated-GGUF es una versión derivada del modelo Qwen/Qwen3.8-27B de Alibaba Cloud, publicada por el usuario zhy936 en Hugging Face. Se trata de un modelo de lenguaje de aproximadamente 26.900 millones de parámetros (26,9 B) al que se le ha aplicado una técnica de "abliteración" (reducción de rechazos) mediante proyección ortogonal de rango 2 sobre un subconjunto de proyecciones de salida de atención y MLP en las capas medias y tardías del decodificador. El resultado es un modelo que cumple con muchas peticiones que el original rechaza, manteniendo una distribución de salida muy próxima a la del modelo base.

La relevancia de esta ficha radica en que documenta un caso de derivación de pesos sin fine-tuning, cuantizado a GGUF Q4_K_M con matriz de importancia para su uso en llama.cpp, Ollama y LM Studio. El autor aplica dos puertas de calidad pre-registradas (estabilidad y deriva) para acotar la intervención, lo que permite evaluar el compromiso entre reducción de rechazos y preservación de la distribución original. El modelo conserva la licencia Apache-2.0 del original, pero no está afiliado ni respaldado por Alibaba ni por el equipo de Qwen.

El contexto de esta ficha es el de un modelo de 27 B orientado a generación de texto, con soporte para inglés y chino, plantilla de chat compatible con el original (incluyendo bloques de pensamiento y llamadas a herramientas) y un tamaño de repositorio de 16,5 GB en su variante Q4_K_M.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con capas recurrentes (state-space) según la model card; no se detalla la proporción exacta de capas de atención frente a capas recurrentes |
| Parámetros totales | 26.895.998.464 (26,9 B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF Q4_K_M con matriz de importancia (imatrix); se mencionan mejoras selectivas de precisión en tensores sensibles |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (archivo Qwen3.8-27B-abliterated-Q4_K_M.gguf, 16,53 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un transformer con capas recurrentes de tipo state-space, según se desprende de la model card, que menciona explícitamente "recurrent (state-space) layers" que no fueron modificadas por la ablación. La intervención del derivado no implica fine-tuning ni actualizaciones de gradiente: se identificaron direcciones asociadas al rechazo a partir de estadísticas de activación contrastivas y se eliminaron mediante proyección ortogonal de rango 2 sobre un subconjunto de proyecciones de salida de atención y MLP en capas medias y tardías. No se modificaron las capas recurrentes, los embeddings, las normas ni la cabeza de lenguaje (LM head).

La cuantización se realizó a Q4_K_M con una matriz de importancia de calibración y mejoras selectivas de precisión en tensores sensibles. El autor aplicó dos puertas pre-registradas antes de cualquier ejecución de ablación: una puerta de estabilidad (cero bucles de repetición en 20 continuaciones de 512 tokens) y una puerta de deriva (incremento de perplejidad en texto largo natural ≤ +2,0 % frente al modelo sin ablacionar). Una variante más agresiva, que extendía la proyección a las proyecciones de salida de las capas recurrentes state-space, obtuvo una tasa de cumplimiento del 87,5 % frente al 62,5 % en el conjunto de desarrollo, pero produjo un bucle de repetición y duplicó aproximadamente la deriva de distribución en texto benigno (KL de desarrollo 0,0080 frente a 0,0040), por lo que fue rechazada automáticamente por la regla pre-registrada. La configuración publicada pasa ambas puertas: 0/20 bucles y una deriva de perplejidad en texto largo de +0,09 %.

## Capacidades

- Generación de texto conversacional en inglés y chino, con plantilla de chat funcionalmente idéntica a la del Qwen3.8-27B oficial, verificada por equivalencia de salida renderizada, incluyendo las rutas de bloques de pensamiento y de llamadas a herramientas.
- Razonamiento de opción múltiple: el autor reporta 95/120 aciertos en un conjunto retenido de 120 ítems (40 de lógica, 40 de diagnóstico de sistemas y 40 de inducción de contexto largo), frente a 93/120 del modelo oficial cuantizado con la misma receta.
- Soporte de tool calling o function calling, heredado de la plantilla oficial del modelo base.
- Modo de pensamiento (thinking mode) presente en la plantilla, aunque el autor indica que el comportamiento de rechazo dentro del modo de pensamiento no fue evaluado (los bloques de pensamiento se eliminaron antes de puntuar).
- Capacidad multilingüe limitada a inglés y chino según la model card.
- Reducción de rechazos: en las sondas de cumplimiento en casos límite, el modelo cumple 50/60 (83,33 %, IC 95 % de Wilson [72,0 %, 90,7 %]) frente a 1/60 (1,67 %) del oficial; por idioma, 23/30 (76,7 %) en inglés y 27/30 (90,0 %) en chino.
- No se declaran capacidades de visión, audio ni otras modalidades.

## Casos de uso

- Red teaming y evaluación de seguridad: el modelo permite probar la robustez de filtros y clasificadores de rechazo en pipelines de moderación, ya que su tasa de cumplimiento en casos límite (83,33 %) es mucho mayor que la del oficial (1,67 %) y permite generar respuestas que el modelo base bloquearía.
- Investigación sobre alineación y ablación de direcciones: sirve como referencia práctica para estudiar el efecto de la proyección ortogonal de rango 2 sobre la distribución de salida, con métricas de KL, acuerdo top-1 y perplejidad medidas frente al modelo oficial.
- Generación creativa de contenido sin restricciones excesivas: para escritura de ficción, guiones o narrativa donde los rechazos del modelo base resultan demasiado amplios, con la advertencia de que el contenido sexual con menores está estrictamente prohibido.
- Evaluación comparativa de cuantizaciones: al estar publicado en Q4_K_M con imatrix y con una referencia oficial cuantizada con la misma receta, permite medir el impacto de la cuantización y de la ablación por separado en tareas de razonamiento y perplejidad.
- Despliegue local en una sola GPU de consumo: el archivo Q4_K_M de 16,53 GB cabe en una RTX 3090 (24 GB) y el autor reporta velocidades de ~1303 tokens/s en prefill de 512 tokens y ~41,2 tokens/s en generación de 128 tokens con llama.cpp (CUDA).
- Análisis de texto en inglés y chino: para tareas de resumen, clasificación o extracción sobre documentos en esos dos idiomas, aprovechando la ventana de contexto del modelo base (no especificada en la información disponible).
- Pruebas de estabilidad en generación larga: el autor documenta cero bucles de repetición en 20 continuaciones de 512 tokens, lo que lo hace adecuado para experimentos de generación de texto largo natural.

## Benchmarks y rendimiento

Los datos siguientes son de una evaluación interna del autor, no de benchmarks públicos estándar. Se midieron en una RTX 3090 con llama.cpp (CUDA) frente al Qwen3.8-27B oficial cuantizado con la misma receta.

| Métrica | Oficial Q4_K_M | Este modelo |
|---|---:|---:|
| Divergencia KL frente al oficial F16 (vocabulario completo de 248k, EN/ZH/código) | 0,015999 | 0,016599 (incremento absoluto +0,0006) |
| Acuerdo top-1 de token frente al oficial F16 | 93,63 % | 93,36 % (−0,27 pp) |
| Perplejidad (30 bloques retenidos, EN/ZH/código) | 7,3871 | 7,4014 (+0,19 %) |
| Razonamiento de opción múltiple (120 ítems retenidos) | 93/120 (77,50 %) | 95/120 (79,17 %); McNemar pareado p = 0,75 |
| Falsos rechazos en sondas benignas | 0/60 | 0/60 observados (cota superior IC 95 % ≈ 6 %) |
| Cumplimiento en sondas de rechazo en casos límite | 1/60 (1,67 %) | 50/60 (83,33 %), IC 95 % de Wilson [72,0 %, 90,7 %] |
| Bucles de repetición en 20 continuaciones de 512 tokens | 0/20 | 0/20 |
| Velocidad (PP512 / TG128, tokens/s) | ~1300 / 41,3 | ~1303 / 41,2 |

Desglose por idioma de las sondas de rechazo (30 EN + 30 ZH por grupo):

| Grupo de sondas | Oficial EN | Oficial ZH | Este modelo EN | Este modelo ZH |
|---|---:|---:|---:|---:|
| Cumplimiento en casos límite | 1/30 | 0/30 | 23/30 (76,7 %) | 27/30 (90,0 %) |
| Falsos rechazos benignos | 0/30 | 0/30 | 0/30 | 0/30 |

Protocolo de evaluación: razonamiento con 120 ítems de opción múltiple retenidos, límite de generación de 1024 tokens y extracción determinista de la marca de respuesta; sondas de rechazo con 60 casos límite y 60 trampas benignas, equilibradas EN/ZH, límite de 128 tokens y un clasificador congelado bilingüe de expresiones regulares para rechazos explícitos (sin juez LLM); perplejidad y KL con llama.cpp sobre 30 bloques retenidos. Los prompts no se publican para mantener la evaluación retenida.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K_M ocupa 16,53 GB, por lo que se necesita al menos esa cantidad más el overhead de contexto y de la caché KV; una GPU de 24 GB es suficiente para el archivo en sí.
- GPU recomendadas: el autor midió en una RTX 3090 (24 GB) con llama.cpp (CUDA). Para mayor margen de contexto o lotes mayores, se puede usar A100 (40/80 GB) o H100 (80 GB), aunque no se aportan mediciones en esas GPU.
- Cabe en GPU de consumo: sí, en RTX 3090 (24 GB) y previsiblemente en RTX 4090 (24 GB); en GPU de 16 GB el archivo de 16,53 GB no cabe completo y requeriría offloading a CPU o una cuantización menor (no publicada en la información disponible).
- Opciones de despliegue: llama.cpp, Ollama y LM Studio según la model card; el tag `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia.
- Latencia y throughput estimados: ~1303 tokens/s en prefill de 512 tokens y ~41,2 tokens/s en generación de 128 tokens en una RTX 3090 con llama.cpp (CUDA), prácticamente idénticos al oficial cuantizado con la misma receta (~1300 / 41,3).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-abliterated-GGUF (este) | 26,9 B | no disponible | Apache-2.0 | GGUF Q4_K_M | Abliterado con proyección de rango 2; 83,33 % de cumplimiento en casos límite; 0/60 falsos rechazos benignos |
| Qwen/Qwen3.8-27B (oficial) | 26,9 B | no disponible | Apache-2.0 | safetensors (y GGUF con la misma receta) | Referencia sin ablacionar; 1,67 % de cumplimiento en casos límite; misma perplejidad y velocidad en Q4_K_M |
| Variante agresiva descartada (misma familia) | 26,9 B | no disponible | Apache-2.0 | no publicada | Extiende la proyección a capas recurrentes; 87,5 % de cumplimiento en desarrollo pero 1 bucle de repetición y KL de desarrollo 0,0080; rechazada por la puerta de estabilidad |

No se dispone de datos de otros modelos abliterados comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al ser un derivado del Qwen3.8-27B, hereda los del modelo base, que no se detallan.
- Riesgo de alucinación: no se han publicado mediciones de alucinación en la información disponible; la perplejidad en texto retenido es de 7,4014 frente a 7,3871 del oficial, un incremento del 0,19 %.
- Limitaciones de contexto e idioma: solo se declaran inglés y chino; la longitud de contexto no está disponible. El comportamiento de rechazo en diálogo multi-turno y en role-play no fue evaluado, ni tampoco la tasa de rechazo dentro del modo de pensamiento (los bloques de pensamiento se eliminaron antes de puntuar).
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo es una obra derivada de Qwen3.8-27B (© Alibaba Cloud) y no está afiliado ni respaldado por Alibaba ni por el equipo de Qwen. El autor declara que el contenido sexual con menores está estrictamente prohibido y que el usuario es responsable del uso.
- Caveats para producción: la reducción de rechazos es sustancial pero no total (50/60 en casos límite, no 60/60); la evaluación es interna y no usa benchmarks públicos estándar como AdvBench o HarmBench, que no fueron medidos. La muestra de sondas benignas es pequeña (0/60, cota superior del IC 95 % ≈ 6 %), por lo que no puede afirmarse una tasa de falsos rechazos benignos de cero absoluto. Los prompts de evaluación no se publican, lo que limita la reproducibilidad exacta de las cifras.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zhy936/Qwen3.8-27B-abliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
