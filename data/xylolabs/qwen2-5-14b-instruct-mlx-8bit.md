# Xylolabs/Qwen2.5-14B-Instruct-MLX-8bit

## Resumen

Xylolabs/Qwen2.5-14B-Instruct-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo Qwen/Qwen2.5-14B-Instruct (revision `cf98f3b3`), desarrollada por Xylolabs para ejecucion en Apple Silicon mediante la libreria `mlx-lm`. El modelo base es un transformer decoder-only de 14 mil millones de parametros de la familia Qwen2.5, orientado a generacion de texto y conversacion, con licencia Apache 2.0.

La cuantizacion aplica cuantizacion afin de 8 bits con grupo g=64, manteniendo normas, escalas y sesgos en BF16. El repositorio ocupa 15,69 GB en disco, lo que permite ejecutarlo en equipos con 24 GB o mas de memoria unificada: con 24 GB se alcanzan 8K tokens de contexto y con 36 GB o mas, 32K. Segun las mediciones del autor frente a la referencia BF16, la divergencia KL media en WikiText-2 es de 0,00175 con un 97,45 % de acuerdo top-1, y en texto held-out la KL baja a 0,00089 con un 98,16 % de acuerdo top-1.

Es relevante ahora porque ofrece una via practica de ejecutar un modelo de 14B en Mac sin GPU dedicada, con perdida de calidad muy reducida respecto a BF16, y porque el autor publica una variante 4-bit complementaria (OBS) de 8,54 GB para entornos con menos memoria, junto con mediciones de precision reproducibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2, modelo base Qwen2.5-14B-Instruct) |
| Parametros totales | 14B (según el modelo base; recuento no verificado por el autor) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 32K tokens (8K con 24 GB de memoria unificada; 32K con 36 GB o mas) |
| Tipos de cuantizacion | 8 bits afin, grupo g=64, normas/scales/biases en BF16 |
| Idiomas soportados | No disponible (no declarados en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors), cuantizado |

## Arquitectura y entrenamiento

Se trata de una cuantizacion post-entrenamiento del modelo Qwen2.5-14B-Instruct, un transformer decoder-only de la familia Qwen2.5. No se ha entrenado ningun modelo nuevo: los pesos provienen de la revision `cf98f3b3` de Qwen/Qwen2.5-14B-Instruct y se han convertido a MLX con cuantizacion afin de 8 bits y tamano de grupo 64, manteniendo normas, escalas y sesgos en BF16 para preservar la precision numerica. El autor no detalla en la model card si el proceso de cuantizacion incluyo recalibracion, destilacion o ajuste fino correctivo.

El modelo base Qwen2.5-14B-Instruct fue entrenado por Alibaba Qwen con datos de preentrenamiento y ajuste instruccional; sin embargo, la model card no proporciona datos sobre el numero de tokens, la composicion del dataset ni el uso de RLHF/DPO o tecnicas de razonamiento adicionales. La innovacion principal de esta variante es operativa: permite inferencia en Apple Silicon con perdida de calidad cuantificada (KL 0,00175 en WikiText-2 y 97,45 % de acuerdo top-1 con la referencia BF16).

## Capacidades

- Generacion de texto y conversacion instruccional (pipeline text-generation, tag conversational).
- Razonamiento y matemáticas heredados del modelo base Qwen2.5-14B-Instruct (no evaluados en esta cuantizacion).
- Generacion de codigo: el modelo base de Qwen2.5 es conocido por su soporte de tareas de programacion; la model card no aporta benchmarks especificos de esta variante.
- Tool calling y function calling: capacidad del modelo base; no se verifica en la model card de la cuantizacion.
- Uso con agentes: la model card incluye un flujo "Quickstart with agents" que insta a un agente a ejecutar el modelo con `mlx-lm`.
- Multilingue: no disponible; los idiomas no se declaran.
- Contexto largo: hasta 32K tokens segun la memoria unificada disponible.
- Ejecucion local en Apple Silicon mediante MLX: el modelo se distribuye como pesos MLX y no como GGUF.

## Casos de uso

