# Xylolabs/DaisyRose-27B-MLX-8bit

## Resumen

DaisyRose-27B-MLX-8bit es una cuantizacion en 8 bits en formato MLX del modelo base RadixArk/DaisyRose-27B, publicada por Xylolabs. El modelo esta pensado para ejecutarse con la libreria `mlx-lm` (version 0.32.2 recomendada) sobre hardware Apple Silicon, aprovechando la memoria unificada de los chips de la serie M. El repositorio ocupa 28,6 GB y los pesos se distribuyen en formato safetensors cuantizado a 8 bits.

Se trata de una conversion de pesos, no de un entrenamiento nuevo: Xylolabs ha tomado los pesos del modelo base, los ha convertido a MLX y los ha cuantizado, manteniendo la licencia Apache 2.0 del original. La model card reporta metricas de fidelidad frente a BF16 (divergencia KL media y acuerdo top-1) sobre WikiText-2, datos de chat y texto retenido, lo que permite evaluar la perdida de calidad introducida por la cuantizacion.

El modelo es relevante para desarrolladores que quieran ejecutar un modelo de 27B en local en un Mac con memoria unificada, sin depender de GPU dedicadas ni de servicios en la nube. La etiqueta de pipeline es `image-text-to-text`, aunque la model card describe explicitamente estos pesos como "text-only MLX weights", por lo que la parte multimodal no esta garantizada en esta conversion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (tag `qwen3_5` en el repositorio) |
| Parametros totales | no disponible (el nombre indica 27B; el recuento de parametros no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 256K segun la tabla de hardware de la model card (128K en configuraciones de 36 GB) |
| Tipos de cuantizacion | 8 bits (MLX); existe tambien una variante de 4 bits del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, cuantizado a 8 bits) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura del modelo base en la documentacion proporcionada. El tag `qwen3_5` sugiere que deriva de la familia Qwen 3.5, pero no se confirma en la model card. Tampoco se detallan los datos de entrenamiento, el numero de tokens, la composicion del dataset ni si hubo fases de RLHF o DPO.

Lo que si documenta el autor es el proceso de cuantizacion: conversion de los pesos BF16 del modelo base a MLX y cuantizacion a 8 bits, con evaluacion de la degradacion mediante divergencia KL media y acuerdo top-1 frente a BF16. Para el 8-bit se reportan valores de KL de 0,001034 en WikiText-2, 0,002293 en chat y 0,001117 en texto retenido, con acuerdos top-1 del 97,89 %, 98,62 % y 98,54 % respectivamente. La variante de 4 bits del mismo autor muestra una degradacion mayor (KL de 0,019141 en WikiText-2 y acuerdo top-1 del 93,52 %).

## Capacidades

- Generacion de texto conversacional, segun la etiqueta `conversational` y el pipeline declarado.
- La etiqueta de pipeline `image-text-to-text` sugiere capacidad multimodal en el modelo base, pero la model card indica que estos pesos son "text-only", por lo que la vision no esta confirmada en esta conversion.
- Soporte de contexto largo: la tabla de hardware indica ventanas de hasta 256K tokens en configuraciones de memoria suficiente.
- Ejecucion local en Apple Silicon mediante `mlx-lm`, con comandos `mlx_lm.generate` y `mlx_lm.chat`.
- No se documentan capacidades de tool calling, agentes, modo thinking ni soporte multilingue especifico.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede ejecutarse con `mlx_lm.chat` en un Mac Studio con 64 GB o mas de memoria unificada, ofreciendo un chatbot privado sin envio de datos a la nube.
- Procesamiento de documentos largos: con ventanas de hasta 256K tokens, es adecuado para resumir o analizar contratos, informes o bases de codigo extensas en local.
- Prototipado de aplicaciones de IA en Apple Silicon: desarrolladores que quieran integrar un modelo de 27B en aplicaciones macOS sin GPU dedicada pueden usar esta cuantizacion como backend.
- Investigacion sobre cuantizacion: las metricas de KL y acuerdo top-1 publicadas permiten estudiar el impacto de la cuantizacion 8-bit frente a 4-bit en tareas reales.
- Generacion de texto en entornos con requisitos de privacidad: al ejecutarse completamente en local, es apto para sectores con restricciones de tratamiento de datos.
- Evaluacion comparativa de hardware: la tabla de la model card asocia configuraciones de memoria unificada (36 GB a 512 GB) con variantes de cuantizacion y contexto, util para planificar despliegues.

