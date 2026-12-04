# Xylolabs/Qwen3.5-27B-MLX-4bit

## Resumen

Qwen3.5-27B-MLX-4bit es una cuantizacion en 4 bits del modelo Qwen/Qwen3.5-27B, publicada por Xylolabs para su ejecucion en Apple Silicon mediante la libreria MLX. El modelo base pertenece a la familia Qwen3.5 de Alibaba, y esta version reduce el peso de los parametros hasta los 15,49 GB, lo que permite ejecutar un modelo de aproximadamente 26.900 millones de parametros en equipos Mac con memoria unificada de 24 GB o superior. El formato de pesos es safetensors en el esquema de MLX, con licencia Apache 2.0.

La relevancia de esta ficha radica en que traslada un modelo de gran tamano al ecosistema consumer de Apple, un nicho donde historicamente ha sido dificil desplegar modelos por encima de los 13-14 mil millones de parametros con calidad aceptable. Xylolabs aplica una calibracion Hessian OBS con precision mixta (4, 6 y 8 bits) y publica metricas de divergencia KL frente a la referencia BF16, lo que permite evaluar la perdida de calidad de forma cuantitativa antes de desplegar.

La informacion disponible sobre el modelo base (arquitectura interna, datos de entrenamiento, benchmarks oficiales) no esta incluida en la model card de esta cuantizacion, por lo que varios campos de esta ficha se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5; detalles internos no disponibles en la model card) |
| Parametros totales | 26.895.993.856 (~26,9 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 32K tokens en configuraciones de 36 GB o mas; 8K en equipos de 24 GB |
| Tipos de cuantizacion | 4 bits con mezcla 4/6/8 bits (OBS, affine g=64, normas/escalas/sesgos en BF16); existe variante 8 bits del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |
| Tamano del repo | 15,5 GB |
| Libreria | mlx |
| Modelo base | Qwen/Qwen3.5-27B (revision 81a287ca) |

## Arquitectura y entrenamiento

Esta publicacion no entrena un modelo nuevo, sino que cuantiza el checkpoint Qwen/Qwen3.5-27B. La model card no detalla la arquitectura interna del modelo base (numero de capas, dimension oculta, atencion, posible uso de mezcla de expertos o atencion lineal), por lo que esos datos deben consultarse en la ficha oficial de Qwen. El proceso de cuantizacion emplea una calibracion Hessian OBS (Optimal Brain Surgeon) con asignacion de precision mixta: algunas capas o tensores se mantienen en 6 u 8 bits mientras el grueso se comprime a 4 bits, con grupos de cuantizacion de tamano 64 y normas, escalas y sesgos preservados en BF16.

El autor publica una evaluacion de fidelidad frente a la referencia BF16 sobre WikiText-2 y un corpus de prosa reservado, midiendo divergencia KL media y acuerdo top-1 por token. No se documentan en esta model card los datos de entrenamiento del modelo base, el uso de RLHF/DPO ni innovaciones de decodificacion; toda esa informacion corresponde al modelo original de Qwen y no se reproduce aqui.

## Capacidades

- Generacion de texto conversacional y completado de prompts, segun el pipeline declarado (text-generation).
- Razonamiento y codigo: capacidades heredadas del modelo base Qwen3.5-27B, no verificadas de forma independiente en esta cuantizacion.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada para esta version.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; la model card no enumera idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada.
- Ejecucion local en Apple Silicon mediante `mlx_lm`, con integracion directa en scripts y aplicaciones Mac.

## Casos de uso

- Asistente local en MacBook Pro: ejecutar el modelo con `mlx_lm.generate` o `mlx_lm.server` sobre un equipo de 36 GB o mas permite disponer de un asistente conversacional de ~27B parametros sin conexion a la nube, con contexto de hasta 32K tokens.
- Procesamiento de documentos largos en local: con 32K tokens de contexto se pueden resumir o extraer informacion de contratos, informes o articulos de decenas de paginas en un Mac Studio, manteniendo los datos en el dispositivo.
- Prototipado de aplicaciones de IA en escritorio: desarrolladores de apps macOS pueden integrar el modelo como backend local para generacion de texto, sin coste de API y con licencia Apache 2.0.
- Entornos con requisitos de privacidad: al ejecutarse en memoria unificada local, es adecuado para flujos donde los datos no pueden salir del equipo (sanidad, legal, analisis interno).
- Evaluacion de cuantizaciones: investigadores pueden comparar la variante 4 bits con la 8 bits del mismo autor usando las metricas KL y top-1 publicadas, como referencia para decidir el equilibrio calidad/memoria en sus propios pipelines.
- Generacion de codigo en editor local: integrable en herramientas de autocompletado o chat sobre macOS, siempre que se valide la calidad real del modelo base en tareas de codigo, no documentada en esta ficha.
- Despliegue en Mac mini como servidor ligero: con 48 GB de memoria unificada se puede servir el modelo mediante el servidor HTTP de MLX para un equipo pequeno de desarrollo.

## Benchmarks y rendimiento

La model card solo publica metricas de fidelidad de la cuantizacion frente a la referencia BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K). Se reproducen a continuacion:

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| MLX 8-bit (affine g=64, BF16) | 28,58 GB | 0,003420 | 98,40% | 0,000993 | 98,67% |
| MLX 4-bit OBS (mixta 4/6/8, affine g=64, BF16) | 15,49 GB | 0,021178 | 94,28% | 0,022542 | 94,14% |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- Memoria unificada minima: 24 GB para la variante 4 bits con contexto de 8K.
- 36 GB o mas: variante 4 bits con contexto de 32K.
- 48 GB, 64 GB, 128 GB y 256 GB: variante 4 bits con contexto de 32K en MacBook Pro, Mac mini, Mac Studio y Mac Studio Ultra.
- GPU: exclusivamente Apple Silicon (MLX); no esta pensado para GPU NVIDIA ni CUDA.
- Cabe en GPU consumer: si, en el sentido de Apple Silicon consumer (MacBook Pro, Mac mini); no aplica a GPUs discretas tipo RTX 4090.
- Despliegue: `mlx_lm.generate`, `mlx_lm.server` y el ecosistema MLX; no compatible con vLLM, llama.cpp, Ollama ni TGI en este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-27B-MLX-4bit | ~26,9B | 32K (8K en 24 GB) | MLX safetensors, Apple Silicon | Apache 2.0 | KL 0,0212 en WikiText-2 |
| Xylolabs/Qwen3.5-27B-MLX-8bit | ~26,9B | no disponible | MLX safetensors, Apple Silicon | Apache 2.0 | 28,58 GB; KL 0,0034, top-1 98,40% |
| Qwen/Qwen3.5-27B (BF16) | ~26,9B | no disponible en esta ficha | safetensors, GPU/CPU | Apache 2.0 | Referencia de calidad; requiere ~54 GB en BF16 |
| Otras cuantizaciones GGUF del mismo base | no disponible | no disponible | GGUF, llama.cpp/Ollama | Apache 2.0 | No verificadas en la informacion disponible |

