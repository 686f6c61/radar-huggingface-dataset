# Xylolabs/granite-4.2-8b-MLX-4bit

## Resumen

`Xylolabs/granite-4.2-8b-MLX-4bit` es una cuantizacion de 4 bits en formato MLX del modelo base `ibm-granite/granite-4.2-8b` de IBM, publicada por Xylolabs para su ejecucion en Apple Silicon mediante la libreria `mlx-lm`. El modelo resuelve el problema de desplegar un modelo de lenguajes de 8.000 millones de parametros en equipos Mac con memoria unificada de 16 GB o superior, manteniendo una ventana de contexto de 32K tokens segun la documentacion del autor.

La cuantizacion emplea un esquema mixto OBS (4/6/8 bits, affine con grupo g=64 y normas, escalas y sesgos en BF16) que ocupa 6,55 GB en disco. Frente a la referencia BF16 en WikiText-2, presenta una divergencia KL media de 0,081666 y un 90,02 % de acuerdo en el token top-1; en prosa reservada, KL 0,044837 y 91,72 % de top-1. Se publica junto a una variante de 8 bits (9,34 GB) como alternativa de mayor fidelidad. La licencia es Apache 2.0 y el pipeline declarado es generacion de texto conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo derivado de `ibm-granite/granite-4.2-8b`; la informacion disponible no detalla la arquitectura interna) |
| Parametros totales | no disponible (el identificador sugiere 8B, pero el recuento no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 32K tokens (segun la tabla de hardware del autor) |
| Tipos de cuantizacion | 4-bit/6-bit/8-bit mixto, affine con grupo g=64 y normas/escalas/sesgos en BF16 (OBS) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

La ficha corresponde a una cuantizacion, no a un modelo entrenado desde cero. El modelo base es `ibm-granite/granite-4.2-8b` (revision `a7042144`), del que la informacion disponible no detalla arquitectura, composicion del dataset de entrenamiento, numero de tokens ni si se aplico RLHF o DPO.

La innovacion tecnica documentada reside en el proceso de cuantizacion: precision mixta de 4, 6 y 8 bits con cuantizacion affine de grupo g=64, manteniendo normas, escalas y sesgos en BF16, y una tecnica denominada OBS por el autor. El resultado ocupa 6,55 GB frente a los 9,34 GB de la variante de 8 bits. La evaluacion de fidelidad se realizo midiendo divergencia KL media y acuerdo top-1 contra una referencia BF16 en WikiText-2 y en prosa reservada.

## Capacidades

- Generacion de texto y conversacion en modo `text-generation` (pipeline declarado en Hugging Face).
- Razonamiento, codigo y matematicas: capacidades heredadas del modelo base, no documentadas de forma especifica en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; la model card menciona un flujo de inicio rapido con agentes de codigo, pero no detalla capacidades de agente.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Ejecucion nativa en Apple Silicon mediante MLX (`mlx-lm`).

## Casos de uso

- Asistente conversacional local en Mac: el modelo se ejecuta con `mlx_lm.generate` sobre memoria unificada desde 16 GB, lo que permite prototipar un chatbot sin GPU dedicada ni servicios en la nube.
- Generacion de texto sobre documentos largos: la ventana de 32K tokens permite resumir, extraer informacion o responder preguntas sobre contratos, informes o articulos de hasta decenas de miles de palabras.
- Desarrollo y pruebas en portatil: un modelo de 6,55 GB cabe en un MacBook Air de 16 GB, lo que facilita experimentar con prompts y evaluar respuestas en local antes de desplegar versiones mayores.
- Automatizacion de tareas de escritura: redaccion asistida, reescritura, clasificacion y extraccion de entidades en pipelines de texto donde la privacidad de los datos impide usar APIs externas.
- Evaluacion comparativa de cuantizaciones: el par 4-bit/8-bit y las metricas KL y top-1 permiten estudiar el compromiso entre huella de memoria y fidelidad en flujos de investigacion.
- Integracion en agentes de codigo: la model card ofrece un prompt para que un agente de codigo ejecute el modelo en `mlx-lm`, util como paso previo a la integracion en herramientas de desarrollo.
- Experimentacion academica con modelos de 8B en Apple Silicon: sirve como base reproducible para estudios de cuantizacion mixta y evaluacion de deriva respecto a BF16.

## Benchmarks y rendimiento

Fidelidad frente a la referencia BF16 (datos de la model card del autor):

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit OBS | 6,55 GB | 0,081666 | 90,02 % | 0,044837 | 91,72 % |
| Xylolabs MLX 8-bit | 9,34 GB | 0,009480618282958804 | 97,11764705882354 % | 0,0042578610559010945 | 97,5 % |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: el peso cuantizado ocupa 6,55 GB en disco; la model card indica que cabe en equipos Apple Silicon con 16 GB o mas de memoria unificada.
- Equipos soportados segun el autor: MacBook Air y Mac mini desde 16 GB, MacBook Pro y Mac mini desde 24 GB, MacBook Pro desde 36 GB, 48 GB, 64 GB y 128 GB, y Mac Studio Ultra con 256 GB, todos con contexto de 32K tokens.
- GPU dedicadas (A100, H100, RTX 4090): no disponible; el formato MLX esta orientado a Apple Silicon.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate --model Xylolabs/granite-4.2-8b-MLX-4bit --prompt "Hello"`), con un flujo de inicio rapido descrito en la model card; no se documentan vLLM, llama.cpp, Ollama ni TGI en la informacion proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Fidelidad | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Xylolabs/granite-4.2-8b-MLX-4bit | 6,55 GB | 32K | KL 0,0817 (WikiText-2), top-1 90,02 % | Apache 2.0 | Hugging Face, 357 descargas |
| Xylolabs/granite-4.2-8b-MLX-8bit | 9,34 GB | no disponible | KL 0,00948, top-1 97,12 % | Apache 2.0 | Hugging Face |
| ibm-granite/granite-4.2-8b (base BF16) | no disponible | no disponible | referencia | Apache 2.0 | Hugging Face |

No se dispone de datos sobre otras cuantizaciones o modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 4 bits implica una perdida de fidelidad medible: 90,02 % de acuerdo top-1 en WikiText-2 y KL 0,081666 frente a la referencia BF16; puede degradar tareas sensibles a la precision como codigo o razonamiento matematico.
- Al ser una cuantizacion del modelo base, hereda los sesgos y riesgos de alucinacion de `ibm-granite/granite-4.2-8b`, no evaluados en la documentacion disponible.
- No se especifican los idiomas soportados; el uso en castellano no esta garantizado por la documentacion.
- El formato MLX y la libreria `mlx-lm` estan orientados a Apple Silicon; el despliegue en GPU NVIDIA no esta documentado.
- El recuento de parametros no esta verificado; no se deben inferir tamanos de pesos o VRAM a partir del identificador del modelo.
- Aunque la licencia es Apache 2.0, la ficha no incluye avisos adicionales del autor sobre uso comercial o restricciones derivadas del modelo base.
- La tabla de hardware del autor limita el contexto a 32K tokens; no se documenta soporte para ventanas mayores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/granite-4.2-8b-MLX-4bit
- Variante 8 bits: https://huggingface.co/Xylolabs/granite-4.2-8b-MLX-8bit
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-8b
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/granite-4.2-8b-mlx-4bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de cuantizacion del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
