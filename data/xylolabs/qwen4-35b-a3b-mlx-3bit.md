# Xylolabs/Qwen4-35B-A3B-MLX-3bit

## Resumen
Xylolabs/Qwen4-35B-A3B-MLX-3bit es una cuantizacion a 3 bits en el formato MLX del modelo Qwen/Qwen4-35B-A3B, orientada a la libreria `mlx-lm` y al servidor `oMLX` en Apple Silicon. El modelo original Qwen4-35B-A3B es un MoE de Qwen (35.000 millones de parametros totales, 3.000 millones activos) construido sobre la arquitectura Qwen4, que combina atencion lineal y atencion dispersa para reducir el coste de la cache KV en secuencias largas y habilitar ventanas nativas de hasta 1.000.000 de tokens.

Este repositorio publica una version solo texto (pese a que el pipeline se declara `image-text-to-text`) cuantizada a 3 bits, con un peso total de 28,7 GB y un drafter MTP de 8 bits de 913 MB para decodificacion especulativa. La relevancia de esta variante es que permite ejecutar un MoE de 35B en equipos Apple con memoria unificada de 48 GB o 64 GB, con contextos de 32K, y escalar hasta 128K y 256K en Mac Studio de 128 GB y 256 GB respectivamente. La licencia es Apache 2.0 y las descargas registradas son 2.630 en el momento de la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4: hibridacion de atencion lineal y atencion dispersa, MoE con embeddings de n-gramas |
| Parametros totales | 35B (35B-A3B, segun nombre del modelo base) |
| Parametros activos | 3B (aproximado, segun la convencion A3B del nombre) |
| Longitud de contexto | Hasta 1.000.000 de tokens en la arquitectura nativa; el repo documenta despliegues practicos de 32K/128K/256K segun memoria |
| Tipos de cuantizacion | 3 bits (esta variante); en la misma familia: 4, 6 y 8 bits. Drafter MTP en 8 bits |
| Idiomas soportados | no disponible (la model card original no lista idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors); libreria `mlx`; requiere `mlx >= 0.32.5` y `mlx-lm` con soporte Qwen4 (PR #2140) |

## Arquitectura y entrenamiento
El modelo base Qwen4-35B-A3B se apoya en la arquitectura Qwen4, que segun la propia model card combina atencion lineal y atencion dispersa ("hybrid of linear attention and sparse attention") para reducir huella de cache y acelerar la inferencia en secuencias largas, permitiendo una ventana nativa de 1.000.000 de tokens. Ademas incorpora embeddings de n-gramas para mejorar la calidad sin anadir computo ni memoria de acelerador. Se trata de un modelo MoE con 35B de parametros totales y unos 3B activos por token (la nomenclatura A3B lo indica; el dato exacto de parametros activos no figura en la documentacion aportada).

Los datos de entrenamiento no se detallan en la informacion proporcionada (numero de tokens, composicion del dataset, uso de RLHF/DPO, etc.). El modelo es un "post-trained model" segun la model card original, y la familia Qwen4 se orienta explicitamente a tareas agenticas de largo alcance ("long-horizon agentic") y a generacion de codigo para entregables visuales y creativos. Esta variante de Xylolabs no reentrena el modelo: convierte los pesos a MLX y los cuantiza a 3 bits, anadiendo un drafter MTP (multi-token prediction) en 8 bits (`model-mtp.safetensors`, 913 MB, 76 tensores `mtp.*`) para decodificacion especulativa en `oMLX >= 0.8.6rc1`.

## Capacidades
- Generacion de texto conversacional (pipeline `conversational`).
- Razonamiento multi-paso y tareas agenticas de largo horizonte, segun el enfoque de la familia Qwen4.
- Generacion de codigo, incluida la orientacion del modelo base a desarrollo de frontend, modelado 3D y desarrollo de juegos con herramientas profesionales.
- Contexto largo: la arquitectura soporta hasta 1.000.000 de tokens; en este repo, segun memoria disponible, 32K/128K/256K.
- Cuantizacion solo texto: aunque el pipeline figure como `image-text-to-text`, la model card indica explicitamente "Text-only MLX 3-bit quantization".
- Decodificacion especulativa mediante drafter MTP de 8 bits (en `oMLX`).
- Capacidades multilingues: no disponibles (la model card original no lista idiomas).
- Tool calling / function calling: no documentado explicitamente en la informacion proporcionada.

## Casos de uso
- Asistente de codigo local en portatil Apple: con 28,7 GB de peso cabe en un MacBook Pro o Mac mini con 48 GB de memoria unificada, permitiendo autocompletado y generacion de codigo sin conexion en un flujo de desarrollo personal.
- Analisis de documentos extensos en un Mac Studio: con 128 GB de memoria unificada se habilitan 128K de contexto, adecuado para resumir repositorios, expedientes o bases de conocimiento completas dentro de un unico prompt.
- Desarrollo frontend asistido: dado el foco del modelo base en entregables creativos y de software con herramientas, se pueden generar componentes, prototipos y scripts integrables en pipelines locales de prototipado.
- Experimentacion con arquitecturas hibridas de atencion en investigacion: util como referencia para medir coste y calidad de una cuantizacion de 3 bits frente a BF16, con las metricas KL y top-1 publicadas por el autor.
- Evaluacion comparativa de cuantizaciones: el repo publica tablas de KL y top-1 para 3, 4, 6 y 8 bits, por lo que sirve para estudios de trade-off entre tamano y fidelidad en WikiText-2, Chat y un conjunto held-out de coreano, codigo y prosa.
- Inferencia local con decodificacion especulativa: activando `mtp_enabled = true` en `oMLX >= 0.8.6rc1` se puede reducir la latencia en generaciones largas en Apple Silicon.
- Prototipado de asistentes conversacionales con contexto medio (32K) en equipos de 48-64 GB, para pruebas de concepto sin depender de una API externa.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card publica, en cambio, metricas de fidelidad de cuantizacion frente a la referencia BF16 en `mlx-lm`:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Held-out KL | Held-out top-1 | 7-Q check |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX-8bit | 60,26 GB | 0,026875 | 93,37% | 0,012320 | 0,027814 | 94,05% | 7/7 |
| Xylolabs MLX-6bit | 47,09 GB | 0,029675 | 93,21% | 0,015203 | 0,033112 | 93,65% | 7/7 |
| Xylolabs MLX-4bit | 35,73 GB | 0,053613 | 90,36% | 0,031849 | 0,063852 | 91,72% | 6/7 |
| Xylolabs MLX-3bit | 28,67 GB | 0,116015 | 86,54% | 0,066542 | 0,156930 | 86,83% | 6/7 |

## Requisitos de hardware
- Memoria: el repo ocupa 28,7 GB de pesos; segun la tabla del autor, con 48 GB unificados se recomienda contexto de 32K, con 64 GB tambien 32K, con 128 GB hasta 128K y con 256 GB hasta 256K.
- GPU recomendadas: hardware Apple Silicon (M4/M5 Max en MacBook Pro, Mac mini y Mac Studio; M5 Ultra en Mac Studio). No se documenta soporte para GPU NVIDIA en esta variante, que esta empaquetada para MLX.
- Cabe en GPU de consumo: si, siempre que sea Apple Silicon con memoria unificada de 48 GB o superior (MacBook Pro/Mac mini M4/M5 Max). No es compatible con tarjetas NVIDIA de consumo por el formato MLX.
- Opciones de despliegue: `mlx-lm` (PR #2140) y `oMLX >= 0.8.6rc1`; se requiere `mlx >= 0.32.5`. No aplica vLLM, llama.cpp, Ollama ni TGI para estos pesos, aunque el modelo base Qwen4-35B-A3B si es compatible con Transformers, vLLM y SGLang en su formato original.
- Latencia y throughput: no disponibles como cifras numericas; la model card solo indica que el drafter MTP en `oMLX` sirve para decodificacion especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / memoria | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen4-35B-A3B-MLX-3bit | 35B totales, ~3B activos | Native 1M; 32K-256K segun RAM | MLX 3 bits, 28,7 GB | Apache 2.0 | Solo texto; top-1 86,5% en WikiText-2 |
| Xylolabs/Qwen4-35B-A3B-MLX-4bit | 35B totales, ~3B activos | Native 1M; 32K-256K segun RAM | MLX 4 bits, 35,7 GB | Apache 2.0 | Top-1 90,4%; 6/7 en 7-Q check |
| Xylolabs/Qwen4-35B-A3B-MLX-6bit | 35B totales, ~3B activos | Native 1M | MLX 6 bits, 47,1 GB | Apache 2.0 | Top-1 93,2%; 7/7 en 7-Q check |
| Xylolabs/Qwen4-35B-A3B-MLX-8bit | 35B totales, ~3B activos | Native 1M | MLX 8 bits, 60,3 GB | Apache 2.0 | Top-1 93,4%; referencia de maxima fidelidad del repo |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, ~3B activos | Native 1M | Safetensors Transformers (BF16) | Apache 2.0 | Multiplataforma: Transformers, vLLM, SGLang, TokenSpeed |

No se dispone de datos de rendimiento de tareas ni de otros modelos comparables fuera de la propia familia; el dato de comparativa disponible se limita a las metricas de fidelidad de las distintas cuantizaciones publicadas por el autor.

## Limitaciones y advertencias
- Es una cuantizacion a 3 bits: la degradacion frente a BF16 es notable (KL en WikiText-2 de 0,116 y top-1 de 86,54%, frente a 0,0269 y 93,37% en 8 bits). Para tareas sensibles a la precision conviene evaluar 4 o 6 bits.
- Solo texto: aunque el pipeline declarado sea `image-text-to-text`, la model card indica explicitamente que el paquete es una cuantizacion de pesos solo texto; no se debe asumir capacidad de vision.
- Dependencia de Apple Silicon: los pesos estan en MLX y no se pueden ejecutar con vLLM, llama.cpp, Ollama ni TGI. El despliegue exige `mlx >= 0.32.5` y una version de `mlx-lm` con el PR #2140, o `oMLX >= 0.8.6rc1`.
- Contexto practico limitado por memoria: con 48-64 GB unificados solo se recomienda 32K, muy lejos del 1M nativo; el contexto maximo depende del equipo.
- Idiomas no documentados: la model card no lista los idiomas soportados; el conjunto held-out menciona coreano, codigo y prosa, pero no hay listado oficial de cobertura linguistica.
- Riesgo de alucinacion: no hay documentacion especifica sobre evaluacion de alucinacion ni tasas de error; como cualquier LLM, es susceptible, especialmente con una cuantizacion agresiva.
- Sesgos: no se aporta informacion sobre sesgos conocidos; se aplica el caveat general de los modelos Qwen entrenados con datos web.
- Licencia: Apache 2.0, permisiva para uso comercial, pero se recomienda revisar avisos de terceros y el `LICENSE` incluido en el repo.