## Limitaciones y advertencias

- La cuantizacion 4 bits introduce perdida medible de calidad: acuerdo top-1 del 94,28% frente a BF16 en WikiText-2, lo que implica que aproximadamente 1 de cada 18 tokens predichos difiere del modelo de referencia.
- Solo funciona en Apple Silicon con MLX; no es portable a CUDA, ROCm ni CPU generica sin conversion adicional.
- La model card no documenta idiomas soportados, sesgos conocidos ni tasas de alucinacion del modelo base; deben evaluarse con pruebas propias antes de produccion.
- Riesgo de alucinacion inherente a los modelos generativos de esta escala; la cuantizacion puede amplificarlo en tareas de razonamiento largo.
- El contexto maximo practico depende de la memoria: 8K en equipos de 24 GB, lo que limita casos de uso con documentos muy largos en configuraciones modestas.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia y condiciones del modelo base Qwen3.5-27B y de los datos de calibracion empleados.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion comunitaria independiente de las metricas publicadas.
- No se dispone de informacion sobre tool calling, modo thinking ni otras capacidades avanzadas en esta version cuantizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-27B-MLX-4bit
- Variante 8 bits del mismo autor: https://huggingface.co/Xylolabs/Qwen3.5-27B-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Repositorio de herramientas del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de MLX: no disponible en la informacion proporcionada
- Paper o blog tecnico de la cuantizacion: no disponible en la informacion proporcionada
