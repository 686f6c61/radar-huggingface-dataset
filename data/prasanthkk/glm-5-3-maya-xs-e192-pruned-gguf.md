# PrasanthKK/GLM-5.3-Maya-XS-E192-Pruned-GGUF

## Resumen

GLM-5.3-Maya-XS-E192-Pruned-GGUF es una derivación experimental de compresión de modelos publicada por el usuario PrasanthKK, basada en la cuantización mixta Maya-XS de Z.AI GLM-5.3 (a su vez derivada de peasantsmith/GLM-5.3-Maya-GGUF). El modelo aplica una poda de expertos (expert pruning) sobre la arquitectura Mixture-of-Experts (MoE) original: reduce los 256 expertos enrutados por bloque a 192, manteniendo 8 expertos activos por token, lo que recorta el tamaño de los pesos en torno a un 22-24 % respecto a la fuente Maya-XS (de 169,99 GB a 131,98 GB en la variante con MTP).

La selección exacta de expertos se recupera de la máscara del proyecto Scantist (GLM-5.3-SLIM-GGUF) y se verifica de forma cruzada contra AutoTrust (GLM-5.3-GGUF-DGX-Spark), con coincidencia total en las 75 capas MoE principales. Se publican dos variantes GGUF en formato `glm-dsa`: una sin bloque de predicción multi-token (noMTP, 78 bloques) y otra que conserva el bloque MTP (79 bloques) para decodificación especulativa.

