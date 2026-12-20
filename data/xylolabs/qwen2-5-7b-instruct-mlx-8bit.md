# Xylolabs/Qwen2.5-7B-Instruct-MLX-8bit

## Resumen

Xylolabs/Qwen2.5-7B-Instruct-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo Qwen/Qwen2.5-7B-Instruct, desarrollada por Xylolabs para su ejecucion en Apple Silicon. El modelo conserva la arquitectura original de Qwen2.5-7B-Instruct (transformer denso de 7.000 millones de parametros) y la reduce a un peso de repositorio de 8,1 GB (8,09 GB segun la model card), manteniendo una fidelidad muy alta respecto a la referencia en BF16: divergencia KL media de 0,001391 y un 97,76 % de coincidencia top-1 en WikiText-2.

La relevancia de esta ficha radica en que permite ejecutar un modelo instructivo de 7B con calidad casi identica a la version completa en equipos Apple con memoria unificada, usando el framework MLX y la libreria ml-explore/mlx-lm. La cuantizacion emplea afinidad de 8 bits con grupo g=64 y normas, escalas y sesgos en BF16, lo que explica la baja perdida de precision frente a alternativas de 4 bits (KL de 0,0368 en la variante MLX 4-bit del mismo autor).

El modelo esta publicado bajo licencia Apache 2.0 y se distribuye como pesos safetensors en formato MLX. No se dispone de datos sobre idiomas soportados en los metadatos de la ficha de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2) |
| Parametros totales | 7B (heredados del modelo base Qwen/Qwen2.5-7B-Instruct) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Hasta 32K segun la tabla de hardware de la model card (8K en equipos de 16 GB) |
| Tipos de cuantizacion | 8 bits (afinidad 8-bit, grupo g=64, normas/escalas/sesgos en BF16) |
| Idiomas soportados | No disponible en los metadatos de la ficha |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato MLX |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento del checkpoint Qwen/Qwen2.5-7B-Instruct (referencia de commit `a09a3545`), un transformer denso de 7.000 millones de parametros con atencion causal estandar. La cuantizacion se realiza con el framework MLX de Apple, aplicando cuantizacion afin de 8 bits con tamano de grupo 64 y manteniendo en BF16 las normas, escalas y sesgos para preservar la precision numerica. No se ha realizado un reentrenamiento: los pesos cuantizados derivan directamente del modelo base instructivo.

La model card reporta una evaluacion de fidelidad frente a la referencia BF16 en WikiText-2 y en prosa reservada (held-out), midiendo divergencia KL media y acuerdo top-1. Los resultados (KL 0,001391 y 97,76 % top-1 en WikiText-2; KL 0,001103 y 98,23 % top-1 en held-out) indican una degradacion muy baja, sustancialmente menor que la de la variante MLX 4-bit del mismo autor (KL 0,0368 y 91,01 % top-1 en WikiText-2). No se dispone de informacion sobre el dataset de entrenamiento original del modelo base, ni sobre si se aplico RLHF o DPO, en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en modo instructivo, heredada de Qwen2.5-7B-Instruct.
- Razonamiento y resolucion de problemas de varios pasos, segun las capacidades del modelo base.
- Generacion y comprension de codigo, segun el modelo base.
- Capacidades matematicas, segun el modelo base.
- Soporte de tool calling y function calling, segun el modelo base.
- Capacidades multilingues: no disponibles en los metadatos de esta ficha (el modelo base Qwen2.5 soporta varios idiomas, pero no se detalla en esta ficha).
- Ejecucion local en Apple Silicon mediante MLX y mlx-lm.
- No se dispone de informacion sobre modo thinking, vision o audio en esta ficha.

## Casos de uso

