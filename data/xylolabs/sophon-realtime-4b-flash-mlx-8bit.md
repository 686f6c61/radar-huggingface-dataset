# Xylolabs/Sophon-Realtime-4B-Flash-MLX-8bit

## Resumen

Sophon-Realtime-4B-Flash-MLX-8bit es una cuantizacion en 8 bits para Apple Silicon (framework MLX) del modelo adventists-ai/Sophon-Realtime-4B-Flash, realizada por Xylolabs. Se distribuye como un paquete de pesos safetensors en formato MLX, con cuantizacion afin de 8 bits y grupos de 64, y mantiene las normas, escalas y sesgos en BF16. El repositorio ocupa 4,3 GB, frente a los 4,27 GB declarados para los pesos cuantizados.

El modelo base es un transformer de la familia Qwen3, segun las etiquetas del repositorio, con 4.000 millones de parametros en el nombre (no se verifica el recuento exacto en la informacion disponible) y una ventana de contexto de 32K tokens, segun la tabla de hardware de la model card. Esta pensado para generacion de texto conversacional y despliegue en tiempo real sobre equipos Mac con memoria unificada.

Su relevancia radica en que permite ejecutar localmente un modelo de 4B con una fidelidad muy alta respecto al BF16 de referencia: la divergencia KL media en WikiText-2 es de 0,00143 y la coincidencia top-1 del 97,81%. Frente a la variante de 4 bits del mismo autor (2,32 GB, KL 0,05030), la version de 8 bits sacrifica casi el doble de memoria a cambio de una perdida de precision mucho menor, lo que la hace adecuada para entornos donde 4,3 GB caben sin problema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, segun tags; detalles no disponibles) |
| Parametros totales | 4B nominales segun el nombre del modelo; recuento exacto no disponible |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 32K tokens (segun la tabla de hardware de la model card) |
| Tipos de cuantizacion | 8 bits afin, grupo 64, normas/escalas/sesgos en BF16 |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |

## Arquitectura y entrenamiento

El modelo base es adventists-ai/Sophon-Realtime-4B-Flash, etiquetado como qwen3 en Hugging Face, lo que apunta a una arquitectura transformer derivada de la familia Qwen3. La informacion disponible no detalla el numero de capas, cabezas de atencion ni las innovaciones especificas del base model (por ejemplo, si usa decodificacion especulativa, atencion linear o modos de razonamiento); esos datos figuran en la model card del modelo original, no en la de esta cuantizacion.

La model card describe unicamente el proceso de cuantizacion: cuantizacion afin de 8 bits con grupo de 64 aplicada por Xylolabs, manteniendo normas, escalas y sesgos en BF16. La validacion se hace contra el modelo BF16 de referencia (commit 052cb793) sobre WikiText-2 y prosa reservada, midiendo divergencia KL media y coincidencia top-1. No se aportan datos de entrenamiento (tokens, composicion del dataset, RLHF o DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline text-generation, etiqueta conversational).
- Razonamiento y generacion de codigo y matematicas propias de la familia Qwen3; no se detallan capacidades especificas en la informacion disponible.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (el campo de idiomas no esta informado).
- Capacidades especiales (vision, audio, modo thinking o etiquetas think): no disponibles.
- Ejecucion local en Apple Silicon mediante MLX, con instrucciones de arranque rapido con `mlx_lm.generate` y un flujo pensado para agentes de programacion.

## Casos de uso

- Asistente conversacional local en Mac: con 32K de contexto y un tamano de 4,3 GB, el modelo cabe en MacBook Air o Mac mini de 16 GB de memoria unificada, lo que permite mantener conversaciones largas sin salir del dispositivo.
- Generacion de texto en tiempo real en aplicaciones de escritorio: los 4,27 GB de pesos dejan margen de memoria para el KV cache y el resto del sistema, lo que encaja en escenarios donde se prioriza la baja fidelidad por precision frente al 4 bits.
- Prototipado de aplicaciones LLM sin GPU dedicada: usando mlx-lm sobre Apple Silicon se puede iterar sin infraestructura de nube, con un modelo derivado de Qwen3 de 4B y contexto de 32K.
- Evaluaciones comparativas de cuantizacion: el modelo publica divergencia KL y coincidencia top-1 frente a BF16, por lo que sirve como referencia para medir el efecto de la cuantizacion en tareas propias.
- Generacion y resumen de documentos largos: la ventana de 32K permite procesar articulos, informes o transcripciones completas en una sola pasada.
- Agente local de codigo en el editor: a traves del flujo documentado en la model card (un prompt de arranque para agentes de programacion y mlx-lm) se puede desplegar en un Mac de desarrollo; el soporte concreto de tool calling no esta documentado.
- Inferencia offline en entornos sin red: al distribuirse como safetensors locales y ejecutarse con mlx-lm, el modelo funciona sin conexion en equipos Apple Silicon.

