# NovaeonStudio/Qwen4-35B-A3B-oQ4-fp16-mtp

## Resumen

Qwen4-35B-A3B-oQ4-fp16-mtp es una cuantizacion comunitaria de 4 bits del modelo Qwen4-35B-A3B de Qwen, publicada por NovaeonStudio para Apple Silicon mediante la libreria MLX. Se trata de un modelo MoE (mixture of experts) con 35.000 millones de parametros totales y 3.000 millones activos por token, segun la nomenclatura A3B del nombre, cuantizado con el esquema oQ4 de oMLX, que mantiene los proyectores down_proj de los expertos a 6 bits. El repositorio conserva la cabeza MTP (multi-token prediction) y ocupa 38,78 GB en disco distribuidos en 8 shards safetensors.

La relevancia de esta build radica en el equilibrio entre memoria y calidad: reduce el peso en memoria a 26,0 GB frente a los 39,9 GB de la variante oQ8 del mismo autor, con un pico de proceso de 38,6 GB frente a 51,5 GB. En las pruebas del autor, la calidad en texto es equivalente o superior a oQ8 dentro del margen de ruido estadistico, y se valida para tareas de agente con tool calling. Es una cuantizacion no oficial, orientada a ejecucion local en chips Apple M-series con memoria unificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), transformer, con cabeza MTP (multi-token prediction) |
| Parametros totales | 35B (segun nomenclatura del modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ4 (4 bits, group size 64, expert down_proj a 6 bits), float16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 8 shards, 38,78 GB en disco |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo mixture of experts con 35B parametros totales y 3B activos, lo que permite inferencia con coste computacional de un modelo de 3B manteniendo la capacidad representacional de uno de 35B. Esta build es una cuantizacion post-entrenamiento realizada con oMLX 0.8.10.dev1 sobre la revision `849378c8db0d4537b7c6731738147378729d8920` del modelo base. El esquema oQ4 aplica 4 bits con group size 64 y eleva a 6 bits los proyectores down_proj de los expertos, una decision de diseno que busca preservar calidad en las capas mas sensibles del MoE.

La cuantizacion conserva la cabeza MTP (multi-token prediction), que permite decodificacion especulativa nativa para acelerar la generacion. No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens, ni si se aplicaron tecnicas de RLHF o DPO. El autor indica que la build se selecciono y valido mediante pruebas internas de agente (43 tareas pass/fail con tool calls y JSON) y conjuntos de preguntas frescas no usadas durante la construccion.

## Capacidades

- Generacion de texto y razonamiento en dominios generales (MMLU, MMLU-Pro, ARC-Challenge).
- Razonamiento matematico y resolucion de problemas (GSM8K).
- Tool calling y function calling: 11/11 en las pruebas internas del autor con 3 ejecuciones.
- Trabajo con agentes y razonamiento multi-paso: 40/43 casos en el test interno de agente.
- Decodificacion especulativa mediante cabeza MTP conservada.
- Capacidad multimodal image-text-to-text declarada en el pipeline del repositorio, pero no testeada por el autor (solo se probo texto).
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente local en Mac con Apple Silicon: el modelo cabe en 38,6 GB de pico de memoria, por lo que es viable en equipos con 64 GB o mas de memoria unificada, ofreciendo un asistente de texto y razonamiento sin depender de la nube.
- Agentes autonomos con tool calling: las pruebas internas (11/11 en tool calls, 40/43 en tareas de agente) lo respaldan para flujos con llamadas a funciones, parseo de JSON y cadenas de acciones multi-paso.
- Generacion de codigo asistida en local: el modelo base Qwen4-35B-A3B esta orientado a tareas de codigo y razonamiento; la cuantizacion mantiene calidad equivalente a oQ8 segun el autor.
- Resolucion de problemas matematicos: GSM8K de 95,6% en 500 preguntas frescas lo hace adecuado para tutoria o verificacion de ejercicios en entornos educativos locales.
- Procesamiento de documentos largos: el modelo base soporta contextos extensos (longitud exacta no disponible); el autor midio lectura de prompts de 30k tokens a 4.615 tok/s.
- Prototipado de pipelines de IA en investigacion: al ser Apache 2.0 y ejecutable en MLX, permite experimentar con un MoE de 35B sin GPU dedicada, ideal para validar ideas antes de escalar a infraestructura.
- Evaluacion comparativa de cuantizaciones: el repositorio documenta metodologia y resultados frente a oQ8, oQ4 plano y mlx-community oQ4e, util como referencia para estudiar el impacto de la cuantizacion en MoE.

## Benchmarks y rendimiento

Resultados publicados por el autor (28 de diciembre de 2026, Apple M5 Max, 128 GB):

| Benchmark | oQ4 d6 (este repo) | oQ4 | oQ8 | mlx-community oQ4e |
|---|---|---|---|---|
| GSM8K, % (500 preguntas frescas) | 95,6 | 96,0 | 94,8 | 93,4 |
| MMLU-Pro, % (500 preguntas frescas) | 67,8 | 66,6 | 63,6 | 63,0 |
| Conjunto combinado, % (1.000 preguntas frescas) | 81,7 | 81,3 | 79,2 | 78,2 |
| MMLU, % (set antiguo) | 72,2 | no disponible | 73,0 | no disponible |
| ARC-Challenge, % | 88,0 | no disponible | 88,7 | no disponible |
| GSM8K, % (set antiguo) | 96,0 | no disponible | 96,0 | no disponible |
| Test interno de agente (casos de 43) | 40 | 38 | 40 | no disponible |

Rendimiento medido (tok/s y latencia):

| Metrica | oQ4 d6 | oQ8 |
|---|---|---|
| Escritura, 4 peticiones (tok/s) | 254 | 219 |
| Escritura, 1 peticion (tok/s) | 129 | 102 |
| Lectura de prompt de 30k (tok/s) | 4.615 | 4.371 |
| Primer token, prompt corto (s) | 0,0631 | 0,0765 |
| Consumo del chip, 4 peticiones (W) | 80,7 | 79,7 |

El autor advierte que cada benchmark se ejecuto una sola vez y que diferencias inferiores a 2-4 puntos pueden no ser significativas. No se midio velocidad ni memoria pico de mlx-community oQ4e.

## Requisitos de hardware

- Memoria en pesos: 26,0 GB en memoria con la tabla n-gram de 12,8 GB mapeada desde SSD.
- Pico de memoria del proceso: 38,6 GB en las pruebas de velocidad del autor.
- Tamano en disco: 38,78 GB en 8 shards safetensors.
- Hardware de referencia: Apple M5 Max con 128 GB de memoria unificada, macOS 27.3.1.
- Compatibilidad: exclusivo Apple Silicon (libreria MLX); no ejecutable en GPU NVIDIA/AMD ni en CPU x86 mediante este formato.
- Memoria recomendada: equipos con 64 GB de memoria unificada o superior para margen operativo; 128 GB para trabajo de agente concurrente.
- Despliegue: oMLX (version 0.8.10.dev1 usada en las pruebas); no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia: primer token en 0,0631 s con prompt corto; throughput de generacion de 129 tok/s (1 peticion) a 254 tok/s (4 peticiones concurrentes); lectura de contexto a 4.615 tok/s.
- Consumo: 80,7 W del chip en carga de 4 peticiones.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Memoria en pesos | GSM8K fresco | MMLU-Pro fresco | Licencia |
|---|---|---|---|---|---|---|
| Este repo (oQ4 d6) | 35B / 3B activos | 4 bits, down_proj 6 bits | 26,0 GB | 95,6% | 67,8% | Apache 2.0 |
| NovaeonStudio oQ8 | 35B / 3B activos | 8 bits | 39,9 GB | 94,8% | 63,6% | Apache 2.0 |
| oQ4 plano (no publicado) | 35B / 3B activos | 4 bits | ~23,3 GB | 96,0% | 66,6% | Apache 2.0 |
| mlx-community oQ4e-mtp | 35B / 3B activos | 4 bits | 22,4 GB | 93,4% | 63,0% | Apache 2.0 |

Frente a oQ8, esta build gana en memoria (26,0 vs 39,9 GB) y velocidad de escritura (254 vs 219 tok/s), con calidad equivalente dentro del ruido. Frente a mlx-community oQ4e, gana en calidad (+2,2 puntos en GSM8K, +4,8 en MMLU-Pro) pero consume 3,6 GB mas de pesos. Frente a oQ4 plano, el autor no puede afirmar superioridad global: la diferencia combinada en 1.000 preguntas frescas es de +0,4 ± 1,9 puntos, dentro del ruido.

## Limitaciones y advertencias

- Cuantizacion no oficial: es una build comunitaria de NovaeonStudio, no un lanzamiento de Qwen.
- Entrada de imagen no testeada: aunque el pipeline declara image-text-to-text, el autor solo valido texto.
- Diferencias de calidad no concluyentes: cada benchmark se ejecuto una sola vez; el autor no puede afirmar que la build sea mejor que oQ4 plano.
- Exclusiva de Apple Silicon: el formato MLX no es portable a otras plataformas sin reconversion.
- Longitud de contexto no disponible en la informacion proporcionada.
- Idiomas soportados no disponibles.
- Riesgo de alucinacion: inherente a modelos de lenguaje; no se documentan evaluaciones de factualidad.
- Sesgos: no se documentan analisis de sesgo del modelo base ni de la cuantizacion.
- Licencia Apache 2.0: permisiva para uso comercial, pero el modelo base Qwen4-35B-A3B debe verificarse por separado.
- Consumo de memoria variable entre sesiones: el pico paso de 35,4 GB en una sesion a 38,6 GB en otra con mas ejecuciones en caliente.
- La tabla n-gram de 12,8 GB se mapea desde SSD, por lo que el rendimiento puede depender del almacenamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/NovaeonStudio/Qwen4-35B-A3B-oQ4-fp16-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build oQ8 del mismo autor: https://huggingface.co/NovaeonStudio/Qwen4-35B-A3B-oQ8-fp16-mtp
- Cuantizacion mlx-community comparable: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4e-mtp
- Proyecto oMLX: https://github.com/jundot/omlx
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
