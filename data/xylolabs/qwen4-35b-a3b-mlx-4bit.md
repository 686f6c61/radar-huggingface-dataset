# Xylolabs/Qwen4-35B-A3B-MLX-4bit

## Resumen

Xylolabs/Qwen4-35B-A3B-MLX-4bit es una cuantizacion a 4 bits en formato MLX del modelo Qwen/Qwen4-35B-A3B, un modelo de lenguaje causal de tipo Mixture-of-Experts (MoE) desarrollado por Qwen (Alibaba). La cuantizacion ha sido realizada por Xylolabs para ejecucion en Apple Silicon mediante la libreria MLX, y esta orientada exclusivamente a texto: el codificador de vision y el modulo MTP del modelo original se han omitido durante la conversion.

El modelo base Qwen4-35B-A3B pertenece a la serie Qwen4, que introduce una arquitectura hibrida de atencion lineal y atencion dispersa (sparse attention) disenada para reducir el coste de la cache KV en secuencias largas, junto con embeddings de n-gramas para mejorar la calidad sin incrementar el computo. La nomenclatura A3B indica un modelo MoE con aproximadamente 3.000 millones de parametros activos sobre un total de 35.000 millones, lo que permite una inferencia comparativamente barata pese al tamano total del modelo.

La relevancia de esta ficha radica en que ofrece una via practica de ejecutar un modelo de la familia Qwen4 en hardware Apple Silicon con memoria unificada, con datos de degradacion por cuantizacion medidos frente a la referencia BF16, y con una licencia Apache 2.0 permisiva para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal Mixture-of-Experts (MoE) con atencion hibrida (lineal + dispersa); cuantizacion MLX 4-bit |
| Parametros totales | 35B (segun nomenclatura del modelo base; recuento sin verificar en el repo) |
| Parametros activos | 3B (segun nomenclatura A3B del modelo base) |
| Longitud de contexto | Hasta 256K en funcion de la memoria unificada disponible (32K con 64 GB, 128K con 128 GB, 256K con 256 GB); el modelo base declara ventana nativa de 1.000.000 de tokens |
| Tipos de cuantizacion | 4-bit MLX (el repo incluye variantes 8-bit, 6-bit, 4-bit y 3-bit en la tabla comparativa del autor) |
| Idiomas soportados | No disponible (la model card menciona evaluacion en coreano, codigo y prosa como conjuntos held-out) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), tamano del repo 34.8 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un modelo de lenguaje causal con arquitectura Mixture-of-Experts. Segun la model card del modelo base, Qwen4 combina atencion lineal y atencion dispersa, lo que reduce el tamano de la cache KV y acelera la inferencia en secuencias largas, habilitando una ventana de contexto nativa de 1.000.000 de tokens. Ademas incorpora embeddings de n-gramas para mejorar la calidad del modelo sin incrementar el computo ni la memoria del acelerador.

La model card del modelo base indica que Qwen4 se ha desarrollado con enfasis en capacidades agenticas de largo horizonte, eficiencia de tokens (menos rondas de interaccion y razonamiento mas conciso por nivel de esfuerzo) y generacion de codigo para entregables visuales y creativos (desarrollo frontend, modelado 3D, desarrollo de juegos). No se dispone en la informacion proporcionada del numero de tokens de entrenamiento, la composicion del dataset ni del detalle de las etapas de post-entrenamiento (RLHF, DPO u otras).

