# strangelab/byline-9b-humanizer

## Resumen

Byline-9B Humanizer es un modelo de lenguaje de 8.953.803.264 parámetros (aproximadamente 8,95 mil millones) desarrollado por el usuario strangelab, especializado en una tarea muy concreta: reescribir borradores generados por IA y notas factuales en prosa natural en inglés, eliminando los patrones estilísticos típicos de los modelos ("slop") sin alterar los hechos. Se trata de un ajuste fino (finetune) del modelo base Qwen/Qwen3.5-9B, por lo que hereda la arquitectura transformer de la familia Qwen3.5, aunque la model card no detalla la arquitectura interna ni la longitud de contexto del modelo base.

El modelo está orientado a tres dominios concretos: explicaciones científicas y técnicas, resúmenes de noticias y política, y ensayos o periodismo. Su propuesta de valor es la preservación de hechos: según la model card, mantiene números, matices (hedges), calificaciones y cadenas literales mientras reescribe el texto con cadencia humana. El autor publica comparativas ciegas frente a Smaug-Humanizer (12B), Cadence-9B (9B) y el Qwen3.5-9B original, con resultados favorables en la mayoría de los casos evaluados.

La relevancia actual del modelo radica en su enfoque en el "anti-slop": reducir la huella estilística detectable de la IA en textos de no ficción. Se distribuye con licencia Apache 2.0 y cuenta con versiones cuantizadas GGUF (Q4_K_M de 5,68 GB y Q8_0 de 9,53 GB) para su ejecución local con llama.cpp, Ollama y LM Studio, además de soporte para vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (hereda la de Qwen/Qwen3.5-9B; detalles internos no disponibles) |
| Parametros totales | 8.953.803.264 (aproximadamente 8,95 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (5,68 GB) y Q8_0 (9,53 GB); pesos safetensors en precision original |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers) y GGUF (llama.cpp, Ollama, LM Studio) |

## Arquitectura y entrenamiento

La model card no proporciona detalles sobre la arquitectura interna ni sobre el proceso de entrenamiento. Se sabe que es un finetune del modelo Qwen/Qwen3.5-9B (relación declarada como finetune en los metadatos), de aproximadamente 8,95 mil millones de parámetros, y que la librería de referencia es transformers con pipeline de text-generation. El repositorio ocupa 17,9 GB, coherente con pesos en precisión de 16 bits para un modelo de este tamaño.

El autor menciona que el modelo fue ajustado específicamente para la tarea de humanización de texto y reescritura con preservación de hechos, y cita evaluaciones ciegas sobre conjuntos de casos no vistos (100 casos y 800 juicios ciegos con orden invertido) frente a modelos comparables. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. Tampoco se detallan innovaciones técnicas como decodificación especulativa o atención lineal. Las etiquetas del modelo incluyen referencias a "cadence-9b" y "smaug-humanizer", lo que sugiere que el entrenamiento se orientó a superar a esos modelos en las métricas descritas.

## Capacidades

- Reescritura de textos generados por IA para eliminar patrones estilísticos artificiales (lo que el autor denomina "slop"), con una puntuación de Slop Index de 2,88 frente a 16,25 del texto de entrada.
- Transformación de notas en viñetas a prosa estructurada en varios párrafos, preservando matices, cifras y calificaciones.
- Preservación de hechos: la model card reporta un 95,0 % de retención de números, un 98,8 % de retención de disposición y 35/35 cadenas literales conservadas en las pruebas.
- Estilo de escritura orientado a no ficción: explicaciones científicas y técnicas, resúmenes de noticias y política, y ensayos o periodismo.
- Generación de texto conversacional en inglés.
- Soporte de ejecución local mediante GGUF (llama.cpp, Ollama, LM Studio) y despliegue con vLLM.
- Estabilidad en prompts largos cuantizados: la model card reporta 0/20 cambios de idioma y 0/20 caracteres Unicode invisibles en pruebas con Q4_K_M y Q8_0 de hasta 1.020 palabras.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, agentes, visión, audio ni modo de razonamiento (thinking).

## Casos de uso

- Edición de borradores generados por IA en redacciones: el modelo reescribe textos periodísticos o de divulgación para eliminar la cadencia robótica y el relleno, manteniendo nombres, cifras y atribuciones, como ilustra el ejemplo de la noticia sobre Jimmy Kimmel y Carson Daly.
- Conversión de notas de investigación en prosa divulgativa: a partir de viñetas científicas en tercera persona, genera párrafos coherentes que conservan los matices ("suggests" frente a "indicates") y las cifras, adecuado para blogs de ciencia y notas de prensa.
- Preparación de resúmenes de política y actualidad: transforma borradores densos en briefs legibles para boletines, preservando calificaciones y fuentes citadas.
- Reescritura de documentación técnica: convierte notas técnicas o listas de especificaciones en párrafos claros para manuales y guías, con bajo riesgo de alterar valores numéricos gracias a su tasa de retención de números del 95 %.
- Humanización de contenido para publicación: reduce la huella estilística de IA en ensayos y artículos antes de su publicación, con una tasa de copia cercana del 0,0 % según la model card.
- Ejecución local en flujos de edición: con la cuantización Q4_K_M de 5,68 GB, puede desplegarse en un portátil o estación de trabajo con GPU de consumo para procesar borradores sin enviar contenido a servicios externos.
- Evaluación y control de calidad editorial: el modelo puede emplearse para auditar textos generados por otros modelos y detectar relleno o pérdida de matices antes de la revisión humana.

