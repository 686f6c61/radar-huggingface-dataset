# Xylolabs/Sophon-Realtime-32B-Flash-MLX-8bit

## Resumen

Sophon-Realtime-32B-Flash-MLX-8bit es una cuantizacion en 8 bits del modelo adventists-ai/Sophon-Realtime-32B-Flash-BF16, publicada por Xylolabs para su ejecucion en Apple Silicon mediante el framework MLX. El modelo base es de tipo Qwen3, con arquitectura transformer y una orientacion conversacional y de generacion de texto en tiempo real. Esta version cuantizada emplea cuantizacion afin de 8 bits con grupos de 64 (g=64) y mantiene normas, escalas y sesgos en BF16.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 32B parametros en equipos Apple con memoria unificada de 64 GB o superior, manteniendo una fidelidad muy alta respecto al modelo BF16 de referencia: la divergencia KL media en WikiText-2 es de 0.001346 y la coincidencia top-1 del 98.54%. El repo ocupa 34.81 GB, lo que lo hace viable en MacBook Pro, Mac Studio y Mac Studio Ultra con 64, 128 o 256 GB de memoria unificada.

El modelo se distribuye bajo licencia Apache 2.0 y esta pensado para despliegues locales en macOS, no para servidores Linux con GPU NVIDIA. La model card no documenta el numero de parametros activos ni detalles de entrenamiento del modelo base, por lo que esos datos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3) |
| Parametros totales | 32B (segun denominacion del modelo; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | 32K (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | 8-bit affine con grupo g=64, normas/escalas/sesgos en BF16; existe variante 4-bit OBS del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo base es de arquitectura transformer de la familia Qwen3, orientado a generacion de texto conversacional. La version publicada por Xylolabs es una cuantizacion post-entrenamiento en 8 bits con cuantizacion afin y tamano de grupo 64, donde las normas, escalas y sesgos se conservan en BF16 para reducir la perdida de precision. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO.

La innovacion tecnica destacable de esta ficha es la evaluacion de fidelidad frente al modelo BF16 de referencia mediante divergencia KL media y coincidencia top-1 en WikiText-2 y en prosa reservada (held-out). La cuantizacion 8-bit alcanza una KL de 0.001346 y un 98.54% de coincidencia top-1 en WikiText-2, y 0.000927 y 98.88% en held-out, valores muy cercanos al modelo original. El autor publica tambien una variante 4-bit con cuantizacion OBS (18.98 GB) para equipos con menos memoria.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 32K tokens.
- Razonamiento y generacion de codigo, heredados del modelo base Qwen3 (sin benchmarks publicados en la informacion disponible).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo "thinking": no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles; el pipeline es text-generation.

## Casos de uso

- Asistente conversacional local en macOS: el modelo puede mantener conversaciones multi-turno con hasta 32K tokens de contexto en un MacBook Pro o Mac Studio con 64 GB de memoria unificada, sin depender de la nube.
- Prototipado de aplicaciones de IA en Apple Silicon: desarrolladores que trabajan en macOS pueden integrar el modelo via `mlx_lm` para iterar rapido en prompts y flujos conversacionales antes de pasar a produccion.
- Generacion de codigo en local: al estar basado en Qwen3, es adecuado para autocompletado y generacion de codigo en entornos de desarrollo locales, aunque no hay benchmarks publicados que lo confirmen.
- Procesamiento de documentos largos: la ventana de 32K tokens permite resumir o extraer informacion de documentos extensos en local, util para privacidad de datos.
- Evaluacion de cuantizaciones: la publicacion de metricas KL y top-1 frente a BF16 lo convierte en una referencia practica para estudiar el impacto de la cuantizacion 8-bit en modelos de 32B.
- Despliegue en equipos de investigacion con Mac Studio Ultra: con 256 GB de memoria unificada se pueden ejecutar varias instancias o contextos largos para experimentos de evaluacion de modelos.
- Chatbot interno para equipos pequenos: al ser Apache 2.0, se puede desplegar sin coste de licencia en estaciones de trabajo Apple para asistencia interna.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo incluye metricas de fidelidad de cuantizacion frente al modelo BF16:

| Metrica | MLX 8-bit | MLX 4-bit (OBS) |
|---|---:|---:|
| Tamano | 34.81 GB | 18.98 GB |
| WikiText-2 KL | 0.001346 | 0.019234 |
| WikiText-2 top-1 | 98.54% | 94.64% |
| Held-out KL | 0.000927 | 0.013142 |
| Held-out top-1 | 98.88% | 95.30% |

## Requisitos de hardware

- VRAM/memoria unificada estimada: 34.81 GB de pesos en 8-bit; se recomienda al menos 64 GB de memoria unificada para contexto de 32K.
- GPU recomendadas: Apple Silicon exclusivamente (MLX). La model card indica MacBook Pro, Mac Studio y Mac Studio Ultra.
- Cabe en consumer GPU: no aplica a GPU NVIDIA; requiere Apple Silicon con 64 GB o mas de memoria unificada.
- Opciones de despliegue: `mlx_lm` (comando `mlx_lm.generate --model Xylolabs/Sophon-Realtime-32B-Flash-MLX-8bit --prompt "Hello"`), y la guia de Model Zoo de Xylolabs. No es compatible con vLLM, llama.cpp, Ollama ni TGI en su forma actual.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Sophon-Realtime-32B-Flash-MLX-8bit | 32B | 32K | MLX safetensors | Apache 2.0 | 34.81 GB, KL 0.001346 |
| Sophon-Realtime-32B-Flash-MLX-4bit | 32B | 32K | MLX safetensors | Apache 2.0 | 18.98 GB, KL 0.019234, cuantizacion OBS |
| adventists-ai/Sophon-Realtime-32B-Flash-BF16 | 32B | no disponible | BF16 | no disponible | Modelo base de referencia |

No se dispone de comparativas con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta restringido a Apple Silicon y al framework MLX; no se puede ejecutar en GPU NVIDIA ni en servidores Linux convencionales sin conversion.
- La cuantizacion 8-bit introduce una perdida minima pero medible de fidelidad (KL 0.001346 en WikiText-2); para tareas sensibles a la precision conviene validar frente al BF16.
- No hay datos publicados sobre sesgos, alucinacion, idiomas soportados ni rendimiento en tareas especificas; se recomienda evaluar antes de usar en produccion.
- El recuento de parametros de 32B proviene de la denominacion del modelo y no ha sido verificado.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base adventists-ai/Sophon-Realtime-32B-Flash-BF16 no tiene licencia documentada en la informacion disponible; conviene verificar los terminos del modelo base antes de uso comercial.
- El repo tiene 175 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion limitada y poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Sophon-Realtime-32B-Flash-MLX-8bit
- Modelo base: https://huggingface.co/adventists-ai/Sophon-Realtime-32B-Flash-BF16
- Variante 4-bit: https://huggingface.co/Xylolabs/Sophon-Realtime-32B-Flash-MLX-4bit
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/sophon-realtime-32b-flash-mlx-8bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
