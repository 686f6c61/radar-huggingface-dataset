# Rhyelr/Rhytex2

## Resumen

Rhytex2 es una familia de modelos conversacionales de escala microscópica publicada por el usuario Rhyelr en Hugging Face. Lo integran seis variantes que van de 4,8 M a 50,1 M de parámetros, todas distribuidas en formato GGUF y pensadas para ejecutarse con Ollama. El objetivo declarado es experimental: explorar hasta dónde se puede llevar la conversación coherente con modelos diminutos mediante un marco propio de entrenamiento por etapas denominado Rhy-train, que combina preentrenamiento, ajuste fino, aprendizaje por refuerzo y edición directa de pesos.

No compite con modelos de propósito general: con contextos de 512 a 1.024 tokens y entrenamiento acumulado de hasta unos 1.000 M de tokens, su interés práctico está en el desarrollo de investigación sobre escalado en el extremo inferior (crecimiento progresivo de capas y parámetros, mezcla de checkpoints, refuerzo con señales de chat) y en despliegues de juguete o embebidos. La variante más reciente, rhytex2-50M.gguf, alcanza 65 capas, usa F16 y es la única con resultados reseñables en seguimiento de instrucciones y memoria conversacional a corta distancia dentro del propio conjunto de pruebas del autor.

La ficha refleja únicamente la información publicada en la model card y los metadatos del Hub: no hay paper, ni benchmarks estándar, ni documentación de tokenizador o arquitectura más allá de las capas mencionadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla tipo de atención; la variante de 25M se describe con 32 capas y la de 50M con 65 capas) |
| Parametros totales | 4,8 M (5M) / 10 M (10M) / 15,4 M (15M) / 20,7 M (20M) / 25,2 M (25M) / 50,1 M (50M) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 512 tokens (5M y 10M); 1.024 tokens (15M, 20M, 25M y 50M) |
| Tipos de cuantizacion | GGUF; las variantes 15M, 20M, 25M y 50M se publican en F16; cuantizaciones adicionales no disponibles |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (integrado en Ollama) |

Nota: los metadatos del Hub indican 10.098.944 parámetros totales de pesos y un tamaño de repositorio de 0,6 GB, coherente con el alojamiento conjunto de las seis variantes en F16.

## Arquitectura y entrenamiento

La model card describe una arquitectura Transformer con crecimiento por etapas: el modelo de 25 M se entrenó a partir de una etapa de 20 M ampliada a 32 capas y el de 50 M parte de 25 M y crece hasta 65 capas. No se especifican detalles de atención (u operador tipo RoPE, GQA, normalización o activación), del tokenizador ni de la inicialización empleada en el crecimiento.

El entrenamiento se realizó con el marco propio Rhy-train y combina múltiples fases: preentrenamiento sobre corpus generalista, ajuste fino en conversación, aprendizaje por refuerzo, mezcla ("blend") con checkpoints anteriores y edición directa de pesos en el caso de la variante 5 M. El volumen de entrenamiento crece de forma marcada con el tamaño: unos 4 M de tokens en la 5M, 6 M en la 10M, 37 M en la 15M, 400 M en la 20M, 500 M en la 25M y hasta 1.000 M de tokens en la 50M (fases finales sobre FineWeb-Edu y FineWeb en GPU). La selección de datos procede de FineWeb y FineWeb-Edu (ODC-By), SmolTalk y everyday-conversations (Apache 2.0), SODA y Synthetic-Persona-Chat (CC BY 4.0), OpenAssistant OASST2 (Apache 2.0), databricks-dolly-15k y Simple English Wikipedia (CC BY-SA 3.0/GFDL), Tested-143k-Python-Alpaca (Apache 2.0), además de conversaciones escritas para el proyecto y respuestas generadas y evaluadas con Claude (Anthropic) y algunas con Qwen3.5-4B (Apache 2.0).

## Capacidades

- Generación de texto conversacional en inglés, orientada a intercambios muy breves (saludos, agradecimientos, despedidas y turnos de pocas frases).
- Seguimiento limitado de instrucciones: 3 de 6 aciertos en la prueba del autor para la variante 50M; 0 de 6 en 5M, 10M y 15M.
- Memoria conversacional de corto alcance: 5 de 6 aciertos al recordar un mensaje anterior en la 50M dentro de los 1.024 tokens de contexto.
- Persistencia en conversación multicambio: 42 de 44 aciertos de la 50M en la prueba de mantener el hilo entre los mensajes 3 y 6.
- Sin capacidad fiable de aritmética (0 de 10 en todas las variantes), de hechos (5 de 10 máximo) ni de programación (3 de 6 tareas Python mínimas en 20M y 2 de 6 en 25M).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- No hay etiquetas think ni modo de razonamiento explícito en la plantilla de chat.
- Los GGUFs incorporan la plantilla de chat `<|user|>...<|end|><|bot|>` con `<|end|>` como token de fin de turno.

