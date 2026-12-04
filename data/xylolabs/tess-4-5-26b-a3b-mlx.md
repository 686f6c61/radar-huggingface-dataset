# Xylolabs/Tess-4.5-26B-A3B-MLX

## Resumen

Tess-4.5-26B-A3B-MLX es una cuantizacion del modelo Tess-4.5-26B-A3B de migtissera, publicada por Xylolabs especificamente para el ecosistema MLX de Apple Silicon. Se trata de un modelo de arquitectura MoE (mixture of experts) con 26B parametros totales y 3B activos por token, disenado para generacion de texto en ingles. La relevancia de esta version radica en que empaqueta los pesos en formatos de baja precision (NVFP4 y MXFP8) manteniendo una fidelidad muy alta respecto a los pesos originales en F32.

La model card reporta divergencias KL medias de 0.0025-0.0030 sobre WikiText-2 con una tasa de acuerdo top-1 superior al 97,7%, lo que indica una degradacion minima pese a reducir el tamano a 18,12-19,59 GB. Es una opcion practica para ejecutar un modelo de 26B en equipos con memoria unificada de Apple, donde el backend MLX ofrece mejor rendimiento que llama.cpp.

La arquitectura subyacente se denomina `inkling2_loop` y deriva de thinkingmachines/Inkling-2-Mini. El repositorio incluye una variante `native` (expertos en NVFP4/MXFP8, resto en bf16) y una variante `q8` (atencion, embeddings y LM head en 8 bits afines con grupo 64, vision en bf16). Ambas requieren una rama no fusionada de mlx-lm para funcionar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | inkling2-loop (MoE, derivada de Inkling-2-Mini) |
| Parametros totales | 26B (segun nombre del modelo) |
| Parametros activos | 3B (segun nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (capas 0-19), MXFP8 (capas 20-23), bf16 (resto en `native`); 8-bit affine group 64 en `q8` |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), dos carpetas: `native` (19,59 GB) y `q8` (18,12 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) de 26B parametros totales y 3B activos, identificado en el repositorio como arquitectura `inkling2_loop`. Esta arquitectura proviene de thinkingmachines/Inkling-2-Mini y se caracteriza por un bucle de capas recurrentes (loop) que reutiliza bloques del transformer para aumentar la profundidad efectiva sin incrementar el numero de parametros. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica de esta publicacion es la estrategia de cuantizacion mixta: las 20 primeras capas (0-19) se almacenan en NVFP4, las capas 20-23 en MXFP8 y el resto de componentes en bf16 en la variante `native`. La variante `q8` va mas alla y cuantiza atencion, embeddings y LM head a 8 bits afines con tamano de grupo 64, dejando la torre de vision en bf16. Segun la model card, esta combinacion preserva el comportamiento del modelo original con una divergencia KL inferior a 0.013 incluso en datos de chat.

## Capacidades

- Generacion de texto en ingles con modo conversacional (chat).
- Procesamiento de vision: la variante `q8` mantiene la torre de vision en bf16, lo que implica soporte multimodal de entrada de imagen.
- Razonamiento multi-paso y respuesta a instrucciones, heredado del modelo base Tess-4.5.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Capacidades de agente: no confirmado en la informacion disponible.
- Multilingue: limitado a ingles segun la etiqueta `language: en`.
- Modo thinking: no confirmado en la informacion disponible.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el formato MLX y los 18-19 GB de pesos permiten ejecutar un MoE de 26B en equipos con 32 GB o 64 GB de memoria unificada, algo inviable con pesos bf16 completos.
- Prototipado de asistentes conversacionales en ingles: la variante `q8` conserva el 97,3% de acuerdo top-1 en datos de chat, suficiente para iterar en local antes de desplegar en servidor.
- Procesamiento de documentos con imagen: al mantener la torre de vision en bf16, el modelo puede recibir capturas o escaneos y generar descripciones o respuestas textuales.
- Evaluacion comparativa de cuantizaciones: las metricas KL y top-1 publicadas permiten usar el modelo como referencia para validar pipelines de cuantizacion mixta NVFP4/MXFP8 en MLX.
- Generacion de texto por lotes en estaciones de trabajo Apple: el backend MLX aprovecha la GPU unificada y permite throughput razonable para tareas de resumen o clasificacion en ingles.
- Investigacion sobre arquitecturas con bucle recurrente: al estar basado en `inkling2_loop`, sirve para estudiar el comportamiento de modelos con capas reutilizadas bajo cuantizacion agresiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo reporta metricas de fidelidad de cuantizacion frente a los pesos F32 en MLX, sobre fragmentos de 512 tokens de WikiText-2, datos de chat y texto reservado:

