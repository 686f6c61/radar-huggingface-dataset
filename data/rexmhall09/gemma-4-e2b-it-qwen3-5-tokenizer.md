# rexmhall09/gemma-4-E2B-it-qwen3.5-tokenizer

## Resumen

Gemma 4 E2B con el tokenizador de Qwen3.5 es un experimento de ingeniería publicado por el usuario rexmhall09 (no por Google) que toma el modelo `google/gemma-4-E2B-it`, elimina sus torres de visión y audio, y sustituye su vocabulario original por el del tokenizador de `Qwen/Qwen3.5-2B`. Para ello reconstruye las matrices de embeddings de entrada, los embeddings de entrada por capa y la cabeza de salida, que deja de estar atada a los embeddings de entrada. Las capas transformer permanecen intactas.

El objetivo no es mejorar el modelo, sino demostrar la viabilidad técnica de trasplantar un tokenizador entre arquitecturas distintas y medir el coste de calidad asociado. El autor lo describe explícitamente como "un experimento, no un producto", y advierte de que el modelo sigue conversando pero con una pérdida de calidad medible. No se realizó ningún entrenamiento adicional.

El interés práctico es acotado: sirve como referencia para quienes investigan interoperabilidad de tokenizadores, migración de vocabularios y cirugía de pesos, no como modelo de producción. El repositorio ocupa 9,8 GB y contiene 4.880.848.931 parámetros según los metadatos del Hub, aunque esa cifra corresponde a los pesos completos del modelo base antes de eliminar las torres multimodales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (arquitectura Gemma 4 E2B, sin torres de visión ni audio) |
| Parametros totales | 4.880.848.931 (según metadatos del Hub, pesos completos del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Se parte de `google/gemma-4-E2B-it`, un modelo decoder-only de la familia Gemma 4. El autor elimina las torres de visión y audio del modelo original y reconstruye tres componentes para adaptarlos al vocabulario de Qwen3.5: los embeddings de entrada, los embeddings de entrada por capa (una particularidad de la arquitectura Gemma) y la cabeza de salida. Esta última se desata de los embeddings de entrada, de modo que ya no comparten pesos. Las capas transformer no se tocan.

No hubo entrenamiento ni ajuste fino. La adaptación es puramente estructural: se inicializan las nuevas matrices de embeddings y de salida para el vocabulario de Qwen3.5 y se conservan los pesos del transformer original. El tokenizador es el de Qwen, con token BOS, token de pad y plantilla de chat configurados para imitar el comportamiento de Gemma. El autor reconoce que el resultado degrada la calidad respecto al original, lo que es esperable al remapear un vocabulario sin reentrenar los embeddings.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo base Gemma 4 E2B instruct.
- Plantilla de chat compatible con el formato de Gemma, aplicada sobre el tokenizador de Qwen.
- Sin capacidades de visión ni audio: las torres multimodales fueron eliminadas en el trasplante.
- Soporte de tool calling: no confirmado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado; la degradación por el cambio de tokenizador hace poco recomendable su uso en tareas de este tipo.
- Capacidades multilingües: no disponibles; el vocabulario de Qwen3.5 condiciona la cobertura idiomática, pero no se documenta.
- Modo thinking: no disponible.

## Casos de uso

- Investigación sobre trasplante de tokenizadores: el modelo sirve como caso de estudio reproducible para medir cuánto se degrada un transformer al sustituir su vocabulario sin reentrenar los embeddings.
- Experimentos de cirugía de pesos: útil para validar técnicas de reconstrucción de matrices de embeddings y cabezas de salida en arquitecturas con embeddings por capa.
- Evaluación de interoperabilidad entre familias de modelos: permite comparar el comportamiento de un mismo transformer con dos tokenizadores distintos y aislar el efecto del vocabulario.
- Docencia y divulgación: ejemplo práctico de qué componentes de un modelo dependen del tokenizador y cuáles no.
- Pruebas de pipelines de inferencia con transformers: el snippet de la model card permite cargar el modelo y verificar el flujo completo de tokenización, generación y decodificación.
- Base para futuros ajustes finos: si se quisiera recuperar calidad, el modelo podría servir de punto de partida para un entrenamiento de los embeddings reconstruidos, aunque no se documenta que el autor lo haya hecho.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor menciona una "pérdida de calidad medible" y remite a un repositorio de GitHub para consultar código y resultados, pero no se incluyen cifras en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 9,8 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, en torno a 11-13 GB según longitud de contexto.
- VRAM estimada en cuantización de 8 bits: alrededor de 5-6 GB; en 4 bits, unos 3-4 GB, aunque no se publican versiones cuantizadas oficiales.
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 para bfloat16 sin cuantizar; RTX 3090 o 4080 también son viables en bfloat16.
- Cabe en GPU de consumo: sí, en RTX 4090, 4080, 3090 y, con cuantización, en GPUs de 8 GB.
- Opciones de despliegue: transformers (soporte confirmado por la model card); vLLM, llama.cpp, Ollama y TGI no están confirmados y requerirían conversión de pesos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| rexmhall09/gemma-4-E2B-it-qwen3.5-tokenizer | 4.880.848.931 (metadatos Hub) | no disponible | Apache 2.0 | Hugging Face, 0 descargas | Experimento sin entrenamiento, calidad degradada |
| google/gemma-4-E2B-it | no disponible | no disponible | Apache 2.0 | Hugging Face (modelo base) | Modelo original con visión y audio, calidad de referencia |
| Qwen/Qwen3.5-2B | no disponible | no disponible | no disponible | Hugging Face | Origen del tokenizador trasplantado |

La comparación directa con el modelo base es la más informativa: este experimento conserva las capas transformer de Gemma 4 E2B pero pierde las capacidades multimodales y parte de la calidad conversacional a cambio de un vocabulario distinto. No se dispone de datos de benchmarks para cuantificar la diferencia.

## Limitaciones y advertencias

- Calidad degradada de forma explícita por el autor: los embeddings y la cabeza de salida se reconstruyeron sin entrenamiento, por lo que la alineación con el vocabulario nuevo es imperfecta.
- Pérdida de capacidades multimodales: las torres de visión y audio fueron eliminadas, así que el modelo solo procesa texto.
- Sin entrenamiento ni ajuste fino: no hay garantía de que el comportamiento instruct original se preserve.
- Riesgo de alucinación: presumiblemente superior al del modelo base por la degradación de los embeddings, aunque no se cuantifica.
- Idiomas soportados no documentados: el tokenizador de Qwen3.5 y el modelo Gemma pueden tener coberturas lingüísticas distintas, y el trasplante no garantiza que se mantenga el rendimiento multilingüe.
- Longitud de contexto no documentada: se desconoce si el cambio de tokenizador afecta a la ventana efectiva.
- Sin versiones cuantizadas publicadas: habría que generarlas a partir de los safetensors.
- Advertencia del propio autor: "un experimento, no un producto"; no recomendado para producción.
- Licencia Apache 2.0 heredada de ambos originales, sin restricciones adicionales conocidas para uso comercial, aunque la falta de garantías de calidad desaconseja su uso en entornos reales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rexmhall09/gemma-4-E2B-it-qwen3.5-tokenizer
- Repositorio con código y resultados: https://github.com/rexmhall09/gemma-4-E2B-it-qwen3.5-tokenizer
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Tokenizador de origen: https://huggingface.co/Qwen/Qwen3.5-2B
