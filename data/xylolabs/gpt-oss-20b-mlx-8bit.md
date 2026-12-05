# Xylolabs/gpt-oss-20b-MLX-8bit

## Resumen

Xylolabs/gpt-oss-20b-MLX-8bit es una cuantizacion en 8 bits del modelo openai/gpt-oss-20b, empaquetada en formato MLX para su ejecucion en hardware Apple Silicon mediante la libreria mlx-lm. El modelo base, desarrollado por OpenAI, es un transformer de 20.914.755.648 parametros (aproximadamente 20,9 mil millones) publicado bajo licencia Apache 2.0. Esta version concreta la mantiene el usuario Xylolabs y su proposito es ofrecer una inferencia mas ligera y rapida en Macs con chip M-series sin renunciar en exceso a la fidelidad respecto a los pesos originales.

La relevancia de esta ficha radica en que las cuantizaciones MLX permiten ejecutar modelos de gran tamano en equipos de consumo con memoria unificada, algo imposible con los pesos en BF16 completos (13,76 GB). El repositorio ocupa 12,1 GB y la model card documenta metricas de divergencia KL y acuerdo top-1 frente a los pesos de referencia, lo que permite evaluar el coste de la cuantizacion de forma objetiva.

Conviene senalar que la informacion disponible sobre el modelo base (arquitectura interna, datos de entrenamiento, benchmarks de tareas) no se detalla en la model card de esta cuantizacion, por lo que varios apartados de esta ficha se limitan a lo estrictamente documentado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base openai/gpt-oss-20b; detalles internos no disponibles en la informacion proporcionada) |
| Parametros totales | 20.914.755.648 (aprox. 20,9 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (MLX 8-bit); el repositorio incluye tambien referencia a MLX 4-bit en la tabla comparativa |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX), libreria mlx |

## Arquitectura y entrenamiento

Esta publicacion no entrena un modelo nuevo: es una cuantizacion post-entrenamiento del modelo openai/gpt-oss-20b. Los pesos se han convertido al formato MLX para su uso con mlx-lm (version recomendada 0.32.2). La model card indica que los pesos de referencia originales emplean expertos en MXFP4 y el resto de pesos en BF16, lo que sugiere una arquitectura con componentes de mezcla de expertos (MoE) en el modelo base, aunque el numero de expertos, parametros activos y diseno exacto no se detallan en la informacion proporcionada.

No se dispone de datos sobre el corpus de entrenamiento, numero de tokens, composicion del dataset ni procesos de alineacion (RLHF/DPO) del modelo base. La innovacion tecnica documentada en esta ficha es la propia cuantizacion: la model card reporta metricas de divergencia KL y acuerdo top-1 frente a los pesos originales sobre WikiText-2, conversacion y texto reservado, lo que permite cuantificar la perdida de fidelidad introducida por el proceso de 8 bits.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline text-generation, tag conversational).
- Razonamiento y respuesta a preguntas generales, segun el modelo base.
- Capacidades de codigo y matematicas: no confirmadas explicitamente en la informacion disponible, aunque plausibles por el modelo base.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el repositorio no declara idiomas.
- Modo thinking u otras capacidades especiales: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: gracias al formato MLX y a los 12,08 GB de peso, el modelo puede ejecutarse con mlx-lm en equipos con memoria unificada suficiente, sin necesidad de GPU dedicada.
- Prototipado de asistentes conversacionales: el pipeline text-generation y el tag conversational permiten construir chatbots de prueba en local antes de desplegar en servidor.
- Evaluacion de cuantizaciones: las metricas KL y top-1 de la model card permiten comparar esta version 8-bit con la 4-bit y con alternativas de mlx-community para decidir el equilibrio tamano/fidelidad.
- Desarrollo offline y privacidad: al ejecutarse en local, es adecuado para tareas donde los datos no deben salir del equipo, como borradores internos o analisis de documentos sensibles.
- Generacion de texto en lote sobre Mac: la reduccion de tamano frente a BF16 (12,08 GB frente a 13,76 GB) facilita procesar lotes de prompts en estaciones de trabajo Apple.
- Benchmarking de pipelines MLX: util como referencia para medir latencia y throughput de mlx-lm en distintos chips M-series antes de elegir un modelo para produccion.
- Educacion e investigacion: permite estudiar el efecto de la cuantizacion 8-bit sobre la calidad de un modelo de ~21 B sin infraestructura de GPU.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad de cuantizacion (no benchmarks de tareas como MMLU o HumanEval). La referencia es el modelo original (expertos MXFP4, resto BF16) sobre WikiText-2, chat y texto reservado (40/20/20 fragmentos de 512 tokens).

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX 4-bit | 11,47 GB | 0,114787 | 78,07% | 0,145192 | 77,14% | 0,115458 | 77,76% |
| MLX 8-bit (este modelo) | 12,08 GB | 0,069925 | 85,13% | 0,103656 | 89,75% | 0,074301 | 83,04% |
| mlx-community MXFP4-Q8 | 12,08 GB | 0,088387 | 82,00% | 0,226985 | 84,39% | 0,096826 | 80,41% |
| mlx-community MXFP4-Q4 | 11,18 GB | 0,641462 | 41,38% | 3,073213 | 30,84% | 1,003017 | 31,53% |
| BF16 | 13,76 GB | - | - | - | - | - | - |

