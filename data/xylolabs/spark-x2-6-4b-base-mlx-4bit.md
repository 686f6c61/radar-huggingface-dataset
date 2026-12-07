# Xylolabs/Spark-X2.6-4B-Base-MLX-4bit

## Resumen

Spark-X2.6-4B-Base-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo base XHToken/Spark-X2.6-4B-Base, publicada por Xylolabs para su ejecucion en Apple Silicon. El modelo original es un transformer denso de 4.112.079.360 parametros (aproximadamente 4,1 mil millones), orientado a generacion de texto y conversacion, distribuido bajo licencia Apache 2.0. Esta version cuantizada reduce el peso del repositorio a 2,4 GB, lo que la hace viable en equipos Mac con memoria unificada desde 16 GB.

La relevancia de esta ficha radica en que se trata de una cuantizacion con calibracion Hessian OBS (Optimal Brain Surgeon) y esquema mixto 4-bit/6-bit/8-bit con grupos de 64, manteniendo normas, escalas y sesgos en BF16. El autor publica metricas de divergencia KL y acuerdo top-1 frente a la referencia BF16, lo que permite evaluar la perdida de calidad de forma objetiva antes de desplegar el modelo.

No se dispone de informacion sobre el proceso de entrenamiento del modelo base, su composicion de datos, la longitud de contexto nativa ni los idiomas soportados mas alla de lo indicado en la model card de esta cuantizacion, por lo que varios apartados de esta ficha se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (detalles no disponibles); requiere `custom_code` |
| Parametros totales | 4.112.079.360 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32K (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | 4-bit MLX con esquema mixto 4-bit/6-bit/8-bit, affine con grupo g=64, calibracion Hessian OBS; normas, escalas y sesgos en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), repositorio de 2,4 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de aproximadamente 4,1 mil millones de parametros. La model card de esta cuantizacion no detalla la arquitectura interna (numero de capas, dimensiones de atencion, tipo de activacion) ni el proceso de entrenamiento del modelo original: no se especifica el numero de tokens, la composicion del dataset, ni si hubo fases de RLHF, DPO o ajuste instructivo. El tag `conversational` sugiere un uso orientado a dialogo, pero el sufijo `Base` del nombre indica que se trata del checkpoint base y no de una variante instruct.

La innovacion tecnica destacable de esta publicacion es el metodo de cuantizacion: se aplica calibracion Hessian OBS sobre el checkpoint BF16 (`ec7af5e1`) para asignar precision mixta (4, 6 u 8 bits) por modulo, manteniendo en BF16 las normas, escalas y sesgos. El autor reporta la divergencia KL y el acuerdo top-1 frente a la referencia BF16 tanto en WikiText-2 como en prosa reservada (held-out), lo que documenta cuantitativamente el impacto de la cuantizacion. El modelo requiere `custom_code` para cargarse, segun los tags del repositorio.

## Capacidades

- Generacion de texto autoregresiva en formato conversacional (pipeline `text-generation`).
- Ejecucion nativa en Apple Silicon mediante la libreria MLX (`mlx_lm`).
- Contexto de hasta 32K tokens segun la tabla de hardware del autor.
- Cuantizacion mixta que preserva las capas de normalizacion y escalas en BF16 para reducir la degradacion.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito en la informacion disponible.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Inferencia local en portatiles Mac: el modelo cabe en equipos con 16 GB de memoria unificada (MacBook Air, Mac mini) con contexto de 32K, lo que permite desplegar un LLM de 4B parametros sin GPU dedicada ni conexion a la nube.
- Prototipado rapido de aplicaciones conversacionales: gracias a su tamano reducido (2,4 GB) y a la integracion con `mlx_lm.generate`, se puede iterar sobre prompts y flujos de dialogo en local con tiempos de carga minimos.
- Generacion de texto asistida en entornos con privacidad estricta: al ejecutarse completamente en el dispositivo, los datos no salen del equipo, lo que encaja en flujos donde no se permite enviar texto a APIs externas.
- Base para ajuste fino o experimentacion: al ser un checkpoint base bajo Apache 2.0, sirve como punto de partida para tareas de continuacion de texto o como referencia cuantizada para comparar metodos de compresion.
- Evaluacion de tecnicas de cuantizacion: las metricas de KL y top-1 publicadas permiten usar este modelo como caso de estudio para medir el impacto de esquemas mixtos OBS frente a cuantizaciones uniformes.
- Demos y pruebas de concepto en macOS: util para validar pipelines de generacion de texto en CI o entornos de desarrollo sobre Apple Silicon sin depender de infraestructura GPU.

