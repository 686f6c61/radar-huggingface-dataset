# Xylolabs/Sophon-Realtime-4B-Flash-MLX-4bit

## Resumen

Sophon-Realtime-4B-Flash-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo adventists-ai/Sophon-Realtime-4B-Flash, publicada por Xylolabs para su ejecucion en hardware Apple Silicon. El modelo base es un transformer de tipo Qwen3 con 4.022.468.096 parametros (aproximadamente 4B), orientado a generacion de texto y conversacion, con una ventana de contexto declarada de 32K tokens segun la tabla de hardware de la model card.

La relevancia de esta publicacion es practica: permite ejecutar un modelo de 4B parametros en equipos con memoria unificada de 16 GB, como un MacBook Air o un Mac mini, manteniendo una fidelidad de cuantizacion razonable. Segun los datos del autor, la cuantizacion 4-bit mixta (4/6/8 bits, calibrada con OBS basado en Hessiano) alcanza un 88,89% de acuerdo top-1 con la referencia BF16 en WikiText-2 y un 89,49% en prosa reservada, con una divergencia KL media de 0,050297 y 0,055977 respectivamente.

El repositorio ocupa 2,3 GB y se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial. La model card no documenta el proceso de entrenamiento del modelo base ni sus datos de entrenamiento, por lo que buena parte de las especificaciones tecnicas de esta ficha quedan marcadas como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de tipo Qwen3 (según tag `qwen3`) |
| Parametros totales | 4.022.468.096 (4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32K tokens (según tabla de hardware de la model card) |
| Tipos de cuantizacion | 4-bit mixta (4-bit/6-bit/8-bit affine, group size 64, normas/escalas/sesgos en BF16); existe variante 8-bit del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX, libreria `mlx`) |

## Arquitectura y entrenamiento

El modelo base es un transformer de la familia Qwen3 con unos 4B parametros, segun los tags del repositorio y el recuento real de parametros en safetensors. Esta publicacion concreta no introduce cambios arquitectonicos: es una cuantizacion del checkpoint `adventists-ai/Sophon-Realtime-4B-Flash` (revision `052cb793`) realizada con la herramienta Tensix BFP-GPTQ de Xylolabs.

La innovacion tecnica de esta ficha esta en el proceso de cuantizacion: se emplea una calibracion OBS (Optimal Brain Surgeon) basada en Hessiano con precision mixta (4, 6 y 8 bits) y tamano de grupo 64, manteniendo normas, escalas y sesgos en BF16. La model card no proporciona informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones de inferencia como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y conversacion multi-turno, segun el pipeline declarado (`text-generation`, `conversational`).
- Razonamiento y respuesta a instrucciones, heredado del modelo base Qwen3 (no verificado en la model card).
- Procesamiento de contexto largo de hasta 32K tokens en el hardware listado.
- Ejecucion local en Apple Silicon mediante la libreria MLX.
- Soporte de tool calling, function calling y comportamiento agentico: no disponible (no documentado en la model card).
- Capacidades multilingues: no disponible (campo de idiomas vacio en el repositorio).
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Asistente conversacional local en macOS: el modelo puede gestionar dialogos multi-turno con hasta 32K tokens de contexto en un MacBook Air o Mac mini de 16 GB de memoria unificada, sin depender de la nube.
- Prototipado rapido de aplicaciones de texto en Apple Silicon: con `mlx_lm.generate` o la API de MLX se puede integrar el modelo en scripts y apps nativas con una huella de 2,32 GB en disco.
- Procesamiento de documentos largos en local: la ventana de 32K permite resumir o extraer informacion de contratos, articulos o transcripciones sin enviar datos a terceros, util en entornos con requisitos de privacidad.
- Generacion de codigo asistida en el editor: un modelo de 4B cuantizado a 4 bits cabe en memoria junto al resto del entorno de desarrollo, permitiendo autocompletado y explicacion de fragmentos con baja latencia en hardware consumer.
- Clasificacion y etiquetado de texto por lotes: para tareas de moderacion, categorizacion o extraccion de entidades sobre grandes volumenes de texto en equipos de sobremesa Mac.
- Educacion y experimentacion: sirve como banco de pruebas para estudiar el impacto de la cuantizacion 4-bit frente a 8-bit o BF16, dado que el autor publica metricas de divergencia KL y acuerdo top-1.
- Despliegue en estaciones de trabajo Mac Studio: con 64 GB o mas de memoria unificada se pueden servir varias instancias o sesiones concurrentes con contexto completo.