En estas metricas, la version MLX 8-bit de Xylolabs obtiene menor divergencia KL y mayor acuerdo top-1 que mlx-community MXFP4-Q8 con el mismo tamano de archivo (12,08 GB), y mejora claramente sobre las opciones de 4 bits. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio pesa 12,1 GB y los pesos 8-bit ocupan 12,08 GB; se necesita memoria unificada suficiente para pesos mas cache de contexto (orientativamente 16 GB o mas en Apple Silicon).
- GPU recomendadas: chips Apple M-series con memoria unificada amplia (M1/M2/M3/M4 Pro, Max o Ultra). No esta pensado para GPU NVIDIA o AMD, ya que usa MLX.
- Cabe en GPU de consumo: si, en Macs con memoria unificada de 16 GB o superior; no aplica a GPU discretas de consumo por el formato MLX.
- Opciones de despliegue: mlx-lm (version 0.32.2 recomendada) mediante `mlx_lm.generate`; no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI para este repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano | Formato | Licencia | Notas |
|---|---|---:|---|---|---|
| Xylolabs/gpt-oss-20b-MLX-8bit | ~20,9 B | 12,08 GB | MLX safetensors | Apache 2.0 | Mejor KL y top-1 que MXFP4-Q8 a igual tamano |
| mlx-community MXFP4-Q8 (gpt-oss-20b) | ~20,9 B | 12,08 GB | MLX | Apache 2.0 | KL 0,088387 / top-1 82,00% en WikiText-2 |
| mlx-community MXFP4-Q4 (gpt-oss-20b) | ~20,9 B | 11,18 GB | MLX | Apache 2.0 | Peor fidelidad: top-1 41,38% en WikiText-2 |
| openai/gpt-oss-20b (BF16/MXFP4) | ~20,9 B | 13,76 GB | safetensors | Apache 2.0 | Referencia de fidelidad |

Las tres alternativas comparten el mismo modelo base y licencia; la diferencia esta en el esquema de cuantizacion y el tamano resultante. No se dispone de comparaciones con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion 8-bit introduce perdida de fidelidad: divergencia KL de 0,069925 en WikiText-2 y acuerdo top-1 del 85,13%, no identico al modelo original.
- El rendimiento en conversacion muestra mayor divergencia (KL 0,103656) que en texto plano, lo que puede afectar a respuestas de chat.
- No se declaran idiomas soportados; el comportamiento multilingue no esta garantizado.
- No hay datos publicados sobre sesgos, riesgo de alucinacion ni evaluaciones de seguridad especificas de esta cuantizacion.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es portable a GPU NVIDIA/AMD ni a servidores x86 convencionales.
- La licencia Apache 2.0 permite uso comercial, pero deben revisarse los archivos LICENSE, USAGE_POLICY y NOTICE del repositorio y las condiciones del modelo base.
- El repositorio tiene pocas descargas (306) y ningun like, por lo que su adopcion y validacion por la comunidad es limitada.
- No se documentan requisitos de contexto, tool calling ni modo thinking en esta publicacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gpt-oss-20b-MLX-8bit
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Libreria MLX: https://github.com/ml-explore/mlx
- Repositorio de herramientas del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Grafico de divergencia KL: https://huggingface.co/Xylolabs/gpt-oss-20b-MLX-8bit/resolve/main/accuracy-kl-dark.png
- Grafico de acuerdo top-1: https://huggingface.co/Xylolabs/gpt-oss-20b-MLX-8bit/resolve/main/accuracy-top1-dark.png
