# OpenferenceLabs/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo base Qwen/Qwen4-35B-A3B, publicada por OpenferenceLabs. El modelo subyacente es un transformer de tipo Mixture of Experts (MoE) con 55.518.065.792 parametros totales (segun los safetensors del modelo base) y aproximadamente 3.000 millones de parametros activos por token, segun indica el sufijo A3B del nombre. Incorpora capacidad de vision (pipeline image-text-to-text) y una cabeza de borrador MTP (multi-token prediction) para decodificacion especulativa.

La relevancia de esta publicacion es practica: ofrece el modelo en 18 variantes de cuantizacion entre 2,76 y 16 bits por peso (desde 19,2 GB hasta 111,1 GB), lo que permite desplegarlo en hardware muy diverso, desde estaciones de trabajo con una sola GPU hasta configuraciones de menor VRAM con cuantizaciones agresivas. Ademas incluye el proyector de vision (mmproj) y la cabeza MTP como archivos complementarios, de modo que las capacidades multimodales y la decodificacion especulativa se conservan al usar llama.cpp.

Es importante senalar que el autor declara explicitamente que se trata de un "quick release, no benchmark": no se han medido perplejidad, divergencia KL, precision en tareas ni velocidad. La unica verificacion realizada es una prueba de carga y respuesta con dos preguntas triviales, que las cuantizaciones IQ1_M e IQ1_S no superan.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) con vision y cabeza MTP |
| Parametros totales | 55.518.065.792 (modelo base, safetensors) |
| Parametros activos | aproximadamente 3.000 millones (sufijo A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q5_1, Q5_0, Q4_K_M, Q4_1, Q4_0, IQ4_NL, IQ4_XS, MXFP4_MOE, Q3_K_M, IQ3_XXS, Q2_K, IQ2_M, IQ2_XXS, IQ1_M, IQ1_S |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura Mixture of Experts: de los 55.518 millones de parametros totales, solo aproximadamente 3.000 millones se activan por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso del mismo tamano. La model card del repositorio cuantizado no detalla la composicion del dataset de entrenamiento, el numero de tokens ni si se aplicaron tecnicas de RLHF o DPO; esa informacion corresponderia a la model card del modelo base, no incluida en la informacion proporcionada.

La innovacion tecnica destacable en esta publicacion es la inclusion de una cabeza MTP (multi-token prediction) como archivo separado (`mtp-Qwen4-35B-A3B-Q8_0.gguf` y `mtp-Qwen4-35B-A3B-BF16.gguf`), que habilita decodificacion especulativa en llama.cpp. Tambien se distribuye el proyector de vision en BF16 (`mmproj-Qwen4-35B-A3B-BF16.gguf`, 0,9 GB) para las capacidades image-text-to-text. Las cuantizaciones se generaron usando una importance matrix (`imatrix-Qwen4-35B-A3B.gguf`) para los tipos que la requieren. El autor indica que los pesos son los originales cuantizados, sin edicion, fine-tuning ni merge.

## Capacidades

- Generacion de texto conversacional y razonamiento general, heredados del modelo base Qwen4-35B-A3B.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con el proyector de vision incluido como archivo complementario.
- Decodificacion especulativa mediante la cabeza MTP incluida, que puede acelerar la generacion en llama.cpp.
- Capacidad de codigo y matematicas: no verificada en esta publicacion; la prueba de aritmetica simple (17 * 23) falla en las cuantizaciones IQ1_M e IQ1_S, lo que sugiere degradacion severa en los tipos de 1 bit.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue local en estacion de trabajo con GPU de 24 GB: usando Q4_K_M (35,5 GB) o IQ4_XS (30,5 GB) con offload parcial a CPU, o IQ3_XXS (25,4 GB) para ajustar mas, se puede ejecutar el modelo en llama.cpp con capacidades multimodales si se anade el mmproj.
- Servidor de inferencia con GPU profesional: las variantes Q8_0 (59,1 GB) o Q6_K (50,6 GB) caben en una A100 de 80 GB o en dos H100, y ofrecen la mayor fidelidad respecto al modelo original para entornos de produccion donde la precision importa mas que el coste.
- Aplicaciones de vision-lenguaje: con el proyector `mmproj-Qwen4-35B-A3B-BF16.gguf` se pueden construir pipelines de descripcion de imagenes, extraccion de informacion de documentos escaneados o respuesta a preguntas sobre capturas, siempre que se valide la calidad en los prompts propios, ya que no hay benchmarks publicados.
- Generacion asistida con decodificacion especulativa: integrando la cabeza MTP en llama.cpp se puede reducir la latencia en cargas de generacion larga, util para asistentes conversacionales o resumen de documentos extensos.
- Experimentacion e investigacion: la escalera completa de cuantizaciones (de 1 a 16 bits) permite estudiar la degradacion de calidad por tipo de cuantizacion, aunque el autor advierte que no ha medido perplejidad ni KL, por lo que el investigador debera hacer sus propias mediciones.
- Prototipado en hardware consumer modesto: las variantes IQ2_M (23,4 GB) e IQ2_XXS (21,2 GB) permiten probar el modelo en GPUs de 24 GB con contexto reducido, aceptando la perdida de calidad propia de 2 bits y validando antes en los prompts de interes.
- Evaluacion comparativa de formatos: los tipos Q4_0, Q4_1, Q5_0, Q5_1 e IQ4_NL incluidos permiten comparar el rendimiento de formatos enteros clasicos frente a los K-quants en distintos backends y rutas de hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor declara explicitamente que no se han medido perplejidad, divergencia KL, precision en tareas ni velocidad para ningun archivo. La unica verificacion es la prueba de carga y respuesta descrita en la model card:

| Archivo | Tamano | Bits medios por peso | Prueba de carga y respuesta |
|---|---:|---:|---|
| BF16 | 111,1 GB | 16,00 | no ejecutada |
| Q8_0 | 59,1 GB | 8,51 | pasa |
| Q6_K | 50,6 GB | 7,29 | pasa |
| Q5_K_M | 40,4 GB | 5,82 | pasa |
| Q5_1 | 41,8 GB | 6,02 | pasa |
| Q5_0 | 38,4 GB | 5,53 | pasa |
| Q4_K_M | 35,5 GB | 5,12 | pasa |
| Q4_1 | 34,9 GB | 5,03 | pasa |
| Q4_0 | 31,6 GB | 4,54 | pasa |
| IQ4_NL | 31,6 GB | 4,55 | pasa |
| IQ4_XS | 30,5 GB | 4,39 | pasa |
| MXFP4_MOE | 42,0 GB | 6,04 | pasa |
| Q3_K_M | 28,5 GB | 4,11 | pasa |
| IQ3_XXS | 25,4 GB | 3,65 | pasa |
| Q2_K | 24,7 GB | 3,55 | pasa |
| IQ2_M | 23,4 GB | 3,36 | pasa |
| IQ2_XXS | 21,2 GB | 3,05 | pasa |
| IQ1_M | 19,9 GB | 2,87 | falla (respondio 397 a 17 * 23) |
| IQ1_S | 19,2 GB | 2,76 | falla (respondio 413 a 17 * 23) |

## Requisitos de hardware

- VRAM estimada para inferencia: depende del archivo. Q8_0 requiere al menos 59,1 GB de VRAM para caber completamente en GPU; Q4_K_M, 35,5 GB; IQ4_XS, 30,5 GB; IQ2_XXS, 21,2 GB. A estas cifras hay que sumar el espacio para el contexto KV y, si se usa vision, el proyector (0,9 GB) y la cabeza MTP (2,0 o 3,8 GB).
- GPU recomendadas: A100 80 GB o H100 80 GB para Q8_0 y Q6_K; dos GPU de 40-48 GB para Q5_K_M y Q4_K_M; una GPU de 24 GB (RTX 4090, L4, A10G) para IQ3_XXS e inferiores con offload parcial o contexto reducido.
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) con IQ3_XXS (25,4 GB, requiere offload parcial de algunos tensores) o IQ2_M (23,4 GB) e IQ2_XXS (21,2 GB); en GPUs de 16 GB solo con offload sustancial a CPU y contexto muy limitado.
- Opciones de despliegue: llama.cpp (llama-server, llama-cli) es el runtime de referencia para estos archivos; tambien Ollama y otros frontends basados en llama.cpp. vLLM y TGI no consumen GGUF de forma nativa para este modelo segun la informacion disponible.
- Latencia y throughput: no disponibles. El autor no ha medido velocidad para ningun archivo.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 55.518.065.792 | aproximadamente 3.000 millones | no disponible | Apache-2.0 | safetensors |
| Qwen4-35B-A3B-GGUF (este) | 55.518.065.792 | aproximadamente 3.000 millones | no disponible | Apache-2.0 | GGUF |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa de rendimiento con alternativas.