La version cuantizada por Xylolabs convierte los pesos de texto a MLX y los cuantiza a 4 bits, omitiendo el codificador de vision y el modulo MTP del modelo original. Requiere `mlx >= 0.32.5` y `mlx-lm` con soporte para Qwen4 (PR #2140).

## Capacidades

- Generacion de texto conversacional y continuacion de texto en ingles y otros idiomas (idiomas exactos no disponibles).
- Razonamiento de multiples pasos y modo de pensamiento (thinking) con niveles de esfuerzo, segun la documentacion del modelo base.
- Generacion de codigo, incluido codigo para entregables visuales y creativos (frontend, 3D, juegos) segun la model card del modelo base.
- Capacidades agenticas de largo horizonte y ejecucion de tareas sostenidas, segun el modelo base.
- Soporte de tool calling / function calling: no confirmado explicitamente para esta cuantizacion; el modelo base se sirve en Qwen Cloud con herramientas integradas.
- Capacidades multilingues: no disponibles en detalle; la evaluacion de cuantizacion incluye un conjunto held-out de coreano, codigo y prosa.
- Vision: no soportada en esta cuantizacion (el codificador de vision se omitio).
- Contexto largo: hasta 256K tokens en funcion de la memoria disponible en Apple Silicon.

## Casos de uso

- Asistente de programacion local en Mac: el modelo puede generar y revisar codigo en un flujo conversacional, aprovechando la ventana de contexto de 32K a 256K tokens para mantener el contexto de un repositorio o de una sesion de depuracion larga, con la ventaja de ejecucion completamente local en Apple Silicon.
- Agente autonomo de tareas de conocimiento en local: con capacidades agenticas de largo horizonte y contexto extendido, puede encadenar multiples pasos de planificacion y ejecucion (busqueda, edicion de ficheros, resumenes) sin salir del equipo, reduciendo la exposicion de datos a servicios en la nube.
- Atencion al cliente y chat multi-turno: la ventana de contexto de 32K-128K permite mantener historiales largos de conversacion y documentos de referencia en el mismo prompt, con latencia adecuada en chips M4/M5 Max o Ultra.
- Generacion de codigo para frontend y prototipado creativo: el modelo base destaca en codigo para entregables visuales; la cuantizacion 4-bit permite iterar rapidamente en un MacBook Pro sin depender de GPU externa.
- Procesamiento de documentos largos y analisis de codigo: con 128K-256K tokens de contexto en Mac Studio, se pueden resumir o consultar bases de codigo, informes o libros completos en una sola pasada.
- Evaluacion e investigacion de cuantizacion: el repo publica metricas de divergencia KL y acuerdo top-1 frente a BF16 en WikiText-2, Chat y un conjunto held-out, lo que lo convierte en una referencia practica para estudiar el impacto de la cuantizacion 4-bit en modelos MoE.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse localmente con pesos Apache 2.0, es apto para prototipos en sectores regulados donde no se permite enviar datos a APIs externas.

## Benchmarks y rendimiento

La model card del autor publica metricas de fidelidad de la cuantizacion frente a la referencia BF16 en `mlx-lm`, medidas en WikiText-2 (80 chunks), Chat (40 chunks) y un conjunto held-out de coreano/codigo/prosa (40 chunks):

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Held-out KL | Top-1 | 7-Q check |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX-8bit | 59.35 GB | 0.026875 | 93.37% | 0.012320 | 0.027814 | 94.05% | 7/7 |
| Xylolabs MLX-6bit | 46.17 GB | 0.029675 | 93.21% | 0.015203 | 0.033112 | 93.65% | 7/7 |
| Xylolabs MLX-4bit | 34.81 GB | 0.053613 | 90.36% | 0.031849 | 0.063852 | 91.72% | 6/7 |
| Xylolabs MLX-3bit | 27.76 GB | 0.116015 | 86.54% | 0.066542 | 0.156930 | 86.83% | 6/7 |

No se han publicado en la informacion disponible resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) para el modelo base Qwen4-35B-A3B ni para esta cuantizacion.

## Requisitos de hardware

