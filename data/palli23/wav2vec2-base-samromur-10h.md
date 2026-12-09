# palli23/wav2vec2-base-samromur-10h

## Resumen

wav2vec2-base-samromur-10h es un modelo de reconocimiento automático del habla (ASR) en islandés, desarrollado por Páll Rúnarsson en el Laboratorio de Lengua y Voz HUMI de la Universidad de Reikiavik. Se trata de un ajuste fino del checkpoint base de wav2vec2 (94 millones de parámetros) sobre un subconjunto anidado de 10 horas del corpus Samrómur, que forma parte del pool de escalado principal de 500 horas. El modelo está pensado como punto de control dentro de un estudio de escalado que compara modelos ASR pequeños frente a grandes sistemas multilingües en lenguas de bajos recursos.

La relevancia del modelo es metodológica más que de producto: forma parte de la serie de checkpoints de escalado del artículo "Scaling Smaller ASR Models Against Multilingual ASR Giants" (en revisión para ICASSP 2027), que evalúa cómo se comportan modelos compactos entrenados con cantidades limitadas de datos frente a alternativas multilingües masivas en islandés. Con 94,4 millones de parámetros, es un modelo ligero, adecuado para experimentación y despliegue en entornos con recursos limitados.

El modelo se distribuye con licencia CC BY-SA 4.0, soporta únicamente islandés y se publica en formato safetensors. Su función es la transcripción de voz a texto en islandés, y su interés principal radica en servir como referencia reproducible dentro de una familia de checkpoints de escalado, no como un sistema ASR de propósito general.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 (transformer encoder sobre representaciones convolucionales de audio) |
| Parametros totales | 94.402.472 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; ventana de entrada dependiente de la longitud de la señal) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | islandés (is) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de wav2vec2-base, una arquitectura que combina un extractor de características convolucional con un encoder transformer que procesa representaciones latentes del audio. El ajuste fino se realizó sobre un subconjunto anidado de 10 horas del corpus Samrómur, que a su vez forma parte del pool de escalado principal de 500 horas del proyecto Miljón/samromur. El objetivo del entrenamiento es la transcripción de voz a texto en islandés mediante modelado CTC sobre el encoder.

La información disponible no detalla el número total de tokens de audio procesados, la composición exacta del dataset, ni si se aplicaron técnicas de aumento de datos, regularización o decodificación con modelo de lenguaje. Tampoco se especifican hiperparámetros de entrenamiento ni innovaciones técnicas adicionales. El modelo se enmarca en un conjunto de checkpoints de escalado, por lo que su valor comparativo depende de la metodología descrita en el artículo asociado.

## Capacidades

- Transcripción de voz a texto en islandés (ASR) mediante modelado CTC.
- Procesamiento de audio de entrada con el extractor convolucional y el encoder transformer de wav2vec2.
- Entrenado específicamente sobre habla islandesa del corpus Samrómur.
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de soporte documentado de agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al islandés; no se documentan otros idiomas.
- No se documentan modos especiales como thinking mode, visión o audio generativo.

## Casos de uso

- Investigación en ASR de bajos recursos: el modelo sirve como checkpoint de referencia para estudiar curvas de escalado en islandés, comparando el rendimiento con 10 horas de datos frente a otros puntos de la serie.
- Reproducción de experimentos académicos: permite replicar los resultados del artículo de escalado para el punto de 10 horas, validando metodologías de evaluación WER/CER.
- Transcripción de audio islandés en entornos con recursos limitados: al tratarse de un modelo de 94 millones de parámetros, puede ejecutarse en hardware modesto para tareas de transcripción no crítica.
- Generación de datos etiquetados: puede emplearse para preetiquetar corpus de habla islandesa y acelerar la anotación manual posterior.
- Evaluación comparativa de arquitecturas ASR: sirve como línea base pequeña frente a modelos multilingües grandes en pruebas de eficiencia y precisión.
- Docencia y prototipado: su tamaño reducido y licencia abierta facilitan su uso en cursos y prototipos de sistemas de voz en islandés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite al artículo "Scaling Smaller ASR Models Against Multilingual ASR Giants" (en revisión para ICASSP 2027) para consultar los resultados de WER y CER, pero no incluye cifras en la documentación proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación; por el tamaño del modelo (94,4 millones de parámetros), es probable que quepa en GPU de consumo, pero no se confirma.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; el tamaño del checkpoint sugiere que podría ejecutarse en GPU de gama media, pero no hay datos oficiales.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; al ser un modelo de audio, requeriría frameworks de ASR compatibles con wav2vec2.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wav2vec2-base-samromur-10h | 94,4 M | no disponible | no disponible (remite al paper) | CC BY-SA 4.0 | Hugging Face |
| wav2vec2-base (original) | 94 M | no disponible | no disponible | MIT (según publicación original) | Hugging Face |
| Otros checkpoints de la serie de escalado Samrómur | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo en la información proporcionada. La comparativa con alternativas de la misma categoría (modelos ASR pequeños para islandés) no está disponible.

## Limitaciones y advertencias

- Entrenado únicamente con 10 horas de audio islandés, lo que limita su cobertura de acentos, dominios y condiciones acústicas.
- Riesgo de alucinación y errores de transcripción en audio con ruido, solapamiento de hablantes o vocabulario especializado.
- Sesgos potenciales derivados de la composición del corpus Samrómur, que puede no representar toda la variación dialectal islandesa.
- Licencia CC BY-SA 4.0: permite uso comercial con atribución y obliga a compartir obras derivadas bajo la misma licencia.
- No se documentan limitaciones de contexto ni de idioma más allá del islandés.
- Al ser un checkpoint de investigación asociado a un artículo en revisión, su soporte y mantenimiento no están garantizados.
- No se documentan procesos de decodificación con modelo de lenguaje ni técnicas de mitigación de errores en producción.

## Enlaces

- Hugging Face: https://huggingface.co/palli23/wav2vec2-base-samromur-10h
- Glóð: https://glod.ai
- Artículo asociado: "Scaling Smaller ASR Models Against Multilingual ASR Giants" (en revisión para ICASSP 2027; no se proporciona enlace directo)
