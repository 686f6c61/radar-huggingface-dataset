# Xylolabs/Nanbeige4.3-3B-GGUF

## Resumen

Nanbeige4.3-3B-GGUF es la distribucion en formato GGUF de Nanbeige4.3-3B, un modelo de lenguaje compacto de caracter agentico desarrollado por Nanbeige. Esta version, publicada por Xylolabs, empaqueta los pesos originales en cuantizaciones listas para llama.cpp que abarcan desde Q8_0 hasta IQ3_M, con metodos de cuantizacion con imatrix y verificacion de precision frente a BF16.

El modelo base emplea una arquitectura Looped Transformer de 22 capas con 3B parametros no de embedding (4.169.800.704 parametros totales segun los metadatos del Hub) y esta disenado para tareas de codigo, uso de herramientas, trabajo de oficina, investigacion profunda y razonamiento. Segun su model card, supera a todas las lineas base de 4B o menos y compite con modelos de 9B a 15B, con un modo Non-Thinking rapido para flujos locales.

Su relevancia actual radica en que permite ejecutar un modelo agentico de 3B en GPU de consumo con 12 GB de VRAM manteniendo 32K de contexto en Q8_0, lo que facilita despliegues locales en portatiles y estaciones de trabajo sin infraestructura de servidor. Los pesos se distribuyen bajo licencia Apache-2.0 y el repositorio ocupa 22,5 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped Transformer de 22 capas (dos pasadas en bucle sobre las mismas capas) |
| Parametros totales | 4.169.800.704 (según metadatos del Hub); 3B no de embedding según la model card |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32K documentados para Q8_0 en GPU de 12 GB |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_NL, IQ4_XS, Q3_K_M, IQ3_M (con imatrix) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (libreria llama.cpp) |

## Arquitectura y entrenamiento

El modelo se apoya en Nanbeige4.2-3B y utiliza una arquitectura Looped Transformer: las 22 capas del transformer se recorren en dos pasadas, de modo que llama.cpp ejecuta de forma nativa ambos bucles. La model card indica 3B parametros no de embedding, mientras que el Hub registra 4.169.800.704 parametros totales.

El entrenamiento del modelo base introduce On-Policy Distillation (OPD) desde Nanbeige4.3-33B, aplicada entre la fase de SFT y la de RL. Esta destilacion combina alineamiento denso a nivel de token con ponderacion de recompensas a nivel de respuesta y centra la curacion de datos en turnos criticos, dificiles y propensos a errores donde el modelo profesor destaca y el estudiante aun falla. El objetivo es cerrar la brecha de capacidad entre escalas antes del ajuste por RL. Nanbeige presenta esta metrica como su principal innovacion junto con el modo Non-Thinking. No se detallan en la informacion disponible el numero de tokens de entrenamiento ni la composicion del dataset.

## Capacidades

- Generacion de texto conversacional en espanol e ingles segun el uso habitual, aunque los idiomas declarados no estan disponibles.
- Razonamiento y modo Non-Thinking para respuestas rapidas en flujos locales.
- Generacion y asistencia de codigo.
- Uso de herramientas y function calling orientado a agentes.
- Razonamiento multi-paso para tareas de investigacion profunda y trabajo de oficina.
- Ejecucion nativa del bucle de capas en llama.cpp, sin parches adicionales.
- No se declaran capacidades de vision, audio ni thinking mode con etiquetas think en la informacion disponible.

## Casos de uso

- Agente de codigo local en portatil: el modelo puede gestionar tareas de generacion y edicion de codigo con uso de herramientas en Q4_K_M, que pesa 2,57 GB y deja margen para contexto en GPU de 8 a 12 GB.
- Asistente de oficina automatizado: redaccion de correos, resumenes y documentos con el modo Non-Thinking para respuestas rapidas en estaciones con GPU de consumo.
- Automatizacion de tareas multi-paso: el soporte agentico permite encadenar llamadas a herramientas y mantener estado en conversaciones con contexto de hasta 32K tokens en Q8_0.
- Investigacion con documentos extensos: el contexto de 32K y la cuantizacion Q8_0 con baja perdida (KL medio de 0,006583) son adecuados para lectura y sintesis local sin salida a la nube.
- Servidor privado de bajo coste: despliegue mediante llama-server en una maquina con 12 GB de VRAM para equipos pequenos que no pueden usar modelos de 9B a 15B.
- Evaluacion de precision frente a BF16 en pipelines internos: las tablas de KL y los ficheros de comprobacion permiten reproducir comparaciones antes de elegir una cuantizacion concreta.
- Prototipado de agentes con distintos harness: la model card indica generalizacion en diversos entornos de agente, util para validar integraciones antes de pasar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible. Si se incluyen medidas de fidelidad de las cuantizaciones GGUF frente a BF16 en NVIDIA H200 con llama.cpp (`-ngl 99`):