## Limitaciones y advertencias

- Sin benchmarks: el autor declara que no se han medido perplejidad, divergencia KL, precision en tareas ni velocidad. Cualquier afirmacion de calidad debe validarse con evaluacion propia.
- Cuantizaciones de 1 bit no fiables: IQ1_M e IQ1_S fallan la prueba aritmetica basica (17 * 23) y el autor recomienda no usarlas. Estan publicadas solo por completitud.
- Cuantizaciones de 2 y 3 bits experimentales: el autor advierte que no ha medido la perdida de calidad de Q2_K, IQ2_M, IQ2_XXS, Q3_K_M e IQ3_XXS; conviene probarlas en los prompts propios antes de confiar en ellas.
- MXFP4_MOE experimental en este modelo: no hay medicion que lo compare con los tipos enteros.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no cuantificado en esta publicacion.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Limitaciones de contexto e idioma: no disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el usuario debe verificar las condiciones del modelo base Qwen/Qwen4-35B-A3B, que no se detallan en esta model card.
- Caveat de produccion: al ser una publicacion rapida sin validacion de calidad, no se recomienda desplegar en produccion sin una evaluacion previa en el dominio de uso concreto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OpenferenceLabs/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Sitio de Openference: https://openference.com
- Documentacion de Openference Labs: https://labs.openference.com
- Discord de la comunidad: https://discord.gg/tcPyZuwB9Y
