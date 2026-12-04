# Xylolabs/Spark-X2.6-4B-MLX-4bit

## Resumen

Spark-X2.6-4B-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo XHToken/Spark-X2.6-4B, publicada por Xylolabs para su ejecucion en Apple Silicon. El modelo base es un transformer de 4.112.079.360 parametros (aproximadamente 4,1 mil millones) orientado a generacion de texto y conversacion, bajo licencia Apache 2.0. La cuantizacion reduce el peso de los pesos a 2,40 GB, lo que permite ejecutar el modelo en equipos con memoria unificada desde 16 GB, como un MacBook Air o un Mac mini.

La relevancia de esta publicacion radica en el metodo de cuantizacion empleado: una estrategia mixta OBS (Optimal Brain Surgeon) con precisiones de 4, 6 y 8 bits por capa, calibrada con informacion de Hessiano y manteniendo normas, escalas y sesgos en BF16. El autor reporta metricas de divergencia KL y acuerdo top-1 frente a la referencia BF16, lo que permite evaluar la perdida de calidad de forma cuantitativa antes de desplegar el modelo.

El modelo esta pensado para inferencia local en Mac mediante la libreria MLX, con una ventana de contexto declarada de 32K tokens en todas las configuraciones de hardware listadas. No se dispone de informacion sobre el proceso de entrenamiento del modelo base, los datos utilizados ni los idiomas soportados mas alla de lo indicado en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles no disponibles; tag `spark2_5`) |
| Parametros totales | 4.112.079.360 |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | 32K tokens (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | 4 bits mixto OBS (4/6/8 bits por capa, affine g=64, normas/escalas/sesgos en BF16); existe variante 8 bits del mismo autor |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), libreria `mlx` |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base XHToken/Spark-X2.6-4B mas alla de que se trata de un transformer de 4,1 mil millones de parametros etiquetado con el identificador `spark2_5`. No se han publicado en la informacion proporcionada datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otros ajustes de alineamiento.

La innovacion tecnica destacable de esta publicacion es el proceso de cuantizacion: se aplica una cuantizacion mixta basada en OBS (Optimal Brain Surgeon) con calibracion mediante informacion de Hessiano, asignando precisiones de 4, 6 u 8 bits segun la sensibilidad de cada capa, con grupos affine de tamano 64 y manteniendo normas, escalas y sesgos en BF16. El autor reporta la divergencia KL y el acuerdo top-1 frente a la referencia BF16 tanto en WikiText-2 como en prosa reservada (held-out), lo que documenta la fidelidad de la cuantizacion.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento y generacion de contenido en lenguaje natural segun el comportamiento del modelo base.
- Ejecucion local en Apple Silicon mediante MLX, con soporte de cuantizacion 4 y 8 bits.
- Ventana de contexto de 32K tokens en las configuraciones de hardware listadas.
- No se dispone de informacion sobre soporte de tool calling, function calling, agentes, vision, audio, modo thinking ni capacidades multilingues especificas.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede gestionar conversaciones multi-turno con hasta 32K tokens de contexto en equipos con 16 GB de memoria unificada, lo que permite desplegar un chatbot privado sin conexion a servicios externos.
- Procesamiento de documentos largos en local: con 32K tokens de ventana, es adecuado para resumir, extraer informacion o responder preguntas sobre contratos, informes o articulos que no caben en modelos de contexto corto.
- Prototipado rapido en desarrollo: la variante 4 bits de 2,40 GB permite iterar sobre prompts y flujos conversacionales en un portatil Apple sin GPU dedicada, usando `mlx_lm.generate`.
- Generacion de texto asistida en entornos con requisitos de privacidad: al ejecutarse integramente en el dispositivo, es apto para redactar borradores sobre datos sensibles que no deben salir del equipo.
- Educacion e investigacion: sirve como banco de pruebas para estudiar el impacto de la cuantizacion mixta OBS en la calidad de generacion, comparando las variantes 4 y 8 bits del mismo autor.
- Despliegue en flujos de trabajo de escritorio: integrable en aplicaciones macOS mediante la libreria MLX para tareas de generacion de texto por lotes o asistencia en editores, aprovechando el bajo consumo de memoria de la variante 4 bits.

## Benchmarks y rendimiento

La model card reporta metricas de fidelidad de la cuantizacion frente a la referencia BF16 (no benchmarks de tareas como MMLU o HumanEval):

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| MLX 8-bit (affine g=64, BF16) | 4,37 GB | 0,008919 | 96,30% | 0,002754 | 97,61% |
| MLX 4-bit OBS (mixto 4/6/8 bits, g=64, BF16) | 2,40 GB | 0,125648 | 84,17% | 0,061266 | 87,44% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 2,40 GB de pesos en 4 bits; el consumo total en inferencia es superior por el contexto KV y el overhead de MLX.
- Compatibilidad declarada por el autor: MacBook Air y Mac mini con 16 GB, MacBook Pro y Mac mini con 24, 36, 48 o 64 GB, Mac Studio con 64 o 128 GB y Mac Studio Ultra con 256 GB, todos con contexto de 32K.
- Cabe en GPU de consumo Apple Silicon; no se menciona soporte para GPU NVIDIA ni CUDA en la informacion disponible.
- Opciones de despliegue: libreria MLX (`mlx_lm.generate --model Xylolabs/Spark-X2.6-4B-MLX-4bit`). No se indica soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Spark-X2.6-4B-MLX-4bit | 4,11B | 32K | 4 bits mixto OBS (MLX) | Apache 2.0 | Hugging Face (MLX) |
| Spark-X2.6-4B-MLX-8bit (mismo autor) | 4,11B | 32K | 8 bits affine (MLX) | Apache 2.0 | Hugging Face (MLX) |
| XHToken/Spark-X2.6-4B (base) | 4,11B | No disponible | BF16 | Apache 2.0 | Hugging Face |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion 4 bits introduce una perdida medible de fidelidad: acuerdo top-1 del 84,17% en WikiText-2 y del 87,44% en held-out frente a BF16, con divergencia KL de 0,125648 y 0,061266 respectivamente. Para tareas sensibles a la precision puede ser preferible la variante 8 bits.
- No hay informacion sobre sesgos del modelo base ni sobre el dataset de entrenamiento, por lo que no pueden evaluarse sesgos conocidos.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan mitigaciones especificas.
- Idiomas soportados no disponibles; no se garantiza un rendimiento adecuado en castellano ni en otros idiomas distintos del que se haya entrenado el modelo base.
- Licencia Apache 2.0 permite uso comercial, pero al ser una cuantizacion de un modelo de terceros conviene verificar las condiciones del modelo base XHToken/Spark-X2.6-4B.
- Dependencia exclusiva del ecosistema MLX y Apple Silicon; no hay soporte documentado para CUDA ni para otros runners de inferencia.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria del rendimiento en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Spark-X2.6-4B-MLX-4bit
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B
- Variante 8 bits del mismo autor: https://huggingface.co/Xylolabs/Spark-X2.6-4B-MLX-8bit
- Repositorio de herramientas de cuantizacion del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