## Casos de uso

- Prototipado de investigación sobre escalado extremo: la familia ofrece seis checkpoints encadenados (4,8 M a 50,1 M) que permiten medir leyes de escalado de pérdida (5,47 → 3,47) con hardware trivial, útil para experimentos académicos de scaling laws por debajo de 100 M de parámetros.
- Pruebas de estrategias de crecimiento de capas: las variantes 25M (32 capas) y 50M (65 capas) permiten reproducir el método de expansión progresiva con bloques adicionales y mezcla de checkpoints como caso concreto de transferencia de pesos.
- Experimentos de aprendizaje por refuerzo en modelos diminutos: el pipeline documentado (preentrenamiento → RL → ajuste fino de chat → blend) se puede replicar y comparar sobre 50 M con un coste de cómputo mínimo, viable en una sola GPU local.
- Bots de demostración embebidos muy acotados: con un GGUF de 50 M en F16 (aproximadamente decenas de megas), el modelo cabe en un contenedor ligero vía Ollama y sirve para ejemplos didácticos de saludos, despedidas y respuestas cortas en inglés dentro de 1.024 tokens.
- Evaluación de plantillas de prompt y penalizadores: como la card insiste en la importancia de la repetición (penalty 1,3, temperature 0,7, top_p 0,9, top_k 40), la familia sirve como banco de pruebas para calibrar hiperparámetros de muestreo en modelos que se traban o repiten sin regularización.
- Benchmark interno de comparación entre checkpoints: las tablas de pruebas del autor (conversación, seguimiento del hilo, elección de palabra, pérdida, repetición, instrucciones, memoria, aritmética y hechos) funcionan como plantilla reproducible para comparar nuevos modelos incrementales contra una línea base documentada.
- Juguetes educativos y demos offline: en dispositivos sin GPU, la variante 5M en GGUF permite entrenar y correr modelos en CPU, útil para enseñar el pipeline completo (tokenización, inferencia, plantilla de chat) a principiantes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card sí incluye pruebas internas del autor:

| Prueba | 5M | 10M | 15M | 20M | 25M | 50M |
|---|---|---|---|---|---|---|
| Conversación (saludos, gracias, despedidas) | 5/12 | 6/12 | 10/12 | 10/12 | 12/12 | 12/12 |
| Mantener el hilo entre mensajes 3 y 6 | 5/44 | 24/44 | 37/44 | 36/44 | 40/44 | 42/44 |
| Elección de palabra correcta | 8/15 | 8/15 | 14/15 | 13/15 | 13/15 | 13/15 |
| Pérdida de texto (menor es mejor) | 5,47 | 5,02 | 4,32 | 3,55 | 3,58 | 3,47 |
| Respuestas atascadas en repetición (menor es mejor) | 0/16 | 0/16 | 0/16 | 1/16 | 3/16 | 0/16 |
| Instrucciones | 0/6 | 0/6 | 0/6 | 1/6 | 1/6 | 3/6 |
| Recuerdo de un mensaje anterior | 0/6 | 0/6 | 0/6 | 3/6 | 3/6 | 5/6 |
| Aritmética | 0/10 | 0/10 | 0/10 | 0/10 | 0/10 | 0/10 |
| Hechos | 1/10 | 0/10 | 0/10 | 4/10 | 4/10 | 5/10 |

Pruebas adicionales fuera de entrenamiento: 59/100 sumas simples correctas en 20M y 25M (28/100 en 15M; 38/100 en un checkpoint previo de 13M), y 3/6 tareas mínimas de Python en 20M frente a 2/6 en 25M. El autor advierte que estas pruebas son cortas y que los ejemplos de entrenamiento contienen formulaciones cercanas a las preguntas, por lo que la conversación libre rinde por debajo de lo que reflejan las cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: en F16, el modelo más grande (50,1 M de parámetros) ocupa unos 100 MB de pesos, más las cachés KV para 1.024 tokens (del orden de decenas de MB adicionales en función de las capas y dimensiones de atención, no publicadas). Las variantes 5M a 25M caben en decenas de MB.
- GPU recomendadas: no aplica en la práctica; el tamaño es apto para CPU. Cualquier GPU (incluso integrada) ejecuta la familia con holgura; no requiere A100, H100 ni RTX 4090.
- Puede ejecutarse en GPUs de consumo (RTX 3060, RTX 4090, etc.) y en placas embebidas; cabe en 1 GB de RAM/VRAM al completo.
- Opciones de despliegue: Ollama (`ollama run rhyel/rhytex2:50M`, también 5M, 10M, 15M, 20M y 25M), GGUF con llama.cpp u otros cargadores compatibles con GGUF; vLLM y TGI no son formatos habituales para GGUF y no están documentados por el autor.
- Latencia y throughput estimados: no disponibles. Los autores solo indican que las variantes 20M y 25M usan un repeat penalty de 1,3 en su Modelfile y que sin ese penalizador pueden entrar en bucle de repetición.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Rhytex2 50M | 50,1 M | 1.024 | Apache 2.0 | GGUF en HF y Ollama |
| Rhytex2 5M | 4,8 M | 512 | Apache 2.0 | GGUF en HF y Ollama |
| SmolLM2-135M | 135 M | no verificado en esta ficha | Apache 2.0 | HF/GGUF (referencia de la misma categoría de modelos diminutos) |
| Gemma 2 2B-it | 2,6 B | 8.192 | Gemma Terms of Use | HF/GGUF |

