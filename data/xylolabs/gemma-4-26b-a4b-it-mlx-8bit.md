# Xylolabs/gemma-4-26B-A4B-it-MLX-8bit

## Resumen

Xylolabs/gemma-4-26B-A4B-it-MLX-8bit es una cuantizacion en 8 bits del modelo google/gemma-4-26B-A4B-it, publicada por Xylolabs y empaquetada en formato MLX para su uso con la libreria mlx-lm en hardware Apple Silicon. El modelo base es un transformer de tipo mixture-of-experts (MoE) con 25.233.053.440 parametros totales (segun los safetensors del repo) y 4B de parametros activos por token, segun indica el propio nombre del checkpoint (A4B). Esta version elimina la torre de vision del modelo original y conserva unicamente los pesos de texto, por lo que su ambito es la generacion de texto conversacional.

La relevancia de esta ficha es doble: por un lado, ofrece una ruta de despliegue local en Mac para un modelo de gran tamano con licencia Apache 2.0; por otro, la model card publica mediciones de fidelidad de cuantizacion (divergencia KL y top-1 agreement) frente al BF16 de referencia, lo que permite evaluar la perdida de calidad de forma objetiva. El repo ocupa 26,8 GB y esta pensado para equipos con 128 GB o mas de memoria unificada.

Al tratarse de una cuantizacion y no de un modelo entrenado desde cero, no hay datos propios de entrenamiento, dataset ni proceso de RLHF: todo ello corresponde al modelo base de Google, sobre el que esta ficha no dispone de informacion detallada en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE); pesos de texto unicamente, sin torre de vision |
| Parametros totales | 25.233.053.440 (25,2B) |
| Parametros activos | 4B (segun la nomenclatura A4B del checkpoint) |
| Longitud de contexto | 32K (segun la tabla de hardware de la model card) |
| Tipos de cuantizacion | 8 bits (esta version); existe una variante MLX 4-bit de 14,47 GB |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx-lm 0.32.2) |

## Arquitectura y entrenamiento

El checkpoint es una conversion a MLX y cuantizacion a 8 bits de google/gemma-4-26B-A4B-it. La arquitectura subyacente es un transformer con mezcla de expertos: 25,2B parametros totales con 4B activos por token, lo que reduce el coste de computo por token frente a un modelo denso del mismo tamano. Xylolabs indica explicitamente que ha excluido la torre de vision, de modo que el grafo resultante solo procesa texto. La cuantizacion se aplica sobre los pesos en safetensors y se distribuye con la libreria mlx-lm en su version 0.32.2.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si el modelo base uso RLHF, DPO u otras tecnicas de alineacion; esos datos pertenecen a la model card de Google y no estan incluidos en la documentacion proporcionada. La innovacion tecnica documentada por el autor es la evaluacion de fidelidad de la cuantizacion: la model card compara la divergencia KL y el top-1 agreement de distintas conversiones (MLX 4-bit y 8-bit propias, lmstudio-community y mlx-community) contra un GGUF BF16 de llama.cpp usado como referencia sobre texto con plantilla de chat.

## Capacidades

- Generacion de texto conversacional en formato chat, segun el pipeline text-generation y la plantilla de chat referenciada en las mediciones.
- Razonamiento y respuesta multi-turno: el modelo base es una variante instruct (sufijo -it), orientada a seguir instrucciones.
- Procesamiento de contexto largo de hasta 32K tokens, segun la tabla de hardware de la model card.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Vision: no soportada en esta version, ya que la torre de vision fue eliminada en la conversion.
- Modo thinking, audio u otras capacidades especiales: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en Mac: con 26,8 GB de pesos en 8 bits y 32K de contexto, el modelo puede mantener conversaciones multi-turno en un equipo Apple Silicon con 128 GB de memoria unificada, sin depender de servicios en la nube.
- Procesamiento de documentos largos: la ventana de 32K permite resumir o extraer informacion de contratos, informes o transcripciones que no caben en modelos de contexto corto, ejecutando todo el pipeline en local.
- Prototipado de aplicaciones de texto en entornos de desarrollo con macOS: al integrarse con mlx-lm mediante un unico comando (`mlx_lm.generate`), sirve para validar prompts y flujos conversacionales antes de desplegar en infraestructura de produccion.
- Generacion de codigo y explicaciones tecnicas: el modelo base es una variante instruct de proposito general; puede usarse como asistente de programacion en editores o scripts locales, aunque no hay benchmarks publicados que cuantifiquen su rendimiento en codigo.
- Investigacion sobre cuantizacion: las metricas de KL y top-1 de la model card permiten usar este checkpoint como referencia para estudiar el impacto de la cuantizacion 8-bit frente a 4-bit y BF16 en tareas de texto.
- Escenarios con requisitos de privacidad: al ejecutarse integramente en hardware local y bajo licencia Apache 2.0, es apto para prototipos donde los datos no pueden salir del equipo, como borradores internos o analisis de documentacion confidencial.
- Despliegue en estaciones de trabajo Apple de gama alta: la tabla del autor cubre equipos de 128, 256 y 512 GB de memoria unificada, lo que permite estandarizar un mismo checkpoint en flotas de Mac Studio o Mac Pro.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros). Lo que si publica son metricas de fidelidad de cuantizacion frente al BF16 de referencia de llama.cpp, sobre texto con plantilla de chat:

