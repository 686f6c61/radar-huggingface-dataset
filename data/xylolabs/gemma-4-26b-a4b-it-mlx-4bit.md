# Xylolabs/gemma-4-26B-A4B-it-MLX-4bit

## Resumen

`Xylolabs/gemma-4-26B-A4B-it-MLX-4bit` es una cuantizacion a 4 bits en formato MLX del modelo `google/gemma-4-26B-A4B-it`, publicada por Xylolabs. Se trata de un derivado no oficial pensado para ejecutar el modelo base en Apple silicon mediante la libreria `mlx-lm`, con un unico conjunto de pesos de 14,5 GB y un contexto declarado de 32K tokens en la guia de hardware del autor.

El modelo base es un Gemma 4 de 26B parametros totales y 4B activos, lo que indica una arquitectura Mixture of Experts (MoE) esparcida con una fraccion activa reducida, optimizada para generacion de texto conversacional. La cuantizacion de Xylolabs reduce el peso en disco hasta 14,47 GB manteniendo un 90,14 % de coincidencia top-1 respecto a su referencia BF16 GGUF, con una divergencia KL de 0,076783.

Su relevancia practica esta en que permite desplegar un modelo de 26B parametros en equipos Apple con memoria unificada de 128 GB o superior, sin necesidad de GPU dedicada ni de servidores CUDA. Es una alternativa de cuantizacion MLX nativa frente a las conversiones GGUF usadas en llama.cpp, y ha recibido un mantenimiento activo reciente (requantizacion el 2 de diciembre de 2026).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), segun el modelo base `gemma-4-26B-A4B-it` |
| Parametros totales | 26B (denominacion del modelo base) |
| Parametros activos | 4B (denominacion del modelo base) |
| Longitud de contexto | 32K (segun la guia de hardware de la model card) |
| Tipos de cuantizacion | 4-bit MLX (la model card enlaza ademas una variante MLX 8-bit de 26,81 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | Safetensors en formato MLX; tamano del repo 14,5 GB |
| Libreria | mlx-lm (version recomendada 0.32.2) |
| Modelo base | google/gemma-4-26B-A4B-it |
| Descargas | 564 |
| Likes | 0 |
| Creado | 2026-11-27 |
| Actualizado | 2026-12-26 |

## Arquitectura y entrenamiento

Xylolabs no ha publicado detalles propios de arquitectura ni de entrenamiento; el repositorio solo contiene pesos convertidos y cuantizados. La arquitectura efectiva es la del modelo base Google `gemma-4-26B-A4B-it`, cuyo sufijo "A4B" indica 4 mil millones de parametros activos sobre un total de 26 mil millones, patron tipico de un transformer Mixture of Experts con router por capa. No se ha publicado en la informacion disponible el numero de expertos, el numero de capas, la dimension oculta, el tamaño del vocabulario ni la ventana de atencion del modelo base.

En cuanto al proceso, la model card indica un cambio de fecha 2026-12-02: "Requantized the MLX 4-bit weights", lo que documenta al menos una pasada de recuantizacion para ajustar la fidelidad. No hay informacion sobre la tecnica exacta de cuantizacion (grupo de cuantizacion, calibracion, si se usa GPTQ o cuantizacion de rango dinamico) mas alla de la referencia enlazada a un repositorio de Xylolabs sobre GPTQ BFP/Tensix. Los datos de entrenamiento del modelo base (numero de tokens, mezcla de datasets, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. El modelo esta marcado como "it", es decir, ajustado para instrucciones segun la convencion de nombrar de Google.

## Capacidades

- Generacion de texto y conversacion multi-turno con plantilla de chat, segun los tags `text-generation` y `conversational`.
- Razonamiento y matematicas: no confirmado en la informacion disponible para el modelo base.
- Generacion de codigo: no confirmado en la informacion disponible.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (el autor no las declara).
- Capacidades de vision o audio: no, el autor declara explicitamente que son pesos solo de texto ("Text-only MLX weights").
- Modo de pensamiento o etiquetas think: no disponible.
- Inferencia cuantizada a 4 bits via `mlx-lm`, con fidelidad top-1 del 90,14 % y KL de 0,076783 respecto a BF16 GGUF.
- Compatibilidad con el flujo de descarga de `mlx-lm` mediante `mlx_lm.generate`.

## Casos de uso

- Asistencia local en macOS para desarrolladores: por ejemplo, completar y revisar fragmentos de codigo desde la terminal usando `mlx_lm.generate`, aproechando que el modelo cabe en Apple silicon de 128 GB y no requiere nube ni datos saliendo del equipo.
- Chatbot de soporte on-premise en una pyme: se puede integrar el modelo en un servicio HTTP local con ventana de 32K para conversaciones largas de atencion al cliente, siempre que se acepte un 90 % de fidelidad en la salida respecto a BF16.
- Generacion y resumen de documentos extensos: con 32K de contexto el modelo permite resumir contratos, informes o actas completas en local, lo que encaja en entornos con requisitos de confidencialidad.
- Prototipado de aplicaciones de IA en portatiles Apple: sirve para iterar rapidamente en prompts y pipelines antes de pasar a produccion con una variante 8-bit o BF16.
- Evaluacion comparativa de cuantizaciones: util como segundo punto de la curva de calidad (4-bit frente a 8-bit) en estudios internos de precision, midiendo la caida de calidad en tareas concretas.
- Herramienta educativa y de investigacion: permite estudiar comportamiento de un MoE de 26B/4B activos en hardware consumer, comparando decisiones de enrutamiento y calidad con el modelo original.
- Generacion de texto offline en dispositivos sin GPU dedicada: integrable en scripts CLI o notebooks de MLX para tareas de redaccion y clasificacion supervisada.

## Benchmarks y rendimiento

La model card solo publica metricas de fidelidad de la cuantizacion frente a llama.cpp BF16 GGUF, no benchmarks de tareas (MMLU, HumanEval, GSM8K):

| Modelo | Tamano | KL | Top-1 |
|---|---:|---:|---:|
| Xylolabs MLX 4-bit | 14,47 GB | 0,076783 | 90,14 % |
| Xylolabs MLX 8-bit | 26,811045 GB | 0,005099 | 97,603 % |

El modelo base `google/gemma-4-26B-A4B-it` no presenta en esta ficha resultados de benchmarks de tareas habituales porque no aparecen en la informacion proporcionada.

## Requisitos de hardware

- VRAM/unified memory estimada: el autor indica memoria unificada de 128 GB, 256 GB y 512 GB en Apple silicon para el fichero de 14,5 GB; no da un minimo inferior en la model card.
- GPU recomendadas: Apple silicon con memoria unificada (128 GB y superiores segun la tabla del autor). No se documenta soporte CUDA; el formato es MLX y esta pensado para ejecutarse en Apple Silicon.
- ¿Cabe en GPU consumer? No aplica en la informacion disponible; se trata de pesos MLX para Apple silicon, no de un formato CUDA o GGUF.
- Opciones de despliegue: `mlx-lm==0.32.2` mediante `mlx_lm.generate` (comando documentado). No se menciona soporte para vLLM, TGI, llama.cpp ni Ollama en esta model card.
- Latencia y throughput estimados: no disponibles. La model card no publica tokens/s ni tiempos por prompt.
- Regla practica de memoria: el propio autor recomienda la configuracion de 128 GB de memoria unificada como minimo listado para 4-bit y contexto de 32K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Xylolabs/gemma-4-26B-A4B-it-MLX-4bit | 26B totales / 4B activos | 32K (segun autor) | KL 0,0768 / top-1 90,14 % (vs BF16 GGUF) | Apache 2.0 | MLX / Apple silicon, 14,47 GB |
| Xylolabs/gemma-4-26B-A4B-it-MLX-8bit | 26B totales / 4B activos | 32K (segun autor) | KL 0,0051 / top-1 97,60 % | Apache 2.0 | MLX / Apple silicon, 26,81 GB |
| google/gemma-4-26B-A4B-it | 26B totales / 4B activos | no disponible | no disponible | Apache 2.0 (segun metadata del derivado) | No disponible en esta ficha |
| Otros modelos de 26B/4B MoE de 2026 | no disponible | no disponible | no disponible | no disponible | no disponible |

Respecto al modelo base original, este derivado reduce su huella en disco a 14,5 GB a costa de una divergencia de salida medible (top-1 del 90 %). Frente a la variante 8-bit del mismo autor, la 4-bit ocupa casi la mitad de disco (14,47 frente a 26,81 GB) pero pierde 7,5 puntos de coincidencia top-1. No se identifican en la informacion disponible otros modelos de la misma categoria (MoE 26B/4B con cuantizacion MLX de 2026) para la comparativa.

## Limitaciones y advertencias

- Es un derivado cuantizado no oficial de Google; los pesos originales se han convertido y cuantizado por Xylolabs, por lo que las metricas del modelo base no aplican directamente.
- La cuantizacion a 4 bits introduce una divergencia no trivial: KL de 0,076783 y top-1 de 90,14 % frente a BF16 GGUF, lo que en tareas de razonamiento o codigo puede degradar respuestas.
- La model card no declar los idiomas soportados; no hay evidencia de soporte multilingue en la metadata.
- El contexto de 32K proviene de la guia de hardware del autor, no de la ficha oficial del modelo base; conviene verificarlo con pruebas propias.
- No se documenta soporte de tool calling, agentes, vision ni razonamiento multi-paso; no debe usarse en produccion para esos casos sin validacion previa.
- La licencia apache-2.0 se hereda del modelo base; conviene revisar los avisos del repositorio `google/gemma-4-26B-A4B-it` porque Gemma suele tener condiciones propias que pueden prevalecer sobre la licencia del derivado.
- El formato es exclusivamente MLX: no habra soporte en CUDA, llama.cpp, vLLM ni TGI con estos pesos.
- Riesgo de alucinacion: no se han publicado tasas ni evaluaciones de alucinacion para el derivado ni para el modelo base en la informacion disponible.
- Sesgos: no disponibles; el modelo base no publica analisis de sesgos en los enlaces accesibles.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-MLX-4bit
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Variante 8-bit: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-MLX-8bit
- Guia del Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/gemma-4-26b-a4b-it-mlx-4bit/
- Repositorio ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de cuantizacion de referencia (GPTQ BFP/Tensix): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmark detallado: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-MLX-4bit/blob/main/BENCHMARKS.md