- Asistente conversacional local en Mac: ejecutar el modelo con `mlx_lm.generate` o `mlx_lm.chat` en un MacBook con 16-24 GB de memoria unificada para conversaciones multi-turno, aprovechando la ventana de hasta 32K tokens en equipos de 24 GB o mas.
- Generacion de codigo en el puesto de trabajo: usar el modelo como asistente de programacion offline en un MacBook Pro, con soporte de tool calling heredado del modelo base para integrarse en flujos de edicion y ejecucion de codigo.
- Prototipado de agentes locales: desplegar agentes de varios pasos en Apple Silicon sin dependencia de la nube, con contexto de 32K tokens en configuraciones de 24 GB o superiores.
- Procesamiento de documentos largos en local: resumir o extraer informacion de textos de hasta 32K tokens en un Mac Studio o MacBook Pro de 36-64 GB, manteniendo los datos en el dispositivo.
- Evaluacion comparativa de cuantizaciones: usar esta variante de 8 bits como referencia de alta fidelidad (KL 0,0014) frente a la variante 4-bit (KL 0,0368) para medir el impacto de la cuantizacion en tareas concretas.
- Servicio de inferencia en red local: exponer el modelo mediante mlx-lm en un Mac mini o Mac Studio como endpoint de generacion de texto para herramientas internas, dado el bajo coste energetico de Apple Silicon.
- Educacion e investigacion: reproducir experimentos de cuantizacion y fidelidad numerica en hardware de consumo Apple sin GPU dedicada.

## Benchmarks y rendimiento

| Metrica | Xylolabs MLX 8-bit | Xylolabs MLX 4-bit (OBS) |
|---|---:|---:|
| Tamano | 8,09 GB | 4,39 GB |
| WikiText-2 KL | 0,001391 | 0,03683593423778133 |
| WikiText-2 top-1 | 97,76 % | 91,00980392156863 % |
| Held-out KL | 0,001103 | 0,023598881500542696 |
| Held-out top-1 | 98,23 % | 92,93137254901961 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos anteriores son metricas de fidelidad frente a la referencia BF16, no de rendimiento en tareas.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 8,09 GB de pesos; la model card indica que cabe en equipos de 16 GB con contexto de 8K y en equipos de 24 GB o superiores con contexto de 32K.
- GPU recomendadas: Apple Silicon (MacBook Air, MacBook Pro, Mac mini, Mac Studio, Mac Studio Ultra). No se indica soporte para GPU NVIDIA o AMD en la informacion disponible.
- Cabe en GPU de consumo: si, en equipos Apple con memoria unificada de 16 GB o mas.
- Opciones de despliegue: mlx-lm (comando `mlx_lm.generate --model Xylolabs/Qwen2.5-7B-Instruct-MLX-8bit --prompt "Hello"`), y el Model Zoo de Xylolabs (modelzoo.xylolabs.com).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Xylolabs/Qwen2.5-7B-Instruct-MLX-8bit | 7B | Hasta 32K | 8-bit MLX | Apache 2.0 | Hugging Face, mlx-lm |
| Xylolabs/Qwen2.5-7B-Instruct-MLX-4bit | 7B | No disponible | 4-bit MLX (OBS) | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-7B-Instruct | 7B | No disponible en esta ficha | BF16 | Apache 2.0 | Hugging Face |

La variante 8-bit ofrece mayor fidelidad (KL 0,0014 frente a 0,0368) a cambio de casi el doble de tamano (8,09 GB frente a 4,39 GB). El modelo base BF16 es la referencia de calidad, pero ocupa aproximadamente el doble que la variante 8-bit.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al derivar del modelo base, hereda los sesgos de Qwen/Qwen2.5-7B-Instruct.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; la cuantizacion de 8 bits introduce una degradacion minima (KL 0,0014) pero no elimina el riesgo inherente del modelo base.
- Limitaciones de contexto o idioma: el contexto maximo practico depende de la memoria del equipo (8K en 16 GB, 32K en 24 GB o mas). Los idiomas soportados no estan documentados en esta ficha.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y aviso de cambios.
- Caveats para produccion: el modelo solo es ejecutable en Apple Silicon con MLX; no es compatible con vLLM, llama.cpp, Ollama ni TGI segun la informacion disponible. El recuento de parametros de la ficha de Hugging Face no esta verificado; no se debe inferir tamano de pesos o VRAM a partir de el. El modelo tiene 157 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-MLX-8bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/qwen2.5-7b-instruct-mlx-8bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
