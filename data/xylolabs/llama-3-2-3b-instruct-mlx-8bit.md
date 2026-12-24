# Xylolabs/Llama-3.2-3B-Instruct-MLX-8bit

## Resumen

Llama-3.2-3B-Instruct-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo meta-llama/Llama-3.2-3B-Instruct, publicada por Xylolabs. El modelo base es un transformer decoder-only de 3B parametros afinado para instrucciones por Meta, y esta version esta empaquetada especificamente para ejecutarse en Apple Silicon mediante la libreria MLX y la herramienta mlx-lm. El repo ocupa 3,4 GB y requiere una revision concreta del base model (commit 0cb88a4f).

La relevancia de esta ficha radica en que ofrece una alternativa de inferencia local en Mac con calidad cercana al BF16 de referencia: segun la model card, la cuantizacion 8-bit mantiene un 98,14% de acuerdo top-1 en WikiText-2 y un 98,69% en chat frente al modelo BF16, con una divergencia KL media de 0,0013 en WikiText-2. Frente a las variantes 4-bit y 3-bit del mismo autor, la 8-bit sacrifica memoria a cambio de una fidelidad muy superior.

El modelo esta pensado para desarrolladores que despliegan chat o generacion de texto en entornos macOS con memoria unificada de 16 GB o mas, donde la ventana de contexto puede alcanzar 32K tokens. No incorpora vision, ni es un MoE, ni ofrece modo de razonamiento explicito: es un modelo de texto puro de la familia Llama 3.2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2), cuantizado a 8 bits |
| Parametros totales | 3B (modelo base); parametros efimeros no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32K tokens (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | 8 bits en MLX; los mismos pesos base se ofrecen tambien en 6, 4 y 3 bits |
| Idiomas soportados | No disponible (la etiqueta de idiomas no se especifica; el modelo base de Llama 3.2 esta orientado a ingles y varios idiomas, pero la model card no lo detalla) |
| Licencia | Llama 3.2 Community License (licencia `llama3.2`) |
| Formato de pesos | safetensors cuantizados en formato MLX (libreria `mlx`) |

## Arquitectura y entrenamiento

El modelo es una conversion cuantizada del base `meta-llama/Llama-3.2-3B-Instruct` (commit 0cb88a4f), un transformer decoder-only con atencion agrupada (GQA) y las mejoras habituales de la familia Llama 3.2. Al tratarse de una cuantizacion, no se realiza entrenamiento adicional: los pesos se convierten al formato MLX y se cuantizan a 8 bits. La model card no documenta el numero de tokens de entrenamiento del modelo original, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esos datos corresponden al modelo base de Meta y no aparecen en la informacion proporcionada.

La contribucion tecnica de esta version es la calibracion y evaluacion de la cuantizacion a 8 bits sobre el modelo base, midiendo la divergencia KL media y el acuerdo top-1 frente al BF16 de referencia en tres corpus: WikiText-2, chat y prosa held-out. La tarjeta tambien recomienda usar la variante 4-bit por debajo de 4,5 bpw cuando la memoria es limitada, lo que indica que la 8-bit es la opcion de maxima fidelidad dentro del catalogo del autor.

## Capacidades

- Generacion de texto autoregresiva y conversacional en modo instruccion.
- Razonamiento y respuesta a instrucciones propias de un modelo Instruct.
- Generacion de codigo basica y tareas de matematicas simples, limitada por el tamano de 3B.
- Soporte multilingue limitado; la model card no declara idiomas concretos.
- Compatibilidad con el tool calling definido en la familia Llama 3.2, supeditado al formato de prompt de chat que use mlx-lm.
- Sin capacidades de vision, audio ni modo de razonamiento explicito (el modelo base 3.2-3B-Instruct no es multimodal; el 3.2-11B-vision es otro modelo).
- No se anuncia soporte de modo `think` ni decodificacion especulativa especifica en la tarjeta.

## Casos de uso

- Chat local en Mac: ejecucion de un asistente conversacional sobre Apple Silicon con 32K tokens de contexto, usando `mlx_lm.generate` o `mlx_lm.chat` directamente sobre el repo, sin necesidad de GPU discreta.
- Prototipado de pipelines de texto: iteracion rapida en un portatil MacBook Air o Mac mini de 16 GB unificada para validar prompts y flujos antes de pasar a un modelo mayor.
- Asistentes de codigo embebidos: generacion de completados y explicaciones en un editor o IDE via CLI de mlx-lm, aprovechando la fidelidad 8-bit frente al BF16.
- Automatizacion de tareas de extraccion y resumen: resumen de documentos largos (hasta 32K tokens) en aplicaciones de escritorio, con latencia local y sin red.
- Filtrado y clasificacion de texto en local: tareas de etiquetado o moderacion sencilla en un entorno de desarrollo, integralles en scripts mediante la API de mlx-lm.
- Evaluacion comparativa de cuantizaciones: referencia 8-bit como patron de calidad frente a las variantes 6, 4 y 3 bits del mismo autor al decidir el compromiso memoria-calidad para un despliegue.
- Demos y pruebas de concepto offline: ejecucion sin conectividad en entornos de investigacion o docencia con Mac disponibles.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad de cuantizacion y no benchmarks de tareas (MMLU, HumanEval, GSM8K). Las cifras disponibles son divergencia KL media y acuerdo top-1 frente al BF16 de referencia:

| Cuantizacion | Tamano (GB) | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 3,414 | 0,001313 | 98,14% | 0,001379 | 98,69% | 0,001863 | 97,75% | - |
| Xylolabs MLX 6-bit | 2,766 | 0,001929 | 97,65% | 0,002904 | 97,80% | 0,002717 | 96,71% | 7/7 |
| Xylolabs MLX 4-bit (<4,5 bpw) | 1,850 | 0,037574 | 90,15% | 0,041731 | 91,31% | 0,050510 | 87,10% | - |
| Xylolabs MLX 3-bit (<4,5 bpw) | 1,680 | 0,097052 | 85,86% | 0,104113 | 86,78% | 0,112110 | 81,71% | 7/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Inferencia solo en Apple Silicon (MLX); no esta pensado para GPU NVIDIA ni CPU convencional.
- Memoria unificada recomendada: 16 GB o mas segun la tabla de la model card, con 32K de contexto en toda la gama (MacBook Air/Mac mini 16 GB hasta Mac Studio Ultra 256 GB).
- Repo de pesos: 3,4 GB. Los cuantizados 6-bit (2,77 GB), 4-bit (1,85 GB) y 3-bit (1,68 GB) del mismo autor reducen el pie de memoria.
- No aplica la comparacion con GPU consumer tipo RTX 4090 o A100 por el formato MLX; en Mac el hardware relevante es Apple Silicon.
- Despliegue: `mlx-lm` (`mlx_lm.generate`, `mlx_lm.chat`), con ejemplo oficial: `mlx_lm.generate --model Xylolabs/Llama-3.2-3B-Instruct-MLX-8bit --prompt "Hello"`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Llama-3.2-3B-Instruct-MLX-8bit (este) | 3B | 32K | Llama 3.2 Community | safetensors MLX 8-bit | Hugging Face |
| Xylolabs/Llama-3.2-3B-Instruct-MLX-6bit | 3B | 32K (no detallado) | Llama 3.2 Community | safetensors MLX 6-bit | Hugging Face |
| Xylolabs/Llama-3.2-3B-Instruct-MLX-4bit | 3B | 32K (no detallado) | Llama 3.2 Community | safetensors MLX 4-bit | Hugging Face |
| meta-llama/Llama-3.2-3B-Instruct (BF16) | 3B | 128K en la familia Llama 3.2 (no detallado en la tarjeta) | Llama 3.2 Community | safetensors BF16 | Hugging Face |

La eleccion entre las tres variantes de Xylolabs se decide por el compromiso fidelidad-memoria: la 8-bit logra 98% de acuerdo top-1 con ~3,4 GB; la 6-bit cae 0,5 puntos en top-1 y 0,5 GB el repo; la 4-bit pierde ~8 puntos de top-1 y baja a ~1,85 GB. Frente al BF16 oficial, esta version 8-bit reduce el tamano a aproximadamente la mitad sin cambio apreciable de comportamiento. No se dispone de datos de rendimiento comparado con otros modelos de 3B de terceros.

## Limitaciones y advertencias

- Licencia Llama 3.2 Community con politica de uso aceptable (USE_POLICY.md): el uso comercial esta permitido bajo las condiciones de Meta, pero no es una licencia permisiva sin restricciones.
- Riesgo de alucinacion inherente a un modelo de 3B; la cuantizacion 8-bit apenas lo agrava segun las metricas KL, pero el modelo base ya es pequeno.
- Contexto de 32K declarado para MLX; el maximo real de la familia Llama 3.2 es 128K y no hay datos en la tarjeta sobre estabilidad por encima de 32K.
- Idiomas no declarados: puede degradar en lenguas distintas del ingles; no hay evaluacion multilingue en la informacion proporcionada.
- Requiere Apple Silicon y la libreria MLX; no es portable a GPU NVIDIA ni a llama.cpp/Ollama sin reconversion.
- Posible sensibilidad al formato de prompt de chat de Llama 3.2; no especifica si se aplica el tokenizador oficial ni el tempate de chat.
- El recuento de parametros del repo no esta verificado por Hugging Face; el tamano de 3,4 GB y el peso nominal de 3B se derivan del nombre y de la model card, no de un conteo confirmado.
- Repo con muy poca traccion (258 descargas, 0 likes) y reciente; conviene verificar la validez de los pesos y reproducir la evaluacion KL antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-MLX-8bit
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Variante 6-bit: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-MLX-6bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-MLX-4bit
- Variante 3-bit: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-MLX-3bit
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/llama-3.2-3b-instruct-mlx-8bit/
- mlx-lm (repositorio): https://github.com/ml-explore/mlx-lm
- Repo de cuantizacion del autor (logo): https://github.com/XylolabsInc/tensix-bfp-gptq
