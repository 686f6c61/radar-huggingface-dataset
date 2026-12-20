# Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-MLX-8bit

## Resumen

NVIDIA-Nemotron-3-Nano-30B-A3B-MLX-8bit es una cuantizacion en 8 bits para Apple MLX del modelo NVIDIA-Nemotron-3-Nano-30B-A3B-BF16 de NVIDIA, publicada por Xylolabs. El modelo original es un transformer de tipo Mixture-of-Experts (MoE) con 30.000 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token (de ahi el sufijo A3B), disenado para generacion de texto y conversacion con un coste de computo por token reducido.

La relevancia de esta ficha radica en que permite ejecutar el modelo en hardware Apple Silicon con memoria unificada, algo imposible con los pesos BF16 originales. La cuantizacion emplea cuantizacion afin de 8 bits con grupo g=64 y normas, escalas y sesgos en BF16, lo que reduce el tamano del repositorio a 33,56 GB manteniendo una divergencia KL media de 0,016924 y una tasa de acuerdo top-1 del 95,45 % frente a la referencia BF16 en WikiText-2.

El modelo se distribuye bajo licencia "other" (heredada de NVIDIA) y esta orientado a despliegues locales en MacBook Pro, Mac mini y Mac Studio con 48 GB o mas de memoria unificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (tag `nemotron_h`, codigo personalizado) |
| Parametros totales | 30B (segun nomenclatura del modelo base) |
| Parametros activos | ~3B (sufijo A3B del modelo base) |
| Longitud de contexto | Hasta 32K en configuraciones de 64 GB o mas; 8K en 48 GB |
| Tipos de cuantizacion | 8 bits afin (g=64, normas/escalas/sesgos en BF16); existe variante 4 bits OBS de 18,87 GB |
| Idiomas soportados | No disponible |
| Licencia | Other |
| Formato de pesos | safetensors (MLX, libreria `mlx`) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture-of-Experts con 30.000 millones de parametros totales y unos 3.000 millones activos por token. La arquitectura se identifica en los metadatos con el tag `nemotron_h` y requiere codigo personalizado (`custom_code`) para su carga. La cuantizacion de Xylolabs aplica cuantizacion afin de 8 bits con tamano de grupo 64, manteniendo las normas, escalas y sesgos en BF16 para preservar la precision numerica de las capas mas sensibles.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La evaluacion de la cuantizacion se realizo midiendo divergencia KL media y acuerdo top-1 frente a la referencia BF16 sobre WikiText-2 y un conjunto de prosa reservada, con resultados de 0,016924 / 95,45 % y 0,008020 / 96,11 % respectivamente.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento y resolucion de tareas complejas, potenciado por la arquitectura MoE que activa solo ~3B parametros por token.
- Ejecucion local en Apple Silicon mediante MLX (`mlx_lm.generate`).
- Contexto extendido de hasta 32K tokens en equipos con 64 GB o mas de memoria unificada.
- Compatibilidad con el ecosistema `ml-explore/mlx-lm`.
- No se dispone de informacion sobre soporte de tool calling, function calling, agentes, vision, audio o modo de razonamiento explicito en la documentacion proporcionada.

## Casos de uso

- Asistente de conversacion local en Mac: el modelo puede gestionar dialogos multi-turno en un MacBook Pro o Mac mini con 48 GB de memoria unificada usando ventanas de hasta 8K tokens, sin depender de servicios en la nube.
- Generacion de texto en produccion sobre Apple Silicon: con 32K tokens de contexto en Mac Studio de 64 GB o mas, es adecuado para tareas de redaccion larga, resumenes de documentos extensos y analisis de contratos o informes.
- Prototipado de aplicaciones de IA en local: desarrolladores que necesitan iterar sobre prompts y pipelines sin coste de API pueden usar `mlx_lm.generate` con los pesos cuantizados de 33,56 GB.
- Procesamiento de documentos tecnicos: la combinacion de arquitectura MoE (coste por token reducido) y contexto de 32K permite analizar documentacion tecnica extensa en equipos de sobremesa Apple.
- Investigacion en cuantizacion: el modelo sirve como caso de estudio de cuantizacion afin de 8 bits con grupo 64, con metricas KL y top-1 publicadas frente a la referencia BF16 y frente a la variante 4 bits OBS.
- Evaluacion comparativa de despliegues locales: util para equipos que comparan el rendimiento de MLX frente a otras rutas de inferencia (llama.cpp, vLLM) en el mismo modelo base.

## Benchmarks y rendimiento

Metricas de fidelidad de la cuantizacion frente a la referencia BF16 (divergencia KL media y acuerdo top-1):

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 33,56 GB | 0,016924 | 95,45 % | 0,008020 | 96,11 % |
| Xylolabs MLX 4-bit (OBS) | 18,87 GB | 0,029054 | 93,01 % | 0,030982 | 92,62 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada para inferencia: 33,56 GB de pesos en 8 bits, mas overhead de contexto y runtime; se recomienda un minimo de 48 GB de memoria unificada.
- Equipos recomendados: MacBook Pro o Mac mini con 48 GB (contexto 8K); MacBook Pro o Mac Studio con 64 GB (contexto 32K); Mac Studio con 128 GB (contexto 32K); Mac Studio Ultra con 256 GB (contexto 32K).
- No cabe en GPU consumer NVIDIA ni en Apple Silicon con menos de 48 GB de memoria unificada en esta cuantizacion; la variante 4 bits de 18,87 GB reduce el requisito.
- Opciones de despliegue: `mlx_lm.generate` de ml-explore/mlx-lm; existe una guia de ejecucion en modelzoo.xylolabs.com.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs NVIDIA-Nemotron-3-Nano-30B-A3B-MLX-8bit | 30B totales / ~3B activos | 8K-32K segun memoria | MLX safetensors 8 bits (33,56 GB) | Other | Hugging Face, 238 descargas |
| Xylolabs NVIDIA-Nemotron-3-Nano-30B-A3B-MLX-4bit | 30B totales / ~3B activos | No disponible | MLX 4 bits OBS (18,87 GB) | Other | Hugging Face |
| nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16 | 30B totales / ~3B activos | No disponible | BF16 safetensors | Other | Hugging Face (modelo base) |

No se dispone de informacion sobre modelos comparables de otros autores en la documentacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion en 8 bits introduce una divergencia KL media de 0,016924 frente a BF16 en WikiText-2; aunque el acuerdo top-1 es del 95,45 %, puede haber degradacion en tareas sensibles a precision numerica.
- La licencia es "other": es necesario revisar los terminos de NVIDIA del modelo base antes de cualquier uso comercial.
- Los idiomas soportados no estan documentados en la informacion disponible.
- El modelo requiere codigo personalizado (`custom_code`) y la libreria MLX, por lo que no es directamente portable a otros runtimes sin conversion.
- No se dispone de datos sobre sesgos, tasas de alucinacion ni evaluaciones de seguridad.
- El contexto maximo depende de la memoria unificada disponible: en equipos de 48 GB queda limitado a 8K tokens.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir el tamano de pesos o VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-MLX-8bit
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16
- Variante 4 bits: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-MLX-4bit
- Guia de ejecucion: https://modelzoo.xylolabs.com/m/nvidia-nemotron-3-nano-30b-a3b-mlx-8bit/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