| Build | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| native | 19,59 GB | 0,0025 | 97,98% | 0,0102 | 97,51% | 0,0024 | 98,07% |
| teejer mixed-4-8bit | 19,17 GB | 0,0030 | 97,76% | 0,0096 | 97,40% | 0,0027 | 97,75% |
| q8 | 18,12 GB | 0,0030 | 97,73% | 0,0131 | 97,30% | 0,0027 | 97,87% |

## Requisitos de hardware

- VRAM/memoria unificada estimada: 18,12 GB para la variante `q8` y 19,59 GB para `native`, mas overhead de runtime (KV cache y buffers de MLX).
- Hardware objetivo: Apple Silicon con memoria unificada. Se necesita al menos 32 GB para `q8` con contexto moderado; 64 GB o mas para contextos largos o ejecucion concurrente.
- GPU NVIDIA: no es el objetivo de este repositorio (formato MLX). Para CUDA habria que recurrir al modelo base o a otras cuantizaciones.
- Despliegue: `mlx-lm` instalado desde la rama `inkling2-mini` del fork `jundot/mlx-lm` (PR 2086, no fusionado). Comando de ejemplo: `mlx_lm.generate --model tess-mlx/q8 --prompt "Why is the sky blue?"`.
- vLLM, llama.cpp, Ollama o TGI: no compatibles con este repositorio al estar en formato MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Tess-4.5-26B-A3B-MLX (este) | 26B | 3B | no disponible | Apache-2.0 | MLX safetensors | Cuantizacion NVFP4/MXFP8 para Apple Silicon |
| migtissera/Tess-4.5-26B-A3B | 26B | 3B | no disponible | Apache-2.0 (segun repo derivado) | safetensors | Modelo base sin cuantizar |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | no disponible | no disponible | no disponible | Origen de la arquitectura inkling2-loop |

## Limitaciones y advertencias

- Solo soporta ingles; no se debe asumir calidad en castellano u otros idiomas.
- Requiere una rama no fusionada de mlx-lm (PR 2086), lo que implica riesgo de cambios incompatibles y falta de soporte estable.
- Exclusivo para el ecosistema MLX/Apple Silicon; no se puede desplegar en GPUs NVIDIA con vLLM o TGI sin reconvertir los pesos.
- La cuantizacion NVFP4/MXFP8 introduce degradacion medible (KL hasta 0,0131 en chat en la variante `q8`), superior a la de `native`; para tareas sensibles conviene usar `native`.
- Riesgo de alucinacion inherente a modelos de lenguaje; no se han publicado evaluaciones de veracidad.
- Sesgos conocidos: no documentados en la model card.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base y de Inkling-2-Mini, ya que la model card no las detalla de forma independiente.
- Sin datos de benchmarks de tareas, por lo que no se puede comparar su calidad real frente a alternativas del mismo tamano.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una publicacion muy reciente y sin validacion de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Tess-4.5-26B-A3B-MLX
- Modelo base: https://huggingface.co/migtissera/Tess-4.5-26B-A3B
- Modelo de arquitectura de origen: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Pull request de mlx-lm con soporte `inkling2_loop`: https://github.com/ml-explore/mlx-lm/pull/2086
- Rama del fork con la implementacion: https://github.com/jundot/mlx-lm/tree/inkling2-mini
