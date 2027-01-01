# you-are-ok-enough/Qwen3-Coder-30B-A3B-Dihedral-E8P

## Resumen

`Qwen3-Coder-30B-A3B-Dihedral-E8P` es un paquete de cuantizacion de 3 bits del modelo MoE `Qwen/Qwen3-Coder-30B-A3B-Instruct` de Qwen, publicado por el usuario `you-are-ok-enough` el 29 de diciembre de 2026. Aplica un esquema de empaquetado en streaming sobre reticulos E8 ("Dihedral-E8 Packed", abreviado E8P) con `bits=3` y `group_size=64`, orientado a ejecutar el modelo en GPUs de 24 GB o inferiores sin descargar los shards FP16/BF16 originales.

El objetivo es doble: reducir el peso del modelo en disco y en VRAM (el bundle completo pesa 13,43 GB, con una ratio de compresion declarada de 4,923x frente a FP16, es decir, 3,25 bits por parametro) y habilitar inferencia de bajo consumo energetico mediante kernels DP4A. El autor publica una "recibo" de hardware medido en una unica NVIDIA A40 de 48 GB: 12,54 GiB de VRAM asignados tras la inferencia, 124,59 W de potencia media y 4,52 tok/s en decodificacion con lote 1.

Es relevante ahora porque permite desplegar un modelo coder MoE de 30B en tarjetas consumer de 24 GB con requisitos de memoria muy contenidos, a costa de una velocidad de decodificacion claramente inferior a la del modelo original en precision completa. No es un modelo nuevo: la arquitectura, el entrenamiento y las capacidades son las del modelo base de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (herencia del modelo base Qwen3-Coder-30B-A3B-Instruct); pesos cuantizados con empaquetado E8P en reticulos E8 |
| Parametros totales | 30B (modelo base, nomenclatura A3B); el paquete cuantizado ocupa 13,43 GB |
| Parametros activos | 3B (modelo base MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | E8P de 3 bits (`bits=3`, `group_size=64`, 3,25 bpp), 96/96 RMSNorms plegados, pesos de router `gate` excluidos en FP16/BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (pesos); el codigo de servicio `Coolgrey6/dihedral-llm` es AGPL-3.0-or-later con licencia comercial alternativa |
| Formato de pesos | safetensors (3 shards de pesos + `non_linear.safetensors`); kernel DP4A CUDA para inferencia |

## Arquitectura y entrenamiento

El modelo es un Mixture-of-Experts de 30B parametros totales y 3B activos heredado de `Qwen/Qwen3-Coder-30B-A3B-Instruct`. Sobre esa base, el autor no ha reentrenado el modelo, sino que ha aplicado una cuantizacion post-entrenamiento especifica: un empaquetado en streaming de 8 dimensiones sobre el reticuloo E8 con `bits=3` y `group_size=64`, plegando 96 de 96 capas RMSNorm y manteniendo los pesos del router `gate` en FP16/BF16 para preservar el enrutamiento de expertos.

La innovacion tecnica declarada incluye la fusion de grupos MoE: 48 grupos QKV y 6.144 grupos de MLP de expertos (18.624 capas lineales empaquetadas reducidas a 12.384), lo que supone una reduccion del 33,51% en lanzamientos de kernel. El bundle incorpora un `non_linear.safetensors` para que el servidor arranque sin descargar shards FP16 del modelo base. La inferencia usa kernels DP4A CUDA dentro del repositorio `Coolgrey6/dihedral-llm`. No se proporciona informacion sobre datos de entrenamiento, composicion del dataset ni si hubo RLHF o DPO, mas alla de lo publicado por Qwen para el modelo base.

## Capacidades

- Generacion de texto y codigo en Python y TypeScript, verificado por el autor con pruebas sobre `TokenBucket` en Python y `retryWithBackoff` en TypeScript.
- Razonamiento multi-paso y soporte del modo pensamiento heredado del modelo base Qwen3-Coder (etiquetas think en la model card del modelo base).
- Soporte de tool calling y function calling, heredado del modelo base.
- Capacidades multilingues del modelo base: no detalladas en la informacion disponible.
- Ejecucion eficiente en GPUs de 24 GB gracias a los 12,54 GiB de VRAM asignados medidos.

## Casos de uso

- Asistentes de programacion en portatil o estacion de trabajo con GPU de 24 GB: el paquete cabe en una tarjeta como RTX 4090 o RTX 3090 y permite generar codigo Python y TypeScript sin acceso a servidores externos.
- Despliegue en entornos con restricciones de conexion: el bundle arranca sin descargar los shards FP16 del modelo base, gracias al `non_linear.safetensors` incluido, lo que simplifica el aprovisionamiento offline.
- Generacion de codigo en pipelines privados: la cuantizacion preserva los pesos del router `gate` en FP16/BF16, manteniendo la seleccion de expertos del modelo base.
- Prototipos de agentes con tool calling: el modelo base soporta function calling y el paquete lo ejecuta en una unica GPU consumer.
- Investigacion sobre cuantizacion en reticulos: sirve como referencia reproducible con metricas publicas de VRAM, potencia y tiempo de lanzamiento de kernel.
- Evaluacion de eficiencia energetica en inferencia: el autor publica consumo medio de 124,59 W y 27,55 J/tok, util para estimar coste energetico en despliegues.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no hay MMLU, HumanEval, GSM8K ni cifras equivalentes). El autor publica metricas de inferencia en una unica NVIDIA A40 de 48 GB:

