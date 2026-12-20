# Xylolabs/Qwen2.5-14B-Instruct-MLX-8bit

## Resumen

Qwen2.5-14B-Instruct-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo Qwen/Qwen2.5-14B-Instruct, publicada por Xylolabs. El objetivo es ofrecer una version del modelo de 14.000 millones de parametros de Qwen ejecutable de forma nativa en Apple Silicon mediante la libreria MLX, manteniendo una fidelidad muy alta respecto al modelo original en BF16. El repositorio ocupa 15,7 GB y se distribuye en formato safetensors con cuantizacion afin de 8 bits y grupo de 64.

La relevancia de esta ficha radica en que permite ejecutar un modelo instructivo de gama media-alta en equipos Mac con memoria unificada de 24 GB o superior, algo inviable con los pesos en BF16. La cuantizacion emplea normas, escalas y sesgos en BF16, lo que reduce la perdida de calidad: la divergencia KL media frente a la referencia BF16 es de 0,001753 en WikiText-2 y 0,000887 en prosa reservada, con una coincidencia top-1 del 97,45 % y 98,16 % respectivamente.

El modelo hereda las capacidades del Qwen2.5-14B-Instruct original (generacion de texto, razonamiento, codigo, matematicas y soporte multilingue) y se publica bajo licencia Apache 2.0. El autor mantiene ademas una variante de 4 bits (Xylolabs/Qwen2.5-14B-Instruct-MLX-4bit) para equipos con menos memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), cuantizado en MLX |
| Parametros totales | 14B (modelo base Qwen2.5-14B-Instruct) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 32K tokens segun memoria disponible (8K en equipos de 24 GB) |
| Tipos de cuantizacion | 8 bits afin, grupo g=64, normas/escalas/sesgos en BF16 |
| Idiomas soportados | No disponible en la informacion proporcionada (el modelo base Qwen2.5 soporta multiples idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |
| Tamano del repositorio | 15,7 GB |
| Libreria | mlx (mlx-lm) |
| Modelo base | Qwen/Qwen2.5-14B-Instruct (revision cf98f3b3) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen2.5-14B-Instruct: un transformer decoder-only denso de 14.000 millones de parametros con atencion causal estandar y soporte de contexto largo (hasta 32K tokens en el modelo original). Esta publicacion no reentrena el modelo, sino que aplica una cuantizacion post-entrenamiento de 8 bits en formato MLX, con cuantizacion afin por grupos de 64 elementos y parametros auxiliares (normas, escalas y sesgos) mantenidos en BF16 para preservar la precision numerica.

El autor reporta metricas de fidelidad frente a la referencia BF16 sobre WikiText-2 y prosa reservada: divergencia KL media de 0,001753 y 0,000887, y coincidencia top-1 del 97,45 % y 98,16 %. La variante de 4 bits del mismo autor, basada en OBS, presenta una divergencia KL notablemente mayor (0,0700 en WikiText-2 y 0,0206 en prosa reservada), lo que justifica la existencia de la version de 8 bits cuando la memoria lo permite. No se dispone de informacion sobre el proceso de entrenamiento original (tokens, composicion del dataset, RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional e instructiva, heredada de Qwen2.5-14B-Instruct.
- Razonamiento y resolucion de problemas de matematicas y logica (capacidades del modelo base; no se aportan benchmarks en esta ficha).
- Generacion y comprension de codigo en multiples lenguajes (capacidad del modelo base).
- Soporte multilingue (el modelo base Qwen2.5 cubre multiples idiomas; la lista concreta no esta disponible en la informacion proporcionada).
- Ejecucion nativa en Apple Silicon mediante MLX y mlx-lm.
- Compatibilidad con el pipeline text-generation de Hugging Face.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling ni modo de razonamiento explicito para esta cuantizacion concreta.

## Casos de uso

- Asistente conversacional local en Mac: ejecutar el modelo con `mlx_lm.generate` o `mlx_lm.server` en un MacBook Pro o Mac mini con 24 GB de memoria unificada, usando contexto de hasta 8K tokens para conversaciones multi-turno sin depender de la nube.
- Generacion de codigo en el puesto de trabajo: integrar el modelo en un flujo local de autocompletado o revision de codigo en macOS, aprovechando sus capacidades de codigo heredadas del modelo base y su baja huella de memoria (15,7 GB) frente a la version BF16.
- Procesamiento de documentos largos en local: con 32K tokens de contexto en equipos de 36 GB o mas, resumir o extraer informacion de contratos, informes o articulos sin enviar datos a servicios externos.
- Prototipado de aplicaciones de IA en Apple Silicon: usar la API de mlx-lm para desarrollar y probar agentes o pipelines conversacionales en local antes de desplegarlos en infraestructura GPU.
- Evaluacion comparativa de cuantizaciones: servir como referencia de 8 bits frente a la variante de 4 bits del mismo autor, midiendo el impacto en calidad (KL y top-1) y en memoria en tareas reales.
- Educacion e investigacion: disponer de un modelo instructivo de 14B con licencia Apache 2.0 para experimentos academicos en un portatil, sin necesidad de GPU dedicada.
- Servidor local de inferencia: desplegar `mlx_lm.server` en un Mac Studio con 64 GB o mas para atender peticiones de texto de un pequeno equipo interno con contexto de 32K.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo reporta metricas de fidelidad de la cuantizacion frente a la referencia BF16:

| Metrica | MLX 8-bit | MLX 4-bit (OBS) |
|---|---|---|
| Tamano | 15,69 GB | 8,54 GB |
| WikiText-2 KL | 0,001753 | 0,070046 |
| WikiText-2 top-1 | 97,45 % | 90,07 % |
| Prosa reservada KL | 0,000887 | 0,020581 |
| Prosa reservada top-1 | 98,16 % | 94,17 % |

## Requisitos de hardware

- Memoria unificada estimada: 15,7 GB de pesos, por lo que se recomienda un minimo de 24 GB de memoria unificada en Apple Silicon.
- Equipos soportados segun el autor: MacBook Pro / Mac mini con 24 GB (contexto 8K), MacBook Pro con 36 GB (contexto 32K), MacBook Pro / Mac mini con 48 GB (32K), MacBook Pro / Mac Studio con 64 GB (32K), Mac Studio con 128 GB (32K) y Mac Studio Ultra con 256 GB (32K).
- No es ejecutable en GPU NVIDIA/AMD mediante MLX; para esas plataformas habria que usar el modelo base Qwen2.5-14B-Instruct en otro formato (GGUF, safetensors) con llama.cpp, vLLM o TGI.
- Despliegue: libreria mlx-lm (`mlx_lm.generate`, `mlx_lm.server`) y el Model Zoo de Xylolabs.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-14B-Instruct-MLX-8bit | 14B | Hasta 32K (segun memoria) | MLX, 8 bits | Apache 2.0 | Hugging Face |
| Xylolabs/Qwen2.5-14B-Instruct-MLX-4bit | 14B | No disponible | MLX, 4 bits (OBS) | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-14B-Instruct | 14B | 32K (modelo original) | Safetensors BF16 | Apache 2.0 | Hugging Face |

La version de 8 bits ocupa 15,69 GB frente a los 8,54 GB de la de 4 bits, con una fidelidad muy superior (KL de 0,001753 frente a 0,070046 en WikiText-2). Frente al modelo base en BF16, reduce el espacio en disco y memoria a aproximadamente la mitad. No se dispone de comparativas con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion de 8 bits introduce una degradacion minima pero no nula frente al BF16 (coincidencia top-1 del 97,45 % en WikiText-2); en tareas sensibles a la precision numerica conviene validar resultados.
- El modelo esta limitado a Apple Silicon via MLX; no es portable directamente a CUDA sin reconvertir o usar el modelo base.
- El contexto efectivo depende de la memoria disponible: en equipos de 24 GB se limita a 8K tokens, no a los 32K del modelo original.
- La lista de idiomas soportados no esta documentada en esta ficha; debe consultarse la model card de Qwen2.5-14B-Instruct.
- Riesgo de alucinacion inherente a los modelos de lenguaje de 14B; no se han publicado evaluaciones especificas de esta cuantizacion.
- Sesgos conocidos del modelo base Qwen2.5-14B-Instruct no documentados en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar los terminos del modelo base Qwen2.5-14B-Instruct.
- El recuento de parametros del repositorio no esta verificado; el tamano de 14B se infiere del modelo base declarado.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- Variante 4 bits: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-MLX-4bit
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/qwen2.5-14b-instruct-mlx-8bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-MLX-8bit/blob/main/BENCHMARKS.md
