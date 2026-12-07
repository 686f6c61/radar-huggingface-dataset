# ParetoQaft/1_4B-looped-2bit-nemotron

## Resumen

1_4B-looped-2bit-nemotron es una cuantización de 2 bits (W2A16) del modelo ByteDance/Ouro-1.4B, un transformer con arquitectura de capas compartidas y bucles (looped transformer) que repite un bloque de 24 capas a lo largo de 4 iteraciones. Lo desarrolla el usuario ParetoQaft como un experimento de compresión extrema aplicada a una arquitectura poco convencional, usando AutoRound 0.9.2 con un parche específico para el bucle. El modelo resuelve el problema de reducir un modelo de 1.434 millones de parámetros a un repositorio de 0,7 GB manteniendo el formato de pesos utilizable en el ecosistema transformers.

La relevancia de esta ficha es doble: por un lado, demuestra que las técnicas de cuantización post-entrenamiento (GPTQ con ajuste AutoRound) pueden adaptarse a arquitecturas con pesos compartidos entre iteraciones, algo que los pipelines estándar no cubren. Por otro lado, los resultados publicados por el autor muestran el coste real de la compresión: en GSM8K 3-shot el modelo en BF16 con 4 bucles alcanza un 77,9% de exact match, mientras que esta versión de 2 bits cae al 9,6%. Es, por tanto, un artefacto de investigación sobre los límites de la cuantización a 2 bits más que un modelo listo para producción.

El contexto nativo, los idiomas soportados y la licencia no están declarados en la información disponible. El modelo se distribuye en safetensors con código de modelado personalizado incluido, por lo que requiere `trust_remote_code=True` al cargarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas compartidas y bucles (looped transformer, 24 capas compartidas, 4 loops) |
| Parametros totales | 1.434.652.673 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W2A16: pesos int2 simétrico con group size 128, activaciones en 16 bits; formato AutoGPTQ |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (empaquetado AutoGPTQ), requiere `trust_remote_code=True` |

## Arquitectura y entrenamiento

El modelo base, ByteDance/Ouro-1.4B, es un transformer con un diseño de pesos compartidos: un único bloque de 24 capas se aplica de forma iterativa en 4 bucles, de modo que el modelo reutiliza los mismos parámetros en cada pasada. Esta arquitectura reduce el recuento de parámetros respecto a un transformer de profundidad equivalente, a costa de un grafo de cómputo recurrente que complica la cuantización y la inferencia estándar.

La cuantización se realizó con AutoRound 0.9.2, parcheado específicamente para la arquitectura de bucles: cada bloque compartido se calibra conjuntamente sobre sus entradas en las 4 iteraciones (propagación de entradas cuantizadas), de forma que un único conjunto de pesos sirve para todos los bucles. La calibración usó 512 muestras de 2048 tokens del dataset ParetoQaft/nemotron_calib, 1000 iteraciones, batch 8, semilla 42, con `enable_alg_ext=True` y `enable_quanted_input=True`. El bundle de reproducción (requisitos fijados, parche de AutoRound, script de entrada y de-cuantización) está publicado en ParetoQaft/looped-autoround-ouro. No se detallan los datos de preentrenamiento del modelo base ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional, según la etiqueta `conversational` del repositorio.
- Razonamiento aritmético básico: el modelo base resuelve problemas de GSM8K, aunque esta versión cuantizada degrada fuertemente esa capacidad (9,6% frente a 77,9%).
- Carga en transformers con código de modelado Ouro incluido en el repositorio.
- Compatibilidad con el pipeline `text-generation` de Hugging Face.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Investigación sobre cuantización a 2 bits: sirve como referencia reproducible para estudiar cómo se degrada una arquitectura con pesos compartidos al comprimirla, gracias al bundle de reproducción publicado.
- Validación de pipelines AutoRound en arquitecturas no estándar: permite comprobar el parche de calibración conjunta por bucle en un entorno controlado antes de aplicarlo a modelos mayores.
- Pruebas de despliegue en entornos con memoria muy restringida: con 0,7 GB de repositorio, cabe en dispositivos de borde o en GPUs de gama baja para experimentos de latencia y throughput, no para calidad.
- Docencia y divulgación: ejemplo didáctico de los límites del formato GPTQ y de la diferencia entre W2A16 y W4A16 en una tarea medible como GSM8K.
- Generación de texto de baja exigencia en demos internas: respuestas conversacionales simples donde la precisión factual no es crítica y el objetivo es minimizar huella de memoria.
- Comparación de metodologías de calibración: el dataset nemotron_calib y los hiperparámetros fijados permiten replicar experimentos y contrastar variantes de cuantización sobre el mismo modelo base.

## Benchmarks y rendimiento

| Benchmark | Este modelo (2 bits) | BF16, 4 loops |
|---|---|---|
| GSM8K (3-shot, 1319 preguntas), exact match | 9,6% | 77,9% |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 0,7 GB, por lo que la inferencia en 2 bits debería caber holgadamente en GPUs con 2-4 GB de VRAM, aunque no se publican mediciones exactas.
- GPU recomendadas: no disponibles. Por tamaño, cualquier GPU consumer moderna (RTX 3060 en adelante) debería poder cargarlo; no se especifican requisitos oficiales.
- Cabe en GPU consumer: sí, previsiblemente en la mayoría de tarjetas con al menos 4 GB de VRAM, dado el tamaño del repositorio.
- Opciones de despliegue: transformers con `trust_remote_code=True`; el formato AutoGPTQ sugiere compatibilidad con cargadores GPTQ, pero no se confirma soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GSM8K 3-shot | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 1_4B-looped-2bit-nemotron | 1.434 M | no disponible | 9,6% | no disponible | Hugging Face |
| ByteDance/Ouro-1.4B (BF16) | 1.434 M | no disponible | 77,9% (4 loops) | no disponible | Hugging Face |
| Otras cuantizaciones de Ouro-1.4B (4 bits, 8 bits) | 1.434 M | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de licencia de las alternativas cuantizadas para una comparación completa.

## Limitaciones y advertencias

- Degradación severa de calidad: la caída en GSM8K del 77,9% al 9,6% indica que la cuantización a 2 bits destruye buena parte de la capacidad de razonamiento del modelo base.
- Riesgo elevado de alucinación y de errores aritméticos, coherente con la pérdida de precisión observada.
- Licencia no declarada: no se puede confirmar el uso comercial; hay que verificar la licencia del modelo base ByteDance/Ouro-1.4B antes de cualquier despliegue.
- Idiomas y longitud de contexto no documentados: no es posible planificar aplicaciones multilingües ni de contexto largo con garantías.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código de modelado del repositorio; conviene auditar el código antes de usarlo en producción.
- Proyecto de investigación con 68 descargas y 0 likes: sin mantenimiento comunitario demostrado ni garantías de soporte.
- No se documenta compatibilidad con motores de inferencia de alto rendimiento (vLLM, TGI, llama.cpp), lo que limita su uso en producción a gran escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ParetoQaft/1_4B-looped-2bit-nemotron
- Modelo base: https://huggingface.co/ByteDance/Ouro-1.4B
- Dataset de calibración: https://huggingface.co/datasets/ParetoQaft/nemotron_calib
- Bundle de reproducción: https://huggingface.co/ParetoQaft/looped-autoround-ouro