| Cuantizacion | Bytes | WikiText-2 KL | Chat KL | Held-out KL | Mean KL |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 4.434.786.880 | 0,008232 | 0,003208 | 0,008309 | 0,006583 |
| Q6_K | 3.424.529.600 | 0,022754 | 0,010169 | 0,029544 | 0,020822 |
| Q5_K_M | 2.986.579.136 | 0,043774 | 0,021923 | 0,051387 | 0,039028 |
| Q4_K_M | 2.574.390.464 | 0,086346 | 0,054876 | 0,126961 | 0,089394 |
| IQ4_NL | 2.490.193.088 | 0,095328 | 0,063469 | 0,126649 | 0,095149 |
| IQ4_XS | 2.378.003.648 | 0,099032 | 0,070198 | 0,161883 | 0,110371 |
| Q3_K_M | 2.165.046.464 | 0,192053 | 0,149633 | 0,276922 | 0,206203 |
| IQ3_M | 2.081.819.840 | 0,247320 | 0,185166 | 0,384907 | 0,272464 |

Las cuantizaciones Q3_K_M e IQ3_M estan marcadas con asterisco en la model card como inferiores a 4,5 bpw, destinadas a entornos con memoria limitada. Ademas, la model card afirma que el modelo supera a todas las lineas base de 4B o menos y lidera en conjunto frente a modelos de 9B a 15B, pero no se proporcionan cifras concretas de esas comparaciones.

## Requisitos de hardware

- Q8_0: 4,43 GB de pesos; cabe en una GPU de 12 GB con contexto de 32K segun la model card.
- Q6_K: 3,42 GB de pesos; apta para GPU de 8 GB minimo con contexto moderado.
- Q4_K_M: 2,57 GB de pesos; opcion equilibrada para GPU de 6 a 8 GB con 8K a 16K de contexto.
- Q3_K_M e IQ3_M: 2,08 a 2,17 GB; para GPU de 4 a 6 GB, con mayor degradacion de precision (Mean KL 0,206 y 0,272).
- GPU recomendadas: NVIDIA H200 para mediciones de referencia; GPU consumer de 12 GB como minimo funcional completo; GPU de 8 GB con cuantizaciones intermedias.
- Despliegue: llama.cpp `llama-server` (compilacion `1579b025` o posterior), integrado con endpoints compatibles y ejecucion nativa de las dos pasadas del modelo.
- No se proporcionan datos de latencia ni throughput.

## Comparativa con modelos similares

No se dispone de cifras de benchmarks ni de especificaciones de modelos comparables en la informacion suministrada. La model card menciona como referencias Nanbeige4.2-3B (modelo anterior, del que deriva), Nanbeige4.3-33B (profesor de la destilacion) y lineas base de 4B o menos y de 9B a 15B no identificada.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nanbeige4.3-3B-GGUF | 4,17B totales, 3B no embedding | 32K | Apache-2.0 | GGUF en Hugging Face |
| Nanbeige4.2-3B | No disponible | No disponible | No disponible | Hugging Face |
| Nanbeige4.3-33B | No disponible | No disponible | No disponible | Hugging Face |

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni idiomas oficialmente soportados; el uso multilingue debe validarse antes de produccion.
- El riesgo de alucinacion no esta cuantificado; al tratarse de un modelo de 3B, conviene aplicar verificacion externa en tareas factuales.
- Las cuantizaciones por debajo de 4,5 bpw (Q3_K_M e IQ3_M) muestran una perdida notable de fidelidad frente a BF16 (Mean KL de 0,206 y 0,272), lo que puede degradar tareas de codigo y razonamiento.
- El modo Non-Thinking es mas rapido pero puede reducir la calidad en tareas complejas; no se indican criterios de activacion.
- El modelo requiere llama.cpp `1579b025` o posterior para ejecutar correctamente las dos pasadas del bucle de capas.
- No se indica en la informacion disponible la composicion exacta de los datos de entrenamiento ni su cobertura linguistica.
- La licencia Apache-2.0 permite uso comercial y redistribucion, pero se recomienda conservar LICENSE y NOTICE del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-GGUF
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Repositorio del profesor: https://huggingface.co/Nanbeige/Nanbeige4.3-33B
- Repositorio del modelo anterior: https://huggingface.co/Nanbeige/Nanbeige4.2-3B
- Guia de ejecucion: https://modelzoo.xylolabs.com/m/nanbeige4.3-3b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Organizacion Nanbeige: https://huggingface.co/Nanbeige
- ModelScope: https://modelscope.cn/organization/nanbeige
- GitHub Nanbeige: https://github.com/Nanbeige/
- X/Twitter Nanbeige: https://x.com/nanbeige
- Discord Nanbeige: https://discord.gg/H6pNjbt8Ad
- Repositorio Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