## Benchmarks y rendimiento

Datos de fidelidad de cuantizacion publicados por el autor (comparacion contra la referencia BF16):

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| MLX 4-bit OBS (esta ficha) | 2,32 GB | 0,050297 | 88,89% | 0,055977 | 89,49% |
| MLX 8-bit (mismo autor) | 4,27 GB | 0,001425 | 97,81% | 0,001437 | 98,25% |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card solo incluye metricas de divergencia respecto al modelo original, no evaluaciones de calidad de tarea.

## Requisitos de hardware

- Memoria unificada minima: 16 GB para ejecutar la variante 4-bit con contexto de 32K (MacBook Air, Mac mini).
- Equipos compatibles segun el autor: MacBook Air, MacBook Pro, Mac mini, Mac Studio y Mac Studio Ultra con 16, 24, 36, 48, 64, 128 o 256 GB de memoria unificada.
- GPU dedicadas (A100, H100, RTX 4090): no aplica directamente, ya que el formato MLX esta pensado para Apple Silicon; no se documenta soporte en CUDA.
- Opciones de despliegue: `mlx_lm.generate` y el ecosistema MLX (libreria `mlx`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en esta publicacion.
- Huella en disco: 2,3 GB para el repositorio completo.
- Latencia y throughput: no disponibles (no publicados en la model card).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---:|---|---|---|---|
| Sophon-Realtime-4B-Flash-MLX-4bit | 4B | 32K | MLX safetensors 4-bit | Apache 2.0 | Esta ficha; 88,89% top-1 en WikiText-2 |
| Sophon-Realtime-4B-Flash-MLX-8bit | 4B | 32K | MLX safetensors 8-bit | Apache 2.0 | Mismo autor; 97,81% top-1, 4,27 GB |
| Sophon-Realtime-4B-Flash (base) | 4B | no disponible | safetensors BF16 | Apache 2.0 | Modelo original sin cuantizar |
| Qwen3-4B (familia de referencia) | 4B | no disponible | safetensors, GGUF | Apache 2.0 | Arquitectura de origen segun tags; no se dispone de comparacion de rendimiento en la informacion proporcionada |

No se dispone de datos de benchmarks de capacidad que permitan una comparacion cuantitativa con alternativas de la misma categoria. La comparativa se limita a parametros, contexto, formato y licencia.

## Limitaciones y advertencias

- La cuantizacion 4-bit introduce una perdida de fidelidad medible: un 11,1% de desacuerdo top-1 en WikiText-2 y una divergencia KL de 0,05 frente a BF16; para tareas sensibles a la precision conviene evaluar la variante 8-bit.
- La model card no documenta sesgos conocidos, datos de entrenamiento ni evaluaciones de seguridad del modelo base.
- Riesgo de alucinacion inherente a los modelos de 4B parametros; no se han publicado evaluaciones de veracidad.
- Idiomas soportados no declarados; no se garantiza un rendimiento multilingue equilibrado.
- No se documentan capacidades de tool calling ni comportamiento agentico, por lo que no debe asumirse su disponibilidad en produccion.
- El formato MLX limita el despliegue a hardware Apple Silicon; no hay soporte documentado para CUDA ni para runtimes como vLLM o llama.cpp.
- Aunque la licencia es Apache 2.0 y permite uso comercial, el autor no ofrece garantias ni documentacion sobre el proceso de entrenamiento del modelo base.
- El modelo se publico en diciembre de 2026 y cuenta con muy pocas descargas (58) y un solo like, por lo que la validacion por parte de la comunidad es practicamente inexistente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Sophon-Realtime-4B-Flash-MLX-4bit
- Modelo base: https://huggingface.co/adventists-ai/Sophon-Realtime-4B-Flash
- Variante 8-bit del mismo autor: https://huggingface.co/Xylolabs/Sophon-Realtime-4B-Flash-MLX-8bit
- Repositorio de la herramienta de cuantizacion Tensix BFP-GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (comparativa completa): https://huggingface.co/Xylolabs/Sophon-Realtime-4B-Flash-MLX-4bit/blob/main/BENCHMARKS.md