No hay resultados comparables en benchmarks estandarizados publicados por Rhyelr que permitan situar Rhytex2 frente a SmolLM2-135M o Gemma 2 2B, por lo que la comparación se limita a parámetros, contexto y licencia. Rhytex2 es entre 2 y 50 veces más pequeño que los modelos de su categoría inmediata superior; su ventaja es el tamaño ultra reducido y la disponibilidad de checkpoints encadenados que permiten ver la evolución por número de parámetros. La única métrica interna comparable (pérdida de texto 3,47 en el 50M) no es trasladable a otros modelos sin reentrenar.

## Limitaciones y advertencias

- Sesgos: no documentados explícitamente. Como los datos son principalmente inglés general (FineWeb, FineWeb-Edu, OASST2, Dolly, Wikipedia simple) y respuestas generadas y juzgadas por Claude, se pueden heredar sesgos de esos corpus; el autor no publica análisis de sesgos.
- Riesgo de alucinación: alto. El autor afirma explícitamente que ninguno de los modelos "puede ser fiable para hechos, matemáticas, código ni para recordar lo que dijiste". La prueba de hechos da un máximo de 5/10 en 50M y la de aritmética es 0/10 en todas las variantes.
- Restricciones de contexto e idioma: solo inglés; contexto de 512 tokens en 5M y 10M y 1.024 en el resto. La calidad decae fuera de tareas breves; 42/44 de mantenimiento de hilo es en una prueba muy corta y con ejemplos del mismo formato de entrenamiento.
- Restricciones de licencia: Apache 2.0 en el modelo, pero algunos corpus de entrenamiento tienen licencias adicionales con obligaciones (Simple English Wikipedia: CC BY-SA 3.0 y GFDL; databricks-dolly-15k: CC BY-SA 3.0; SODA y Synthetic-Persona-Chat: CC BY 4.0). Para redistribución del modelo con pesos, conviene revisar la compatibilidad de dichas condiciones de atribución y share-alike con el uso previsto.
- Caveats de producción: el autor advierte que sin repeat penalty (1,3) los modelos pueden entrar en bucle; las variantes 20M y 25M dejaron 1/16 y 3/16 respuestas repetitivas en la prueba interna. En instrucciones, el mejor resultado es 3/6 (50M). El modelo no debe utilizarse en producción para atención al cliente, análisis de datos, resumen fiable ni generación de código. "Las pruebas son pequeñas y las preguntas cortas, por lo que una conversación libre rinde peor que las cifras mostradas."
- Modelos puramente experimentales: no hay paper, ni descripción del tokenizador, ni reproducibilidad de la arquitectura más allá de las capas. No hay garantías de mantenimiento ni de compatibilidad con el ecosistema y el modelo se actualizó por última vez el 2026-12-28.
- Idiomas y tokenización: al ser solo inglés, no se recomienda su uso en castellano ni para tareas multilingües.
- Tool calling y agentes no soportados; si se requiere integración con funciones, no es el modelo adecuado.

## Enlaces

- Hugging Face: https://huggingface.co/Rhyelr/Rhytex2
- Ejecución en Ollama: `ollama run rhyel/rhytex2:50M` (también 5M, 10M, 15M, 20M, 25M)
- Repositorio y datasets de referencia citados en la model card: FineWeb y FineWeb-Edu (Hugging Face), SmolTalk, everyday-conversations, SODA (Allen Institute for AI), Synthetic-Persona-Chat (Google), OpenAssistant OASST2, Simple English Wikipedia, databricks-dolly-15k (Databricks), Tested-143k-Python-Alpaca (Vezora). No se proporcionan URLs directas en la información disponible.
- No consta paper, blog, repositorio de código ni demo adicionales en la información disponible.