| Version | Tamano | KL divergence | Top-1 agreement |
|---|---:|---:|---:|
| MLX 8-bit (este repo) | 26,81 GB | 0,005099 | 97,60% |
| lmstudio-community 8-bit | 26,81 GB | 0,009752 | 96,55% |
| mlx-community 8-bit | 26,81 GB | 0,009919 | 96,48% |
| MLX 4-bit | 14,47 GB | 0,076783 | 90,14% |
| lmstudio-community 4-bit | 14,47 GB | 0,155729 | 86,64% |
| mlx-community 4-bit | 14,20 GB | 0,217976 | 84,12% |
| BF16 (referencia) | 50,51 GB | — | — |

Segun estos datos, la version 8-bit de Xylolabs obtiene la menor divergencia KL y el mayor top-1 agreement de todas las conversiones comparadas, con una perdida de aproximadamente el 2,4% en top-1 respecto al BF16. No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: 26,8 GB para los pesos en 8 bits; la model card recomienda equipos Apple Silicon con 128 GB, 256 GB o 512 GB de memoria unificada para un contexto de 32K.
- GPU recomendadas: hardware Apple Silicon con memoria unificada; no se documenta soporte para GPU NVIDIA o AMD en esta conversion MLX.
- GPU de consumo: cabe en Mac con 128 GB o mas de memoria unificada; no se indica compatibilidad con equipos de menor memoria ni con GPUs de consumo tipo RTX 4090 (24 GB), que en cualquier caso no ejecutan MLX de forma nativa.
- Opciones de despliegue: mlx-lm 0.32.2 mediante `mlx_lm.generate`; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Alternativa de menor huella: la variante MLX 4-bit de 14,47 GB reduce el requisito de memoria a costa de una perdida notable de fidelidad (KL 0,076783, top-1 90,14%).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-26B-A4B-it-MLX-8bit | 25,2B totales / 4B activos | 32K | MLX 8-bit | Apache 2.0 | Mejor KL (0,005099) y top-1 (97,60%) de la comparativa del autor |
| mlx-community 8-bit (gemma-4-26B-A4B-it) | 25,2B totales / 4B activos | no disponible | MLX 8-bit | Apache 2.0 | KL 0,009919; top-1 96,48%; 26,81 GB |
| lmstudio-community 8-bit (gemma-4-26B-A4B-it) | 25,2B totales / 4B activos | no disponible | 8-bit | Apache 2.0 | KL 0,009752; top-1 96,55%; 26,81 GB |
| Xylolabs/gemma-4-26B-A4B-it-MLX-4bit | 25,2B totales / 4B activos | 32K | MLX 4-bit | Apache 2.0 | 14,47 GB; KL 0,076783; top-1 90,14% |

Las tres alternativas de 8 bits derivan del mismo modelo base y comparten arquitectura, parametros y licencia; la diferencia medible esta en la fidelidad de la cuantizacion. No se dispone de informacion sobre modelos de otras familias (por ejemplo, densos de tamano comparable) para ampliar la comparativa.

## Limitaciones y advertencias

- Es una cuantizacion, no un modelo original: la calidad queda acotada por el proceso de cuantizacion 8-bit, con un top-1 agreement del 97,60% frente al BF16. Las tareas sensibles a tokens poco probables pueden degradarse.
- Sin vision: la torre de vision fue eliminada, por lo que no puede procesar imagenes aunque el modelo base si pudiera.
- Solo texto y solo MLX: el checkpoint esta pensado para mlx-lm en Apple Silicon; no es directamente utilizable en ecosistemas CUDA, vLLM o llama.cpp sin conversion adicional.
- Idiomas no documentados: la model card no especifica la cobertura linguistica; no debe asumirse un rendimiento multilingue sin evaluacion previa.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad ni de sesgos para esta conversion; como todo modelo generativo, puede producir contenido incorrecto con apariencia de verosimilitud.
- Sin datos de alineacion: no se documenta el proceso de RLHF/DPO del modelo base ni sus efectos, por lo que el comportamiento en produccion debe validarse con pruebas propias.
- Requisito de memoria elevado: 26,8 GB de pesos mas el coste del contexto de 32K exigen equipos de 128 GB o mas; no es viable en portatiles con menos memoria unificada.
- Licencia: Apache 2.0 permite uso comercial, pero deben conservarse los avisos de licencia y el fichero NOTICE del autor, y verificarse las condiciones del modelo base de Google.
- Madurez: el repo tiene 161 descargas, 0 likes y fue creado el 2026-11-27, por lo que su adopcion y validacion por la comunidad son todavia limitadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-MLX-8bit
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Grafico de divergencia KL: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-MLX-8bit/resolve/main/accuracy-kl-dark.png
- Grafico de top-1 agreement: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-MLX-8bit/resolve/main/accuracy-top1-dark.png
- Grafico de KL en texto sin plantilla: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-MLX-8bit/resolve/main/accuracy-rawtext-kl-dark.png
