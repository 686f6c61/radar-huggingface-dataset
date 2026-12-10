# WhirlwindAI/MetaNova1.5-10M

## Resumen

MetaNova1.5-10M es un modelo de lenguaje de escala muy reducida (9,47 millones de parámetros reales según safetensors) publicado por WhirlwindAI bajo licencia Apache 2.0. Se trata de un modelo de investigación orientado a estudiar el comportamiento de transformers en el régimen sub-10M, un segmento donde cada punto de benchmark cuenta y donde las decisiones de arquitectura y tokenización tienen un impacto desproporcionado. El autor declara un entrenamiento de 1.600 millones de tokens, lo que supone una ratio de tokens por parámetro de aproximadamente 169, muy por encima de lo habitual en modelos de este tamaño.

La relevancia del modelo no reside en su capacidad absoluta, sino en su utilidad como banco de pruebas: permite comparar arquitecturas, estrategias de tokenización y recetas de entrenamiento con un coste computacional mínimo. Su rendimiento en ArithMark-3 (97,90%) destaca frente a los modelos comparables de su categoría, mientras que en tareas de comprensión general (HellaSwag, ARC, PIQA) se mantiene en la media del segmento.

La model card está marcada explícitamente como "work in progress", por lo que muchos detalles técnicos (arquitectura exacta, composición del dataset, tokenizer) no están documentados. La información disponible es escasa y debe tratarse con cautela.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (transformer, presumiblemente; requiere `custom_code`) |
| Parámetros totales | 9.468.832 (9,47M) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors; cuantización a GGUF no publicada) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con `custom_code`, requiere cargar código del repo) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna. El tag `custom_code` indica que el modelo requiere código personalizado del repositorio para cargarse, lo que sugiere una implementación no estándar (posiblemente variaciones en atención, normalización o embeddings). No se especifica si es un transformer decoder-only clásico ni qué tipo de positional encoding emplea.

El dato de entrenamiento disponible es de 1.600 millones de tokens, una cifra notable para un modelo de 9,47M de parámetros (ratio ~169 tokens/parámetro). No se documenta la composición del dataset, si hubo fases de SFT, RLHF o DPO, ni innovaciones técnicas como decodificación especulativa o atención lineal. El tamaño del repo es de 0,0 GB, lo que es coherente con un modelo de menos de 10M de parámetros en safetensors.

## Capacidades

- Generación de texto básica y modelado de lenguaje a pequeña escala.
- Razonamiento aritmético simple: el resultado de 97,90% en ArithMark-3 sugiere competencia en operaciones aritméticas de baja complejidad.
- Comprensión lectora limitada: HellaSwag 36,75%, ARC-Easy 33,50%, ARC-Challenge 22,44%, PIQA 59,14%.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles (idiomas no especificados).
- No se documentan capacidades especiales (thinking mode, visión, audio).

## Casos de uso

- Investigación en eficiencia de entrenamiento: sirve para estudiar cómo afecta la ratio tokens/parámetro (169 en este caso) al rendimiento en benchmarks de razonamiento aritmético y comprensión, con un coste de entrenamiento mínimo.
- Benchmarking de arquitecturas sub-10M: al ser comparable con min-spark-1.7, PyraLM-10M, Ethoric-10M y ForgePlex-M2.1-10M, permite evaluar decisiones de diseño (tokenizer, atención, normalización) en igualdad de condiciones.
- Educación y divulgación: modelo lo bastante pequeño para ejecutarse en CPU y para inspeccionar pesos y activaciones en un portátil, útil para enseñar cómo funciona un transformer por dentro.
- Pruebas de pipelines de despliegue: sirve como modelo de humo para validar integraciones con vLLM, llama.cpp u Ollama antes de pasar a modelos mayores, verificando que el código `custom_code` se carga correctamente.
- Generación de texto en dispositivos embebidos: con 9,47M de parámetros, cabe en microcontroladores con suficiente RAM, permitiendo prototipos de generación de texto offline en hardware restringido.
- Evaluación de técnicas de cuantización extrema: al ser tan pequeño, permite medir el impacto de cuantizaciones agresivas (4-bit, 2-bit) en tareas aritméticas donde el modelo rinde bien, sin incurrir en costes de GPU.

## Benchmarks y rendimiento

Resultados publicados en la model card (comparativa de modelos sub-10M):