## Benchmarks y rendimiento

La model card solo publica metricas de fidelidad de la cuantizacion frente a la referencia BF16, no resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K, etc.).

| Metrica | MLX 4-bit OBS | MLX 8-bit |
|---|---:|---:|
| Tamano | 2,40 GB | 4,37 GB |
| WikiText-2 KL | 0,039792 | 0,001580 |
| WikiText-2 top-1 | 89,26% | 98,32% |
| Held-out KL | 0,029558 | 0,000673 |
| Held-out top-1 | 90,62% | 98,87% |

No se han publicado resultados de benchmarks de capacidad en la informacion disponible.

## Requisitos de hardware

- Memoria unificada minima: 16 GB (MacBook Air, Mac mini) para la variante 4-bit con contexto de 32K.
- Equipos soportados segun el autor: MacBook Air, MacBook mini, MacBook Pro, Mac Studio y Mac Studio Ultra con 16, 24, 36, 48, 64, 128 y 256 GB de memoria unificada.
- GPU dedicadas (A100, H100, RTX 4090): no aplica; el formato MLX esta pensado para Apple Silicon. No se documenta soporte CUDA.
- Despliegue: libreria `mlx` mediante `mlx_lm.generate --model Xylolabs/Spark-X2.6-4B-Base-MLX-4bit --prompt "Hello"`. No se indica soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Requiere `custom_code` para la carga del modelo, segun los tags del repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---:|---:|---|---|---|
| Spark-X2.6-4B-Base-MLX-4bit | 4,11B | 32K | MLX safetensors 4-bit | Apache 2.0 | Cuantizacion OBS mixta, 2,40 GB |
| Spark-X2.6-4B-Base-MLX-8bit | 4,11B | 32K | MLX safetensors 8-bit | Apache 2.0 | Misma base, 4,37 GB, mayor fidelidad (top-1 98,3%) |
| XHToken/Spark-X2.6-4B-Base | 4,11B | no disponible | BF16 | Apache 2.0 | Checkpoint original sin cuantizar |

No se dispone de informacion sobre otros modelos de la misma categoria (4B, orientados a conversacion) para establecer una comparativa de rendimiento. Los datos de capacidad del modelo base no estan publicados en la informacion disponible.

## Limitaciones y advertencias

- Perdida de fidelidad por cuantizacion: el acuerdo top-1 frente a BF16 es del 89,26% en WikiText-2 y del 90,62% en held-out, con divergencia KL de 0,0398 y 0,0296 respectivamente; esto implica degradacion medible en la distribucion de salida.
- Modelo base, no instruct: el sufijo `Base` indica que no ha sido ajustado para seguir instrucciones, por lo que su comportamiento conversacional puede ser limitado sin ajuste posterior.
- Riesgo de alucinacion: no se documentan evaluaciones de veracidad ni de sesgo; al ser un modelo base de 4B, la fiabilidad factual no esta garantizada.
- Idiomas soportados no documentados: no se puede confirmar el rendimiento multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se desconoce si el modelo base impone condiciones adicionales (la model card no las detalla).
- Dependencia de Apple Silicon: el formato MLX limita el despliegue a hardware Apple; no hay soporte documentado para CUDA ni para motores de inferencia alternativos.
- Requiere `custom_code`: la carga no es estandar y depende de la implementacion incluida en el repositorio.
- Sin datos de entrenamiento ni de evaluacion de capacidades: no es posible validar el rendimiento en tareas concretas (codigo, matematicas, razonamiento) a partir de la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Spark-X2.6-4B-Base-MLX-4bit
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B-Base
- Variante 8-bit: https://huggingface.co/Xylolabs/Spark-X2.6-4B-Base-MLX-8bit
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (referenciado en la model card): https://huggingface.co/Xylolabs/Spark-X2.6-4B-Base-MLX-4bit/blob/main/BENCHMARKS.md
