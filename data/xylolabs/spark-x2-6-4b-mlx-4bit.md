# Xylolabs/Spark-X2.6-4B-MLX-4bit

## Resumen

Spark-X2.6-4B-MLX-4bit es una cuantizacion en 4 bits para Apple Silicon (formato MLX) del modelo base XHToken/Spark-X2.6-4B, publicada por Xylolabs. Su proposito es reducir el peso del modelo hasta 2,40 GB para que pueda ejecutarse en equipos con memoria unificada desde 16 GB (MacBook Air, Mac mini) manteniendo una ventana de contexto de 32K tokens.

La cuantizacion emplea calibracion Hessiana OBS con precision mixta (4, 6 y 8 bits en capas affine con grupo g=64, y normas, escalas y sesgos en BF16), lo que permite una degradacion controlada frente a la referencia BF16: una divergencia KL media de 0,125648 y un 84,17 % de coincidencia top-1 en WikiText-2.

Es relevante porque demuestra que un modelo de 4B parametros puede desplegarse en portatiles Apple sin GPU dedicada y con contexto largo, a costa de una perdida de fidelidad medible y documentada. La ficha se centra en la variante cuantizada; los datos de arquitectura y entrenamiento del modelo base no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base XHToken/Spark-X2.6-4B; tag de familia `spark2_5`) |
| Parametros totales | no disponible (el nombre indica 4B, dato no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32K tokens (segun la tabla de hardware de la model card) |
| Tipos de cuantizacion | 4-bit MLX con precision mixta 4/6/8 bits, calibracion Hessiana OBS, affine g=64, normas/escalas/sesgos en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX), tamano del repo 2,4 GB |
| Libreria | mlx (ml-explore/mlx-lm) |
| Modelo base | XHToken/Spark-X2.6-4B (revision `3460bfa8`) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base (tipo de transformer, atencion, capas) ni sobre los datos de entrenamiento, numero de tokens, composicion del dataset o tecnicas de alineacion (RLHF/DPO). La model card de esta variante no los detalla.

La innovacion documentada corresponde al proceso de cuantizacion: se aplica calibracion OBS basada en el Hessiano con asignacion de precision mixta (4, 6 y 8 bits) en capas affine con tamano de grupo 64, manteniendo normas, escalas y sesgos en BF16. El resultado se evalua frente a la referencia BF16 mediante divergencia KL media y coincidencia top-1 en WikiText-2 y en prosa reservada (held-out). Existe tambien una variante hermana de 8 bits (4,37 GB) con mucha menor degradacion.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, etiqueta `conversational`).
- Contexto de hasta 32K tokens segun la tabla de hardware del autor.
- Ejecucion nativa en Apple Silicon mediante MLX y `mlx_lm`.
- Capacidad de razonamiento, codigo, matematicas, vision, tool calling o agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente local en portatil Apple: ejecutar `mlx_lm.generate` o `mlx_lm.server` en un MacBook Air de 16 GB para generacion de texto y chat con contexto de hasta 32K tokens, sin conexion a servicios externos.
- Procesamiento de documentos largos en local: resumir o responder preguntas sobre textos de decenas de miles de tokens aprovechando la ventana de 32K en equipos de 16-24 GB de memoria unificada.
- Prototipado rapido de aplicaciones de chat: integrar el modelo como backend en un entorno de desarrollo macOS para iterar sobre prompts y flujos conversacionales antes de pasar a un modelo mayor.
- Automatizacion de tareas de redaccion en escritorio: generacion de borradores, clasificacion o extraccion de texto en una app nativa de macOS sin depender de la nube.
- Evaluacion comparativa de cuantizaciones: usar esta variante junto a la de 8 bits para medir el impacto de la cuantizacion 4-bit en una tarea concreta antes de decidir el despliegue.
- Inferencia en entornos con memoria limitada: despliegue en Mac mini o Mac Studio compartido con otras cargas, donde el peso de 2,40 GB deja margen para el resto de procesos.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de cuantizacion frente a la referencia BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K u otros no estan disponibles).

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit OBS | 2,40 GB | 0,125648 | 84,17 % | 0,061266 | 87,44 % |
| Xylolabs MLX 8-bit | 4,37 GB | 0,008919 | 96,30 % | 0,002754 | 97,61 % |

La variante de 4 bits reduce el tamano un 45 % respecto a la de 8 bits, con una divergencia KL aproximadamente 14 veces mayor en WikiText-2 y una caida de coincidencia top-1 de unos 12 puntos.

## Requisitos de hardware

- Memoria unificada: cabe desde 16 GB en MacBook Air y Mac mini; la model card lista configuraciones de 16, 24, 36, 48, 64, 128 y 256 GB, todas con contexto de 32K.
- Peso en disco: 2,40 GB (repo de 2,4 GB).
- GPU dedicadas (NVIDIA/AMD): no aplica; el formato MLX esta pensado para Apple Silicon.
- Despliegue: `mlx_lm.generate --model Xylolabs/Spark-X2.6-4B-MLX-4bit --prompt "Hello"` o servidor `mlx_lm.server`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano en disco | Licencia | Notas |
|---|---|---|---|---|---|
| Spark-X2.6-4B-MLX-4bit | no disponible (nombre indica 4B) | 32K | 2,40 GB | Apache 2.0 | Cuantizacion 4-bit OBS, KL 0,125648 en WikiText-2 |
| Spark-X2.6-4B-MLX-8bit | no disponible (nombre indica 4B) | 32K | 4,37 GB | Apache 2.0 | Misma base, KL 0,008919 en WikiText-2 |
| XHToken/Spark-X2.6-4B | no disponible (nombre indica 4B) | no disponible | no disponible | no disponible | Modelo base en BF16 referenciado por la cuantizacion |

No se dispone de datos de rendimiento en tareas para comparar con otros modelos de la misma categoria.

## Limitaciones y advertencias

- La cuantizacion 4-bit introduce una degradacion apreciable frente a BF16: 84,17 % de coincidencia top-1 en WikiText-2, frente al 96,30 % de la variante de 8 bits.
- Solo es ejecutable en Apple Silicon con MLX; no hay pesos GGUF ni soporte documentado para CUDA.
- Idiomas soportados no declarados; no se puede asumir un rendimiento multilingue concreto.
- No hay informacion sobre sesgos, riesgo de alucinacion, datos de entrenamiento ni alineacion del modelo base.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base XHToken/Spark-X2.6-4B.
- El recuento de descargas es bajo (238) y la ficha no incluye evaluaciones de tareas; validar en el caso de uso concreto antes de produccion.
- La model card incluye codigo personalizado (`custom_code`), lo que puede requerir confiar en el codigo del repositorio al cargar el modelo.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Spark-X2.6-4B-MLX-4bit
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B
- Variante 8-bit: https://huggingface.co/Xylolabs/Spark-X2.6-4B-MLX-8bit
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/spark-x2.6-4b-mlx-4bit/
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: ./BENCHMARKS.md (en el repositorio de Hugging Face)
