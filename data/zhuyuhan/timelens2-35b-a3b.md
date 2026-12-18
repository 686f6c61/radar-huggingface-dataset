# ZhuYuhan/TimeLens2-35B-A3B

## Resumen

TimeLens2-35B-A3B es un modelo de grounding temporal de vídeo desarrollado por ZhuYuhan, obtenido mediante fine-tuning de Qwen/Qwen3.6-35B-A3B. Dada una secuencia de vídeo y una consulta en lenguaje natural, el modelo predice los intervalos temporales relevantes expresados en segundos. Es el modelo asociado al artículo TimeLens2, aceptado en ICLR 2027, y se publica bajo licencia Apache 2.0.

El modelo emplea la arquitectura qwen3_5_moe de su base (un transformer de mezcla de expertos) con 35.107.181.936 parámetros totales según los metadatos del Hub; el número de parámetros activos no está disponible en la información proporcionada. Su pipeline es video-text-to-text y está orientado específicamente a tareas de localización temporal en vídeo (moment retrieval), un problema distinto de la generación de texto o la descripción genérica de vídeo.

Su relevancia actual radica en que aborda el grounding temporal con un modelo de tamaño medio-grande y licencia permisiva, con resultados publicados en siete benchmarks (Charades-STA, ActivityNet Captions, QVHighlights, VUE-TR, VUE-TR-v2, MomentSeeker y Ego4D-NLQ-v2) y una media no ponderada de 50,39 mIoU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5_moe (transformer MoE, segun tag del Hub) |
| Parametros totales | 35.107.181.936 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo se construye como un fine-tuning de Qwen/Qwen3.6-35B-A3B, etiquetado en el Hub como qwen3_5_moe, lo que indica una arquitectura de mezcla de expertos dentro de la familia Qwen3. La información disponible no detalla el número de expertos, el número de parámetros activos por token, la longitud de contexto ni la configuración de atención. Tampoco se especifican los datos de entrenamiento, el número de tokens, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación técnica destacada es la tarea en sí: el modelo recibe vídeo y texto y produce intervalos temporales en segundos, es decir, una salida estructurada de localización temporal en lugar de texto libre. La model card remite al repositorio oficial de TimeLens2 para el procedimiento de inferencia y evaluación, lo que sugiere que el formato exacto de entrada y salida y el pipeline de evaluación están definidos en ese código y no en la model card.

## Capacidades

- Grounding temporal de vídeo: localiza intervalos en segundos a partir de una consulta textual.
- Entrada multimodal vídeo-texto (pipeline video-text-to-text, tag image-text-to-text).
- Salida estructurada de marcas temporales, adecuada para tareas de moment retrieval.
- Evaluación publicada en siete benchmarks de localización temporal en vídeo.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; el Hub no declara idiomas.
- Modo thinking, visión de imagen fija, audio: no disponible en la información proporcionada.

## Casos de uso

- Búsqueda de momentos en vídeo: dado un vídeo largo y una consulta como "el momento en que el presentador muestra el gráfico", el modelo devuelve el intervalo temporal en segundos, lo que permite indexar y recuperar fragmentos concretos sin transcripción previa.
- Edición y montaje automatizado: a partir de una descripción textual, el modelo localiza el fragmento relevante para generar clips o cortes preliminares en un pipeline de postproducción.
- Análisis de vídeo egocéntrico: con benchmarks como Ego4D-NLQ-v2, el modelo puede aplicarse a la localización de acciones en grabaciones en primera persona para estudios de comportamiento o revisión de tareas.
- Moderación y auditoría de contenido: localizar en un vídeo el intervalo donde aparece un evento descrito por el usuario, facilitando la revisión humana sobre marcas temporales concretas en lugar de sobre el vídeo completo.
- Anotación asistida de datasets: el modelo propone intervalos temporales para consultas dadas, que anotadores humanos revisan y corrigen, reduciendo el coste de construir datasets de grounding temporal.
- Sistemas de preguntas y respuestas sobre vídeo: combinado con un módulo de descripción o VQA, el grounding temporal permite responder "cuándo" ocurre un evento y acotar la evidencia a un fragmento concreto.
- Publicidad y análisis de audiencia: localizar en material audiovisual los tramos donde se menciona o muestra un producto descrito en texto, para medir presencia y duración.

## Benchmarks y rendimiento

Resultados publicados en la model card (mIoU en porcentaje). Los dos benchmarks VUE usan los subconjuntos de vídeo disponible; la media es la media no ponderada de los siete benchmarks.

| Benchmark | mIoU (%) |
|---|---:|
| Charades-STA | 60,73 |
| ActivityNet Captions | 63,34 |
| QVHighlights | 70,53 |
| VUE-TR | 51,85 |
| VUE-TR-v2 | 51,90 |
| MomentSeeker | 30,79 |
| Ego4D-NLQ-v2 | 23,61 |
| Media | 50,39 |

No se han publicado en la información disponible resultados comparativos frente a otros modelos en estos benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia de tamaño, el repositorio ocupa 70,2 GB en safetensors, lo que corresponde a pesos en precisión de 16 bits para 35,1 mil millones de parámetros; la VRAM necesaria dependerá de la cuantización y de si se cargan todos los expertos.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible; con 35,1B parámetros totales y 70,2 GB de pesos en el repo, la inferencia en GPU de consumo exigiría cuantización, cuyos formatos no están documentados en la información disponible.
- Opciones de despliegue: transformers (librería declarada), endpoints compatibles según el tag endpoints_compatible del Hub. El procedimiento oficial de inferencia y evaluación se describe en el repositorio de GitHub de TimeLens2. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de modelos comparables de grounding temporal de vídeo (parámetros, contexto, rendimiento, licencia y disponibilidad) para construir una comparativa fiable.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TimeLens2-35B-A3B | 35.107.181.936 totales (activos no disponibles) | no disponible | Media 50,39 mIoU en 7 benchmarks | apache-2.0 | Hugging Face (ZhuYuhan/TimeLens2-35B-A3B) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no evaluado en la información disponible; al tratarse de un modelo de grounding temporal, los errores se manifiestan como intervalos mal localizados o inexistentes, con mIoU especialmente bajo en MomentSeeker (30,79) y Ego4D-NLQ-v2 (23,61).
- Limitaciones de contexto o idioma: la longitud de contexto no está documentada y el Hub no declara idiomas soportados; no se puede asumir cobertura multilingüe.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial, pero el modelo deriva de Qwen/Qwen3.6-35B-A3B y conviene verificar las condiciones de la licencia del modelo base antes de desplegarlo en producción.
- Caveats para producción: la model card no documenta el formato exacto de entrada y salida, la cuantización soportada ni los requisitos de hardware; el procedimiento de inferencia y evaluación remite al repositorio de GitHub de TimeLens2. El modelo tiene un uso muy específico (grounding temporal) y no debe asumirse como un modelo generalista de vídeo o texto. Los resultados de VUE-TR y VUE-TR-v2 corresponden a subconjuntos de vídeo disponible, por lo que no son directamente comparables con evaluaciones sobre el conjunto completo.

## Enlaces

- Hugging Face: https://huggingface.co/ZhuYuhan/TimeLens2-35B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Paper (arXiv:2607.17423): https://arxiv.org/abs/2607.17423
- Código y uso: https://github.com/MCG-NJU/TimeLens2
- Colección TimeLens2: https://huggingface.co/collections/MCG-NJU/timelens2