## Benchmarks y rendimiento

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 4,27 GB | 0,00143 | 97,81 % | 0,00144 | 98,25 % |
| Xylolabs MLX 4-bit (OBS) | 2,32 GB | 0,05030 | 88,89 % | 0,05598 | 89,49 % |

Las metricas comparan cada cuantizacion frente al modelo BF16 de referencia. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card remite a un archivo BENCHMARKS.md del repositorio para todos los archivos y variantes.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 4,27 GB solo para los pesos en 8 bits; la model card indica que el modelo cabe con 32K de contexto en equipos con 16 GB o mas de memoria unificada (MacBook Air, Mac mini, MacBook Pro, Mac Studio y Mac Studio Ultra).
- Hardware soportado: Apple Silicon con memoria unificada; la model card lista configuraciones de 16, 24, 36, 48, 64, 128 y 256 GB, todas con 32K de contexto.
- GPU consumer: si, en Mac con chip de Apple; no hay soporte documentado para GPUs NVIDIA en la informacion disponible.
- Opciones de despliegue: mlx-lm (`pip install -U mlx-lm`; `mlx_lm.generate --model Xylolabs/Sophon-Realtime-4B-Flash-MLX-8bit --prompt "Hello"`). No se documentan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tamano | Bits | Contexto | Fidelidad vs BF16 (WikiText-2 KL / top-1) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|---|
| Sophon-Realtime-4B-Flash-MLX-8bit (este) | 4,27 GB | 8 | 32K | 0,00143 / 97,81 % | Apache 2.0 | Hugging Face, libreria mlx |
| Sophon-Realtime-4B-Flash-MLX-4bit (OBS) | 2,32 GB | 4 | 32K (no verificado en su card) | 0,05030 / 88,89 % | Apache 2.0 | Hugging Face, libreria mlx |
| adventists-ai/Sophon-Realtime-4B-Flash (base BF16) | No disponible | 16 (BF16) | No disponible en esta ficha | Referencia | Apache 2.0 (presumible por la derivada; no verificado) | Hugging Face |

No se han encontrado en la informacion disponible otros modelos comparables de la misma categoria o tamano distintos de las variantes del propio autor.

## Limitaciones y advertencias

- Sesgos: no disponibles; no se describe la composicion del dataset ni evaluaciones de sesgo.
- Alucinacion: riesgo inherente a los modelos generativos de 4B; no se aportan tasas de alucinacion.
- Idiomas: el campo de idiomas soportados no esta informado, por lo que no se puede garantizar el rendimiento multilingue.
- Licencia Apache 2.0: permite uso comercial con atribucion y aviso de cambios; conviene verificar las condiciones del modelo base adventists-ai/Sophon-Realtime-4B-Flash antes de redistribuir.
- Restriccion de plataforma: los pesos estan en formato MLX y solo se ha documentado su ejecucion en Apple Silicon; no hay evidencias de compatibilidad con CUDA u otros backends.
- El recuento de parametros del nombre (4B) no esta verificado y no debe usarse para inferir tamano de pesos o VRAM; el dato fiable es el tamano de los pesos cuantizados (4,27 GB).
- La cuantizacion introduce una perdida pequena pero medible de precision respecto a BF16 (KL 0,00143, top-1 97,81 %), tipica de aplicaciones conversacionales pero relevante en tareas de precision estricta.
- La ventana de contexto de 32K proviene de la tabla de hardware de la model card; no se documenta el comportamiento con entradas cercanas al limite.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Sophon-Realtime-4B-Flash-MLX-8bit
- Modelo base: https://huggingface.co/adventists-ai/Sophon-Realtime-4B-Flash
- Variante 4 bits: https://huggingface.co/Xylolabs/Sophon-Realtime-4B-Flash-MLX-4bit
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/sophon-realtime-4b-flash-mlx-8bit/
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio del autor (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Archivo de benchmarks del repo: ./BENCHMARKS.md (referenciado en la model card)
