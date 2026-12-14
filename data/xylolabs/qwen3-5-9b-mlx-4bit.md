# Xylolabs/Qwen3.5-9B-MLX-4bit

## Resumen

Qwen3.5-9B-MLX-4bit es una cuantizacion a 4 bits en formato MLX del modelo Qwen/Qwen3.5-9B, publicada por Xylolabs. Esta pensada para ejecutar inferencia de texto en hardware Apple Silicon mediante la libreria `mlx-lm`, aprovechando la memoria unificada de los chips de la serie M. El repositorio incluye unicamente los pesos de texto: la torre de vision y la capa MTP (multi-token prediction) del modelo original quedan excluidas de la conversion.

El modelo base Qwen3.5-9B pertenece a la familia Qwen3.5 desarrollada por Alibaba Qwen. Esta cuantizacion concreta reduce el peso a 5,70 GB, lo que permite desplegarlo en equipos con 16-24 GB de memoria unificada, algo imposible con los pesos en BF16. La model card reporta una divergencia KL media de 0,024386 frente a la referencia BF16 en WikiText-2 y una concordancia top-1 del 92,22%, lo que sitúa esta version como un compromiso razonable entre tamano y fidelidad.

La relevancia actual radica en que ofrece una via practica para correr un modelo de 9B en portatiles y equipos de sobremesa Apple sin GPU dedicada, con soporte de contexto largo (hasta 256K segun la tabla de recomendacion de hardware del autor) y modo de razonamiento activado por defecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5); pesos de texto unicamente, sin torre de vision ni capa MTP |
| Parametros totales | 9B (segun el nombre del modelo base; recuento sin verificar) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 256K tokens (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | 4-bit (esta version); el autor publica tambien 3-bit, 6-bit y 8-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (`mlx-lm`), cuantizacion 4-bit |
| Tamano del repositorio | 5,70 GB |
| Libreria de inferencia | `mlx-lm` (version recomendada 0.32.2) |
| Modelo base | Qwen/Qwen3.5-9B |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen3.5-9B original, un transformer de la familia Qwen3.5. La model card no detalla la composicion interna (numero de capas, dimension oculta, tipo de atencion) ni los datos de entrenamiento del modelo base, por lo que estos datos deben consultarse en la ficha de Qwen/Qwen3.5-9B. Lo que si especifica el autor es que la conversion a MLX elimina la torre de vision y la capa MTP, de modo que esta version es exclusivamente de texto.

El proceso de cuantizacion aplicado por Xylolabs combina tecnicas OBS/GPTQ segun se indica en las notas de actualizacion (la version 3-bit se actualizo con OBS/GPTQ el 2026-12-06). La version 4-bit actual fue reemplazada el 2026-12-01, mejorando la divergencia KL en WikiText-2 de 0,063576 a 0,024386 y en el conjunto held-out de 0,059950 a 0,027930. El modelo conserva el modo de razonamiento (thinking) activado por defecto del modelo base, desactivable mediante configuracion de la plantilla de chat.

## Capacidades

- Generacion de texto conversacional y de proposito general, heredada del modelo base Qwen3.5-9B.
- Modo de razonamiento activado por defecto; puede desactivarse con `--chat-template-config '{"enable_thinking": false}'`.
- Ejecucion nativa en Apple Silicon mediante `mlx-lm` (comandos `mlx_lm.generate` y `mlx_lm.chat`).
- Contexto largo de hasta 256K tokens segun la tabla de recomendacion de hardware del autor.
- Capacidades multilingues: no disponibles en la informacion proporcionada (los idiomas del modelo base no se detallan en esta ficha).
- Tool calling / function calling: no disponible en la informacion proporcionada para esta cuantizacion.
- Vision: no soportada (la torre de vision fue eliminada en la conversion).
- Capacidades de agente multi-paso: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en Mac: desplegar con `mlx_lm.chat` en un Mac con memoria unificada de 16-24 GB para mantener conversaciones multi-turno sin conexion, aprovechando el modo de razonamiento del modelo.
- Generacion de texto por lotes en portatiles Apple: usar `mlx_lm.generate` para procesar documentos, resumenes o borradores en equipos sin GPU dedicada, con un peso de solo 5,70 GB.
- Prototipado de aplicaciones de razonamiento: emplear el modo thinking por defecto para tareas que requieren cadenas de razonamiento (analisis, planificacion) antes de integrar el modelo en un producto.
- Procesamiento de documentos largos: con contexto de hasta 256K tokens, analizar contratos, informes o bases de codigo extensas en una sola pasada en equipos con 32 GB o mas de memoria unificada.
- Evaluacion comparativa de cuantizaciones: el autor publica versiones 3-bit, 6-bit y 8-bit con metricas KL y top-1, lo que permite elegir el equilibrio tamano/fidelidad adecuado para cada caso (por ejemplo, 8-bit para maxima fidelidad en Mac Studio, 4-bit para portatiles).
- Desarrollo de herramientas de escritura y edicion: integrar el modelo en editores o pipelines de texto en macOS mediante la API de `mlx-lm`, sin depender de servicios en la nube.
- Investigacion sobre cuantizacion: usar las metricas publicadas (KL, top-1) como referencia para estudiar el impacto de la cuantizacion 4-bit frente a BF16 en tareas de generacion.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad frente a la referencia BF16 (no benchmarks de tareas como MMLU o HumanEval). Se reproducen a continuacion:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX 4-bit (esta version) | 5,70 GB | 0,024386 | 92,22% | 0,017237 | 92,84% | 0,027930 | 92,30% |
| MLX 8-bit | 9,51 GB | 0,000573 | 99,049% | 0,000806 | 99,157% | 0,000343 | 98,647% |
| MLX 6-bit | 7,28 GB | 0,003068 | 97,27% | no disponible | no disponible | 0,002201 | 97,57% |
| MLX 3-bit | 4,69 GB | 0,062546 | 88,67% | 0,047200 | 90,749% | 0,082314 | 87,72% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible para esta cuantizacion.

## Requisitos de hardware

- VRAM/memoria: los pesos ocupan 5,70 GB; en la practica se necesita memoria adicional para el contexto KV, por lo que se recomienda un minimo de 16 GB de memoria unificada para contextos moderados.
- Hardware objetivo: Apple Silicon (chips de la serie M). La model card incluye recomendaciones para Mac Studio M5 Max y M5 Ultra con 36, 48, 64, 96, 128, 256 y 512 GB de memoria unificada.
- GPU dedicadas (A100, H100, RTX 4090): no aplicables; el formato MLX esta disenado para Apple Silicon. Para GPU NVIDIA seria necesario usar los pesos originales de Qwen o una conversion a otro formato.
- Opciones de despliegue: `mlx-lm` version 0.32.2 o superior, con los comandos `mlx_lm.generate` y `mlx_lm.chat`.
- Contexto maximo recomendado: 256K tokens segun la tabla del autor (las recomendaciones de su tabla apuntan a la version 8-bit para maximizar contexto; para 4-bit no se detalla un limite especifico).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano de pesos | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Xylolabs/Qwen3.5-9B-MLX-4bit | 9B | hasta 256K | 5,70 GB | Apache 2.0 | Hugging Face (MLX) |
| Xylolabs/Qwen3.5-9B-MLX-8bit | 9B | hasta 256K | 9,51 GB | Apache 2.0 | Hugging Face (MLX) |
| Xylolabs/Qwen3.5-9B-MLX-3bit | 9B | no disponible | 4,69 GB | Apache 2.0 | Hugging Face (MLX) |
| Qwen/Qwen3.5-9B (base) | 9B | no disponible | no disponible (BF16) | Apache 2.0 | Hugging Face |

La comparativa con modelos de otros fabricantes (por ejemplo, Llama o Mistral de tamano similar) no esta disponible en la informacion proporcionada. Las alternativas mas directas son las otras cuantizaciones del mismo autor, que permiten ajustar el equilibrio entre tamano y fidelidad: la 8-bit ofrece top-1 del 99,049% en WikiText-2 frente al 92,22% de la 4-bit, a costa de 3,8 GB adicionales.

## Limitaciones y advertencias

- Esta version no incluye la torre de vision ni la capa MTP del modelo original; no puede procesar imagenes ni aprovechar la prediccion multi-token.
- La cuantizacion 4-bit introduce una perdida de fidelidad medible: divergencia KL de 0,024386 en WikiText-2 y concordancia top-1 del 92,22% frente a BF16. Para tareas sensibles a la precision puede ser preferible la version 6-bit u 8-bit.
- Solo funciona en Apple Silicon con `mlx-lm`; no es desplegable directamente en GPU NVIDIA ni en entornos CUDA.
- El recuento de parametros (9B) procede del nombre del modelo y no esta verificado; el autor advierte que no se debe inferir el tamano de los pesos ni la VRAM a partir de el.
- Los idiomas soportados no se detallan en la informacion disponible; conviene verificar el comportamiento multilingue en la ficha del modelo base.
- No se dispone de informacion sobre sesgos, tasas de alucinacion ni evaluaciones de seguridad especificas de esta cuantizacion.
- La licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y el archivo NOTICE incluidos en el repositorio.
- El modelo piensa por defecto; en produccion conviene desactivar el modo thinking si la latencia es critica, mediante la configuracion de la plantilla de chat.
- No se han publicado resultados de benchmarks de tareas estandar (MMLU, HumanEval, GSM8K) para esta cuantizacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Version 8-bit: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-8bit
- Version 6-bit: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-6bit
- Version 3-bit: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-3bit
- Repositorio MLX: https://github.com/ml-explore/mlx
- Repositorio del proyecto Tensix BFP GPTQ de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos (BENCHMARKS.md en el repo): https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-4bit/blob/main/BENCHMARKS.md