- Memoria unificada necesaria para los pesos: 34.8 GB (tamano del repo de la cuantizacion 4-bit), mas overhead de cache KV y activaciones.
- MacBook Pro / Mac mini con M4/M5 Max y 48 GB de memoria unificada: ejecuta el fichero de 34.8 GB, pero requiere elevar el limite de memoria de GPU de macOS.
- MacBook Pro / Mac Studio con M4/M5 Max y 64 GB: ejecuta el modelo con contexto de 32K.
- Mac Studio M5 Max con 128 GB: contexto de 128K.
- Mac Studio M5 Ultra con 256 GB: contexto de 256K.
- No es compatible con GPU NVIDIA o AMD en su forma actual: los pesos estan en formato MLX y la libreria de ejecucion es MLX, exclusiva de Apple Silicon.
- Opciones de despliegue: `mlx-lm` (requiere `mlx >= 0.32.5` y la PR #2140 de mlx-lm con soporte Qwen4). No se indica soporte para vLLM, llama.cpp, Ollama ni TGI en formato MLX; el modelo base en formato Transformers si es compatible con Transformers, vLLM, SGLang y TokenSpeed segun la model card original.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen4-35B-A3B-MLX-4bit | 35B totales, 3B activos (MoE) | Hasta 256K segun memoria (base: 1M nativo) | 4-bit MLX, safetensors, 34.8 GB | Apache 2.0 | Hugging Face (este repo) |
| Xylolabs/Qwen4-35B-A3B-MLX-8bit | 35B totales, 3B activos (MoE) | Igual que el base | 8-bit MLX, 59.35 GB | Apache 2.0 | Hugging Face (mismo autor) |
| Xylolabs/Qwen4-35B-A3B-MLX-6bit | 35B totales, 3B activos (MoE) | Igual que el base | 6-bit MLX, 46.17 GB | Apache 2.0 | Hugging Face (mismo autor) |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, 3B activos (MoE) | 1.000.000 tokens nativo | BF16, Transformers | Apache 2.0 | Hugging Face / Qwen Cloud |

No se dispone en la informacion proporcionada de datos comparativos con modelos de otras familias (por ejemplo, Llama, Mistral o DeepSeek) en cuanto a parametros, contexto o rendimiento.

## Limitaciones y advertencias

- La cuantizacion 4-bit introduce degradacion medible: KL de 0.053613 en WikiText-2 y 0.063852 en el conjunto held-out frente a BF16, con acuerdo top-1 del 90.36% y 91.72% respectivamente, y 6/7 en el chequeo de 7 preguntas. Para tareas sensibles a la precision conviene evaluar la variante 6-bit u 8-bit.
- El codificador de vision y el modulo MTP se han omitido: el modelo no procesa imagenes y no dispone del modulo de prediccion multi-token del modelo original.
- El modelo es exclusivo de Apple Silicon (MLX); no puede desplegarse en GPU NVIDIA/AMD ni en servidores x86 con CUDA en este formato.
- En equipos con 48 GB de memoria unificada es necesario elevar el limite de memoria de GPU de macOS, lo que puede afectar a la estabilidad del sistema.
- La longitud de contexto efectiva depende de la memoria disponible (32K con 64 GB, 128K con 128 GB, 256K con 256 GB), muy por debajo de la ventana nativa de 1.000.000 de tokens del modelo base.
- Riesgo de alucinacion: no se han publicado tasas de alucinacion ni evaluaciones de seguridad en la informacion disponible.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no se detalla la lista completa; la evaluacion held-out incluye coreano, codigo y prosa, pero no se garantiza cobertura de todos los idiomas.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion; no obstante, el modelo base y la cuantizacion deben conservar los avisos de licencia.
- El recuento de parametros de 35B/3B procede de la nomenclatura del modelo base y no esta verificado en el repositorio de la cuantizacion.

## Enlaces

- Repositorio Hugging Face de la cuantizacion: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud, modelo qwen4-35b-a3b: https://www.qwencloud.com/models/qwen4-35b-a3b
- PR de mlx-lm con soporte Qwen4: https://github.com/ml-explore/mlx-lm/pull/2140
- Repositorio de referencia del autor (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
- Ficheros de metricas citados en la model card: BENCHMARKS.md y accuracy-by-size.csv (en el propio repositorio de Hugging Face)