## Benchmarks y rendimiento

La model card no publica benchmarks de tareas estandar (MMLU, HumanEval, GSM8K, etc.). Solo se reportan metricas de fidelidad de la cuantizacion frente a BF16:

| Variante | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 28,58 GB | 0,001034 | 97,89 % | 0,002293 | 98,62 % | 0,001117 | 98,54 % |
| Xylolabs MLX 4-bit | 15,49 GB | 0,019141 | 93,52 % | 0,030330 | 94,82 % | 0,037781 | 93,60 % |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 28,58 GB para los pesos en 8 bits; la model card recomienda 64 GB de memoria unificada como minimo para esta variante.
- Hardware objetivo: Apple Silicon (Mac Studio M5 Max, M5 Ultra). No se mencionan GPU NVIDIA ni CUDA.
- Configuraciones documentadas por el autor:
  - Mac Studio M5 Max, 32-core GPU, 36 GB: usar la variante 4-bit (15,49 GB), contexto 128K.
  - Mac Studio M5 Max, 40-core GPU, 48 GB: variante 4-bit, contexto 256K.
  - Mac Studio M5 Max, 40-core GPU, 64 GB: variante 8-bit, contexto 256K.
  - Mac Studio M5 Ultra, 96 GB: variante 8-bit, contexto 256K.
  - Mac Studio M5 Max, 40-core GPU, 128 GB: variante 8-bit, contexto 256K.
  - Mac Studio M5 Ultra, 256 GB y 512 GB: variante 8-bit, contexto 256K.
- Opciones de despliegue: `mlx-lm` (version 0.32.2 recomendada), con `mlx_lm.generate` y `mlx_lm.chat`. No se documentan vLLM, llama.cpp, Ollama ni TGI para estos pesos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs DaisyRose-27B-MLX-8bit | 27B (segun nombre, no verificado) | hasta 256K | MLX safetensors 8-bit | Apache 2.0 | Hugging Face |
| Xylolabs DaisyRose-27B-MLX-4bit | 27B (segun nombre, no verificado) | hasta 256K | MLX safetensors 4-bit | Apache 2.0 | Hugging Face |
| RadixArk/DaisyRose-27B (base) | 27B (segun nombre, no verificado) | no disponible | BF16 | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento en tareas para comparar con modelos de otras familias del mismo tamano.

## Limitaciones y advertencias

- La cuantizacion a 8 bits introduce una degradacion medible frente a BF16 (KL media de 0,001034 en WikiText-2 y acuerdo top-1 del 97,89 %).
- La model card describe los pesos como "text-only", aunque la etiqueta de pipeline sea `image-text-to-text`; no asumir capacidades de vision sin verificarlas.
- No se documentan idiomas soportados ni sesgos conocidos.
- El recuento de parametros no esta verificado; el tamano "27B" procede del nombre del modelo.
- Requiere hardware Apple Silicon y la libreria `mlx-lm`; no es directamente desplegable en GPU NVIDIA sin conversion adicional.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar el archivo `NOTICE` del repositorio para las condiciones de la conversion.
- No hay informacion sobre tool calling, agentes ni modo thinking; no asumir estas capacidades en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/DaisyRose-27B-MLX-8bit
- Modelo base: https://huggingface.co/RadixArk/DaisyRose-27B
- Variante 4-bit: https://huggingface.co/Xylolabs/DaisyRose-27B-MLX-4bit
- Guia de ejecucion: https://modelzoo.xylolabs.com/m/daisyrose-27b-mlx-8bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