El interés del release es metodológico: documenta de forma reproducible un pipeline de poda de expertos sobre un MoE de gran escala, con inventario de tensores, sumas de comprobación y mapas de IDs por capa. Es un modelo marcado como experimental y educativo, no una versión optimizada para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con bloque MTP opcional; layout GGUF `glm-dsa` |
| Parametros totales | 562.687.789.632 (metadatos del Hub, pesos completos) |
| Parametros activos | 8 expertos enrutados por token de 192 por bloque (variante podada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: IQ1_S mayoritario en matrices enrutadas, IQ1_M e IQ2_XXS en algunas, mayor precisión en atención y componentes sensibles, routers en F32 |
| Idiomas soportados | no disponible |
| Licencia | glm-5.3-license (etiquetada como `other`) |
| Formato de pesos | GGUF (archivo único; repo de 261,8 GB con ambas variantes) |

Detalle de las dos variantes publicadas:

| Archivo | Expertos enrutados / activos | Bloques | Bytes | Tamano | Ahorro vs Maya-XS |
|---|---:|---:|---:|---:|---:|
| Maya-XS original (4 shards) | 256 / 8 | 79 (incl. MTP) | 169.990.267.456 | 169,990 GB | — |
| Scantist E192 noMTP | 192 / 8 | 78 | 129.822.039.712 | 129,822 GB | 23,63 % |
| Scantist E192 MTP | 192 / 8 | 79 (incl. MTP) | 131.977.270.368 | 131,977 GB | 22,36 % |

## Arquitectura y entrenamiento

El modelo base es un MoE con tres bloques densos seguidos de 75 bloques MoE, más un bloque 78 de draft (MTP). Cada bloque MoE original tiene 256 expertos enrutados; esta versión conserva 192 por bloque. No hubo fine-tuning, fusión de expertos ni recuantización adicional: cada tensor retenido mantiene su codificación Maya-XS original. Las embeddings, la cabeza de salida, las capas densas, la atención, el indexer y los expertos compartidos se copian sin cambios desde Maya-XS.

El proceso de construcción consta de seis pasos documentados: lectura de los cuatro shards de Maya-XS, recuperación de la máscara Scantist mediante fingerprint de filas de router F32 y sesgos de corrección de expertos, verificación cruzada con AutoTrust (14.400 pares capa-experto retenidos y 4.800 eliminados en la intersección, sin discrepancias), copia de los bytes contiguos de gate/up/down de cada experto seleccionado, gestión del bloque MTP y verificación de metadatos y dimensiones. Para el bloque MTP (capa 78), donde Scantist no tiene selección, se aplicó una heurística basada en pesos: ranking por norma L2 de las filas del router y ranking descendente de los sesgos de corrección, suma de rangos con pesos iguales y desempate por ID original.

No se dispone de información sobre el dataset de entrenamiento, número de tokens, composición ni si hubo RLHF/DPO, ya que este release es una compresión del modelo base y no un entrenamiento nuevo. Tampoco se detallan innovaciones de atención más allá de la mención al bloque MTP para decodificación especulativa.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento y respuesta a instrucciones heredados de GLM-5.3 (no verificados en este release).
- Decodificación especulativa mediante el bloque MTP en la variante MTP.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (idiomas no declarados).
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Verificación local limitada: ambas variantes cargan en llama.cpp y responden a un saludo directo con "Hi there! How can I help you today?" seguido de token de fin.

## Casos de uso

- Investigación en compresión de modelos MoE: el release sirve como caso reproducible para estudiar el impacto de podar de 256 a 192 expertos por bloque sobre calidad y tamaño, con inventario de tensores y mapas de IDs incluidos.
- Validación de pipelines de poda de expertos: los scripts y evidencias (mapas Scantist/AutoTrust, solapamiento por capa, checksums) permiten auditar cómo se seleccionan expertos y comparar metodologías de pruning.
- Experimentos con decodificación especulativa: la variante MTP conserva el bloque draft, lo que permite probar aceptación de borradores y throughput en entornos de investigación con llama.cpp.
- Despliegue en hardware de gran memoria unificada: con 129,8 GB (noMTP) o 132 GB (MTP), el modelo cabe en máquinas como Mac Studio M3 Ultra de 256 GB, donde ya se validó la carga.
- Estudio de cuantización mixta extrema: al mantener IQ1_S/IQ1_M/IQ2_XXS en matrices enrutadas y F32 en routers, es útil para analizar el equilibrio entre precisión y tamaño en MoE de gran escala.
- Evaluación comparativa de linajes de poda: al compartir selección con Scantist y AutoTrust (SLIM-E192), permite comparar variantes derivadas de la misma máscara con distintas fuentes de pesos (Maya-XS frente a otras).
- Base para experimentos académicos de eficiencia: el ahorro del 22-24 % en bytes frente a Maya-XS lo hace adecuado como punto de partida para estudios de coste/calidad en inferencia MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que las comprobaciones locales solo cubren integridad de archivos y comportamiento básico en tiempo de ejecución, y que no miden calidad comparativa, aceptación de borradores MTP, throughput sostenido, compatibilidad con Metal, comportamiento en contexto largo ni seguridad. Las puntuaciones publicadas por Scantist pertenecen a su propio GGUF y no son aplicables a este release.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 130 GB para la variante noMTP y 132 GB para la variante MTP, dado que los archivos pesan 129,822 GB y 131,977 GB respectivamente; se necesita memoria adicional para el contexto y buffers de ejecución.
- GPU recomendadas: no disponible en la información proporcionada; no se documentan pruebas en GPU.
- Cabe en consumer GPU: no. El tamaño (más de 129 GB) excede la VRAM de cualquier GPU de consumo actual; requiere hardware de gran memoria unificada o múltiples aceleradores.
- Hardware validado: Mac Studio M3 Ultra con 256 GB de memoria unificada, con llama.cpp 0.7.0 (build 11669, commit `620d2225c`) en CPU.
- Opciones de despliegue: llama.cpp (validado); otras opciones como vLLM, Ollama o TGI no están documentadas en la información disponible.
- Latencia y throughput estimados: no disponible. Solo se registran tiempos de construcción local (92,7 s para noMTP, 53,6 s para MTP) y una pasada forward de un token en CPU con estado oculto sintético para el bloque MTP, sin métricas de rendimiento sostenido.

## Comparativa con modelos similares

| Modelo | Parametros / expertos | Tamano | Contexto | Licencia | Estado |
|---|---|---|---|---|---|
| GLM-5.3-Maya-XS-E192-Pruned (este) | 562,7 B totales; 192/8 expertos por bloque | 129,8-132,0 GB | no disponible | glm-5.3-license | Experimental, educativo |
| Maya-XS (peasantsmith/GLM-5.3-Maya-GGUF) | 256/8 expertos por bloque | 169,99 GB | no disponible | glm-5.3-license (heredada) | Cuantización mixta de referencia |
| Scantist GLM-5.3-SLIM-GGUF | 192/8 expertos por bloque (selección NAS) | no disponible | no disponible | no disponible | Fuente de la máscara de expertos |
| AutoTrust GLM-5.3-GGUF-DGX-Spark | 192/8 expertos por bloque (misma selección SLIM-E192) | no disponible | no disponible | no disponible | Verificación cruzada de selección |

La comparativa se limita a los linajes citados en la model card; no se dispone de datos de rendimiento ni de contexto para establecer comparaciones cuantitativas de calidad.

## Limitaciones y advertencias

- Modelo experimental y educativo: la propia model card lo etiqueta como `experimental` y no recomienda su uso en producción sin evaluación adicional.
- Calidad no medida: no hay benchmarks de calidad, seguridad ni comportamiento en contexto largo; las pruebas locales se limitan a integridad de archivos y un saludo directo.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se ha evaluado específicamente en este release.
- Sesgos conocidos: no disponibles; no se documenta análisis de sesgos.
- Idiomas: no declarados; se desconoce el soporte multilingüe real tras la poda.
- Licencia: glm-5.3-license (etiquetada como `other`); las restricciones para uso comercial deben consultarse en el archivo LICENSE del repositorio, no detallado en la información disponible.
- Poda heurística en el bloque MTP: la selección de 192 expertos del bloque 78 no proviene de Scantist sino de una heurística basada en normas L2 y sesgos, por lo que su calidad es incierta.
- Requisitos de memoria muy altos: más de 129 GB, inviable en GPU de consumo; el despliegue validado es en CPU sobre memoria unificada.
- Compatibilidad no verificada: no se ha probado Metal, GPU ni contexto largo; el comportamiento en otros backends distintos de llama.cpp es desconocido.
- Construcción asistida por IA: la model card indica que el trabajo técnico se realizó con un asistente autónomo, lo que añade un caveat de revisión manual.
- Tamaño por encima del objetivo: ambos builds superan el objetivo inicial de 100 GB declarado por el autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/PrasanthKK/GLM-5.3-Maya-XS-E192-Pruned-GGUF
- Modelo base (Maya-XS): https://huggingface.co/peasantsmith/GLM-5.3-Maya-GGUF
- Modelo original Z.AI GLM-5.3: https://huggingface.co/zai-org/GLM-5.3
- Scantist GLM-5.3-SLIM-GGUF: https://huggingface.co/Scantist/GLM-5.3-SLIM-GGUF#how-it-was-made
- AutoTrust GLM-5.3-GGUF-DGX-Spark: https://huggingface.co/autotrust/GLM-5.3-GGUF-DGX-Spark
- Referencias arXiv citadas en los tags: arxiv:2510.13999, arxiv:2609.30465, arxiv:2609.18916, arxiv:2603.18492, arxiv:2406.11235