| Modelo | Parámetros | HellaSwag | ARC-Easy | ARC-Challenge | PIQA | ArithMark-3 | ArithMark-4 |
|:------|-----------:|----------:|---------:|--------------:|-----:|------------:|------------:|
| **MetaNova1.5-10M** | **9,47M** | **36,75%** | 33,50% | 22,44% | 59,14% | **97,90%** | Pendiente |
| min-spark-1.7 | 9,98M ×4* | 29,65% | 39,90% | 24,15% | **60,39%** | 36,60% | 25,86% |
| PyraLM-10M | 9,99M | 28,44% | **40,36%** | 24,15% | 58,32% | 57,90% | **30,06%** |
| Ethoric-10M | 9,97M | 28,75% | 37,58% | **24,66%** | 59,85% | 41,60% | 27,81% |
| ForgePlex-M2.1-10M | 9,99M | 29,09% | 36,45% | 22,87% | 59,14% | 35,50% | 27,29% |

\* El asterisco en min-spark-1.7 ("9,98M ×4") no se explica en la model card; podría indicar un modelo con múltiples cabezas o variantes, pero no está documentado.

Observaciones: MetaNova1.5-10M lidera HellaSwag (36,75%) y ArithMark-3 (97,90%) de forma muy clara, pero queda por detrás en ARC-Easy, ARC-Challenge y PIQA. El resultado de ArithMark-4 está pendiente de publicación. No hay datos de MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 50 MB en fp32 (9,47M × 4 bytes ≈ 38 MB), por lo que cabe en cualquier GPU, incluida una iGPU.
- GPU recomendadas: cualquiera; no requiere GPU dedicada. Una RTX 4090 o A100 están sobredimensionadas para este modelo.
- Cabe en GPU de consumo: sí, en todas, e incluso en CPU y en dispositivos embebidos.
- Opciones de despliegue: al requerir `custom_code`, la carga estándar con `transformers` desde el repo de Hugging Face es el camino esperado; no se ha confirmado compatibilidad con vLLM, llama.cpp, Ollama o TGI, y la ausencia de pesos GGUF lo hace improbable sin conversión manual.
- Latencia y throughput: no disponibles. Por el tamaño, la latencia sería de milisegundos en CPU y microsegundos en GPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | HellaSwag | ArithMark-3 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| MetaNova1.5-10M | 9,47M | no disponible | 36,75% | 97,90% | Apache 2.0 | Hugging Face |
| min-spark-1.7 | 9,98M ×4 | no disponible | 29,65% | 36,60% | no disponible | Hugging Face |
| PyraLM-10M | 9,99M | no disponible | 28,44% | 57,90% | no disponible | Hugging Face |
| Ethoric-10M | 9,97M | no disponible | 28,75% | 41,60% | no disponible | Hugging Face |

MetaNova1.5-10M es el más pequeño del grupo y el que mejor rinde en HellaSwag y ArithMark-3, aunque pierde en ARC y PIQA frente a sus competidores. La licencia Apache 2.0 es la más permisiva documentada del conjunto. No se dispone de datos de contexto ni de licencia de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Model card incompleta ("work in progress"): faltan arquitectura, tokenizer, composición del dataset, contexto e idiomas. No debe usarse en producción sin documentación adicional.
- Riesgo elevado de alucinación: con 9,47M de parámetros, la coherencia en generaciones largas es muy limitada y los benchmarks de comprensión (ARC-Challenge 22,44%) reflejan un conocimiento factual escaso.
- El resultado de ArithMark-3 (97,90%) es atípicamente alto frente al resto de métricas; conviene verificar la metodología de evaluación antes de sacar conclusiones.
- Requiere `custom_code`: la carga no es estándar y puede romper con actualizaciones de `transformers`; hay que fijar versiones en producción.
- Sin datos de sesgos: no se ha documentado la composición del corpus de entrenamiento ni evaluaciones de sesgo.
- Licencia Apache 2.0 permite uso comercial, pero la falta de documentación sobre el dataset de entrenamiento traslada al usuario el riesgo de propiedad intelectual.
- Sin pesos GGUF ni cuantizaciones publicadas: el despliegue en llama.cpp u Ollama requiere conversión manual.
- Idiomas no especificados: no se puede asumir soporte multilingüe.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WhirlwindAI/MetaNova1.5-10M
- min-spark-1.7: https://huggingface.co/MinimaLabs/min-spark-1.7
- PyraLM-10M: https://huggingface.co/EmotionMachine/PyraLM-10M
- Ethoric-10M: https://huggingface.co/techdotus/Ethoric-10M
- ForgePlex-M2.1-10M: https://huggingface.co/ForgeWorks/ForgePlex-M2.1-10M