| Metrica | Valor medido |
|---|---|
| VRAM asignada tras inferencia | 12,54 GiB (12.842,09 MB) |
| Peso total del paquete | 13,43 GB (11.583 MB weights + 1.270,27 MB non_linear) |
| Ratio de compresion vs FP16 | 4,923x (3,25 bpp) |
| Velocidad de decodificacion B=1 | 4,52 tok/s eager DP4A |
| Tiempo hasta primer token (SSE) | 0,647 s |
| Potencia media / consumo | 124,59 W / 27,5464 J/tok (idle 118,97 W) |
| Reduccion de lanzamientos MoE | 18.624 → 12.384 (33,51%) |

## Requisitos de hardware

- VRAM minima estimada: 12,54 GiB para los pesos en la configuracion medida, mas el overhead del runtime y la cache KV, que depende de la longitud de contexto (no disponible).
- Cabe en GPUs consumer de 24 GB (RTX 4090, RTX 3090) segun la cifra de 12,54 GiB reportada.
- GPU de referencia medida: 1 x NVIDIA A40 de 48 GB.
- Opciones de despliegue: el repositorio `Coolgrey6/dihedral-llm` con `scripts/dihedral_serve.py` y `--bits 3 --fuse`, que levanta un servidor en el puerto 8000. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 0,647 s hasta el primer token (SSE) y 4,52 tok/s en decodificacion con lote 1 en la A40; el autor indica que el despacho agrupado de expertos MoE esta planificado, por lo que el throughput puede mejorar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-Coder-30B-A3B-Dihedral-E8P (este) | 30B totales / 3B activos | no disponible | E8P 3 bits | Apache 2.0 (pesos) | Hugging Face, repo del autor |
| Qwen/Qwen3-Coder-30B-A3B-Instruct | 30B totales / 3B activos | no disponible | FP16/BF16 original | Apache 2.0 | Hugging Face |
| Quantizaciones GGUF/AWQ/GPTQ del mismo base | 30B totales / 3B activos | no disponible | 3-4 bits | Apache 2.0 | No se detallan en la informacion disponible |

No se dispone de datos de rendimiento comparativo del modelo base ni de otras cuantizaciones en la informacion proporcionada, por lo que no es posible cuantificar la perdida de calidad frente al original.

## Limitaciones y advertencias

- La calidad del modelo cuantizado a 3 bits E8P no esta evaluada: no hay benchmarks publicados que permitan compararla con el modelo base.
- El rendimiento de 4,52 tok/s es muy bajo para un modelo de 3B activos y puede ser insuficiente para uso interactivo.
- Los 12,54 GiB de VRAM no incluyen la cache KV; con contextos largos podria superarse el limite de GPUs de 24 GB.
- Los pesos del router `gate` se mantienen en FP16/BF16: no es una cuantizacion completamente uniforme.
- El codigo de servicio `dihedral-llm` es AGPL-3.0-or-later; su uso comercial en servicios en red requiere licencia comercial alternativa, aunque los pesos son Apache 2.0.
- La model card incluye contenido promocional de un proveedor de hosting (GreenAIHosting.com); no afecta al modelo pero debe tenerse en cuenta al evaluar la independencia del paquete.
- El repositorio tiene 0 descargas y 0 likes en la fecha indicada, lo que reduce la evidencia de comunidad sobre su fiabilidad.
- No se informa de sesgos, idiomas soportados ni riesgo de alucinacion especifico de esta cuantizacion.

## Enlaces

- Hugging Face: https://huggingface.co/you-are-ok-enough/Qwen3-Coder-30B-A3B-Dihedral-E8P
- Modelo base: https://huggingface.co/Qwen/Qwen3-Coder-30B-A3B-Instruct
- Repositorio de servicio y kernels: https://github.com/Coolgrey6/dihedral-llm
- Recibo NVML de hardware: https://greenaihosting.com/receipts/qwen3_coder_30b_a3b_3bit_e8p_receipt.json
- Servicio de hosting mencionado en la model card: https://greenaihosting.com