- Ejecucion local en macOS: cargar el modelo con `mlx_lm.generate --model Xylolabs/Qwen2.5-14B-Instruct-MLX-8bit --prompt "Hello"` para generar texto sin conexion, aprovechando MLX en Apple Silicon.
- Asistentes conversacionales multirrol en Mac: con 36 GB o mas de memoria unificada, el modelo soporta conversaciones de hasta 32K tokens, adecuado para sesiones de asistencia prolongadas.
- Generacion de codigo en local: usar la variante 8-bit como asistente de programacion en un MacBook Pro, manteniendo el 97,45 % de acuerdo top-1 con el modelo BF16 en WikiText-2.
- Prototipado de agentes: la model card propone un prompt para que un agente de codigo ejecute el modelo en mlx-lm, un flujo pensado para pruebas rapidas de agentes locales.
- Evaluacion de cuantizacion: el autor publica mediciones de KL y acuerdo top-1 frente a BF16, lo que permite usar este modelo como referencia para comparar el impacto de la cuantizacion 8-bit frente a la 4-bit (OBS).
- Documentacion y redaccion en Mac: generacion de texto y resumen en entornos sin GPU dedicada, con un huesped de 24 GB suficiente para contexto de 8K.
- Analisis de texto con ventana media: con 24 GB de memoria unificada, tareas de hasta 8K tokens como clasificacion, extraccion de entidades o resumen de articulos medianos.

## Benchmarks y rendimiento

La model card publica mediciones de precision frente a la referencia BF16 en WikiText-2 y texto held-out, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.):

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit (8-bit afín g=64, BF16 norms/scales/biases) | 15,69 GB | 0,00175 | 97,45 % | 0,00089 | 98,16 % |
| Xylolabs MLX 4-bit (OBS) | 8,54 GB | 0,07005 | 90,07 % | 0,02058 | 94,17 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K ni equivalentes) en la informacion disponible.

## Requisitos de hardware

- Memoria unificada estimada: 24 GB para el modelo 8-bit con contexto de 8K; 36 GB o mas para contexto de 32K.
- Equipos compatibles segun la model card: MacBook Pro, Mac mini (desde 24 GB), Mac Studio (hasta 128 GB y 256 GB en Mac Studio Ultra).
- No se indica compatibilidad con GPU NVIDIA/A100/H100/RTX 4090: el formato es MLX, orientado a Apple Silicon.
- Opciones de despliegue: `mlx-lm` (instalacion via `pip install -U mlx-lm` y ejecucion con `mlx_lm.generate`); tambien referenciado el Model Zoo de Xylolabs. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la model card; no se publican tokens por segundo.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Precision | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-14B-Instruct-MLX-8bit | 15,69 GB | 8K (24 GB) / 32K (36 GB+) | KL 0,00175 (WikiText-2) | Apache 2.0 | MLX, 8-bit | Hugging Face |
| Xylolabs/Qwen2.5-14B-Instruct-MLX-4bit (OBS) | 8,54 GB | no disponible | KL 0,07005 (WikiText-2) | Apache 2.0 | MLX, 4-bit | Hugging Face |
| Qwen/Qwen2.5-14B-Instruct (modelo base) | 14B (BF16) | 32K | referencia BF16 | Apache 2.0 | Safetensors | Hugging Face |

No se identifican en la busqueda web otros modelos comparables de la misma categoria con datos publicados.

## Limitaciones y advertencias

- La cuantizacion introduce degradacion: frente a BF16, la KL media es de 0,00175 en WikiText-2 y el acuerdo top-1 imprimir, por lo que puede haber desviaciones en tareas sensibles a la precision numerica.
- La variante 8-bit ocupa 15,69 GB; en equipos con 24 GB de memoria unificada el contexto maximo practico es de 8K tokens, no de 32K.
- Riesgo de alucinacion: el modelo base Qwen2.5-14B-Instruct no esta libre de alucinaciones; la cuantizacion no añade mitigaciones especificas.
- Idiomas: no disponibles; la model card no declara que idiomas soporta, por lo que no se debe asumir cobertura multilingue.
- Licencia Apache 2.0: permite uso comercial, pero se debe mantener el aviso de licencia; no se tienen en cuenta las condiciones del modelo base, que comparte licencia Apache 2.0.
- Recuento de parametros no verificado por el autor: el dato de 14B proviene del modelo base y no de una verificacion de los pesos.
- No hay benchmarks de tareas (codigo, matematicas, razonamiento) para esta cuantizacion; solo metricas de fidelidad a BF16.
- No se garantiza el soporte de tool calling o agentes tras la cuantizacion: son capacidades heredadas del modelo base no verificadas en la model card.
- La fecha de creacion del repositorio es 2026-12-03 y el numero de descargas es bajo (361), con 0 likes, lo que implica una validacion comunitaria limitada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- Variante 4-bit (OBS): https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-MLX-4bit
- Guia del Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/qwen2.5-14b-instruct-mlx-8bit/
- Repositorio ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio tensix-bfp-gptq de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