## Benchmarks y rendimiento

Los datos proceden de la model card del autor y consisten en comparaciones ciegas con orden invertido sobre 100 casos no vistos (800 juicios), además de métricas deterministas. No son resultados de benchmarks académicos estándar como MMLU o HumanEval.

| Evaluacion | Resultado |
|---|---|
| Frente a abacusai/Smaug-Humanizer (12B) | 88-4-0 global (95,7 %); 93-0 en voz; -72 % errores graves (22 frente a 79) |
| Frente a abhisheke203/cadence-9b (9B) | 77-12-0 global (86,5 %); 92-0 en voz; -50 % errores graves (26 frente a 52) |
| Frente a Qwen/Qwen3.5-9B original (prompt estricto) | 69-15-0 global (82,1 %); 87-3 en voz; menos errores graves (26 frente a 31) |
| Slop Index determinista (entrada 16,25; humano pre-2022 2,47) | 2,88 (-82 % frente a la entrada; Cadence-9B 3,65; Smaug-12B 5,21; Qwen original 11,29) |
| Tasa de copia cercana / numeros / disposicion / cadenas literales | 0,0 % copia cercana; 95,0 % numeros; 98,8 % disposicion; 35/35 literales |
| Estabilidad en prompts largos cuantizados (Q4_K_M y Q8_0, hasta 1.020 palabras) | 0/20 cambios de idioma; 0/20 Unicode invisible; 35/35 literales conservados |
| Tareas notas-a-prosa (16 tareas retenidas) | 16-0 frente a Cadence-9B y Smaug-12B; 0/16 errores graves |
| Explicaciones cientificas no vistas | 36-0 frente a Smaug-12B; 32-3 frente a Cadence-9B |

No se han publicado resultados de benchmarks academicos estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 18 GB en precision de 16 bits (pesos safetensors), unos 9,53 GB con la cuantizacion Q8_0 y unos 5,68 GB con Q4_K_M.
- GPU recomendadas: A100 o H100 para precision completa y despliegues de alto rendimiento; RTX 4090 (24 GB) para precision de 16 bits o Q8_0; GPU de consumo con 8 GB o mas para Q4_K_M.
- Cabe en GPU de consumo: si, con Q4_K_M en tarjetas de 8 GB o superiores (por ejemplo, RTX 3060 Ti, RTX 4060, RTX 4070) y con Q8_0 en tarjetas de 12 GB o superiores.
- Opciones de despliegue: transformers, vLLM, llama.cpp, Ollama y LM Studio; los archivos GGUF estan disponibles en el repositorio strangelab/byline-9b-humanizer-GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relativo (segun model card) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Byline-9B Humanizer | 8,95B | no disponible | Slop Index 2,88; 88-4-0 frente a Smaug-12B; 77-12-0 frente a Cadence-9B | apache-2.0 | Hugging Face, GGUF |
| abacusai/Smaug-Humanizer | 12B | no disponible | 79 errores graves; Slop Index 5,21 | no disponible | Hugging Face |
| abhisheke203/cadence-9b | 9B | no disponible | 52 errores graves; Slop Index 3,65 | no disponible | Hugging Face |
| Qwen/Qwen3.5-9B (original) | 8,95B | no disponible | Slop Index 11,29; 31 errores graves | no disponible | Hugging Face |

## Limitaciones y advertencias

- El modelo solo esta entrenado y documentado para ingles; no se garantiza un comportamiento correcto en castellano ni en otros idiomas.
- Es un modelo especializado en reescritura y humanizacion; no esta disenado para generacion general, razonamiento complejo, codigo, matematicas ni tareas de agentes.
- La model card advierte que, al editar pasajes densos, deben verificarse nombres, numeros y calificaciones contra la fuente original: existe riesgo de error factual o de omision.
- Las metricas de rendimiento proceden del propio autor (comparaciones ciegas y Slop Index determinista), no de evaluaciones academicas independientes; deben interpretarse con cautela.
- No se documentan sesgos conocidos ni limitaciones de contexto especificas; al ser un finetune de Qwen3.5-9B, podria heredar sesgos del modelo base, pero no hay datos al respecto.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-9B debe verificarse por si tuviera condiciones adicionales.
- El repositorio registra 0 descargas y 0 me gusta en el momento de la consulta, y fue creado en diciembre de 2026; se trata de un modelo muy reciente y poco validado por la comunidad.
- No se dispone de informacion sobre la longitud de contexto efectiva, lo que limita la planificacion de despliegues con documentos largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/strangelab/byline-9b-humanizer
- Repositorio GGUF: https://huggingface.co/strangelab/byline-9b-humanizer-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelo comparable Smaug-Humanizer: https://huggingface.co/abacusai/Smaug-Humanizer
- Modelo comparable Cadence-9B: https://huggingface.co/abhisheke203/cadence-9b
