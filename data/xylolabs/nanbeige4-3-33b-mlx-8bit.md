# Xylolabs/Nanbeige4.3-33B-MLX-8bit

## Resumen

Nanbeige4.3-33B-MLX-8bit es una cuantizacion en 8 bits del modelo Nanbeige/Nanbeige4.3-33B, publicada por Xylolabs para su ejecucion en Apple Silicon mediante la libreria MLX. El modelo base es un transformer de 33.000 millones de parametros orientado a generacion de texto y conversacion, y esta cuantizacion lo empaqueta en formato affine de 8 bits con grupo de 64, manteniendo normas, escalas y sesgos en BF16. El repositorio ocupa 35,19 GB en disco.

La relevancia de esta variante radica en que permite ejecutar un modelo de 33B en equipos Apple con memoria unificada de 64 GB o superior, con una perdida de calidad muy reducida frente a la referencia BF16: una divergencia KL media de 0,00850 y una coincidencia top-1 del 96,64 % en WikiText-2, y valores de 0,00582 y 97,31 % en texto held-out. Frente a la variante de 4 bits del mismo autor, la 8-bit casi multiplica por diez la fidelidad (KL de 0,00850 frente a 0,08193) a costa de pasar de 19,13 GB a 35,19 GB.

La ficha describe la cuantizacion y su modelo base; los datos de arquitectura interna, tokens de entrenamiento y capacidades especificas del modelo base no aparecen en la informacion disponible y se marcan como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia llama segun tags); detalles internos no disponibles |
| Parametros totales | 33B (segun el nombre del modelo base; recuento no verificado) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | 32K (segun la tabla de hardware de la model card) |
| Tipos de cuantizacion | 8-bit affine con grupo g=64; normas, escalas y sesgos en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |
| Libreria | mlx / mlx-lm |
| Tamano del repo | 35,19 GB (35,2 GB segun la API) |
| Modelo base | Nanbeige/Nanbeige4.3-33B (commit `df919e1e`) |
| Fecha de creacion | 2026-12-04 |
| Ultima actualizacion | 2026-12-30 |

## Arquitectura y entrenamiento

Esta publicacion es una cuantizacion post-entrenamiento, no un entrenamiento nuevo. El modelo base es un transformer de 33B de la familia Nanbeige, etiquetado como `llama` en los tags del repositorio. La cuantizacion aplica cuantizacion affine de 8 bits con tamano de grupo 64 a los pesos, dejando las capas de normalizacion, escalas y sesgos en BF16 para limitar la degradacion numerica. El resultado se serializa en safetensors en el formato nativo de MLX.

La model card documenta metricas de fidelidad frente a la referencia BF16: en WikiText-2, divergencia KL media de 0,00850 y coincidencia top-1 del 96,64 %; en prosa held-out, KL de 0,00582 y top-1 del 97,31 %. Frente a la variante de 4 bits del mismo autor (OBS), la 8-bit pasa de 0,08193 a 0,00850 de KL en WikiText-2 y de 88,49 % a 96,64 % de coincidencia top-1, con un coste de 19,13 GB a 35,19 GB.

No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y conversacion segun `pipeline_tag: text-generation` y `conversational`.
- Soporte de ejecucion en Apple Silicon mediante `mlx-lm`, con comando `mlx_lm.generate`.
- Compatibilidad con el ecosistema de agentes de programacion (la card incluye un prompt de "quickstart with agents" para lanzar la descarga y ejecucion con un agente de codigo).
- Capacidades de razonamiento, codigo, matematicas, tool calling, vision o modo thinking: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles (los idiomas del modelo no estan listados).

## Casos de uso

- Asistente conversacional local en Mac: con 32K de contexto y 35,19 GB de pesos, el modelo cabe en un MacBook Pro o Mac Studio con 64 GB de memoria unificada, lo que permite mantener conversaciones multi-turno sin conexion a un servicio en la nube.
- Prototipado e investigacion en Apple Silicon: desarrolladores que trabajan con `mlx-lm` pueden ejecutar un 33B para experimentar con prompts, evaluar respuestas o comparar cuantizaciones (8-bit frente a 4-bit) sin depender de GPUs NVIDIA.
- Evaluacion de calidad de cuantizacion: los datos de KL y top-1 publicados en la card permiten usar esta variante como referencia de una cuantizacion de alta fidelidad frente a BF16 en tareas de investigacion sobre compresion de modelos.
- Procesamiento de documentos largos en local: con 32K de tokens de contexto, el modelo puede resumir o extraer informacion de documentos de decenas de miles de palabras en un equipo de escritorio con memoria unificada de 128 GB o 256 GB (Mac Studio / Mac Studio Ultra).
- Generacion de codigo asistida offline: la card menciona el uso con agentes de codificacion en el quickstart; por tanto, el caso de uso previsto incluye tareas de programacion asistida en local, aunque no se documentan benchmarks especificos de codigo.
- Servicios de inferencia privados en estaciones de trabajo Apple: equipos con 128 GB o 256 GB pueden servir el modelo con mlx-lm para aplicaciones internas donde la confidencialidad de los datos impide usar APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La unica metrica documentada es la fidelidad de la cuantizacion frente a la referencia BF16:

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit (este modelo) | 35,19 GB | 0,00850 | 96,64 % | 0,00582 | 97,31 % |
| Xylolabs MLX 4-bit (OBS) | 19,13 GB | 0,08193 | 88,49 % | 0,06083 | 90,56 % |

## Requisitos de hardware

- Memoria unificada recomendada: 64 GB (MacBook Pro / Mac Studio) para ejecutar con 32K de contexto; 128 GB (Mac Studio) y 256 GB (Mac Studio Ultra) tambien soportados, segun la model card.
- Tamano del modelo en disco: 35,19 GB (los pesos deben cargarse completos en la memoria unificada, mas espacio para KV cache y activaciones).
- GPU NVIDIA / AMD / CUDA: no aplica; esta variante usa MLX, que solo funciona en Apple Silicon.
- Despliegue: `mlx-lm` (`pip install -U mlx-lm`; `mlx_lm.generate --model Xylolabs/Nanbeige4.3-33B-MLX-8bit --prompt "Hello"`). No se indica soporte de vLLM, llama.cpp, Ollama o TGI para este repositorio.
- Latencia y throughput: no disponibles.
- Alternativa de menor huella: Xylolabs/Nanbeige4.3-33B-MLX-4bit (19,13 GB) para equipos con 32-48 GB de memoria, con la perdida de fidelidad indicada en la tabla de benchmarks.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano | Fidelidad frente a BF16 | Licencia | Plataforma |
|---|---|---:|---:|---|---|---|
| Xylolabs/Nanbeige4.3-33B-MLX-8bit | 33B | 32K | 35,19 GB | KL 0,00850; top-1 96,64 % (WikiText-2) | Apache 2.0 | Apple Silicon (MLX) |
| Xylolabs/Nanbeige4.3-33B-MLX-4bit | 33B | 32K (no confirmado) | 19,13 GB | KL 0,08193; top-1 88,49 % (WikiText-2) | Apache 2.0 | Apple Silicon (MLX) |
| Nanbeige/Nanbeige4.3-33B (BF16 original) | 33B | No disponible | No disponible | Referencia BF16 | No disponible | Multiplataforma (safetensors) |

No se dispone de datos de benchmarks de tarea para una comparativa con modelos equivalentes de la misma categoria (Llama 3.x 32B, Qwen 2.5 32B, Mistral Large, etc.); por tanto, no se incluye comparacion numerica de rendimiento.

## Limitaciones y advertencias

- El recuento de parametros (33B) procede del nombre del modelo base y no esta verificado por el recuento de pesos; no debe usarse para inferir tamano de memoria de activaciones.
- Solo ejecutable en Apple Silicon mediante MLX; no hay versiones GGUF, vLLM ni TensorRT publicadas por este autor en la informacion disponible.
- La cuantizacion introduce una perdida de fidelidad medible (KL 0,00850 en WikiText-2, top-1 96,64 %) frente al BF16 original, lo que puede afectar a tareas sensibles a la precision numerica.
- El tamano del repositorio (35,19 GB) mas el KV cache para 32K de contexto supera la memoria unificada de equipos con menos de 64 GB; no se recomienda en Macs de 32 GB o menos.
- No se dispone de informacion sobre sesgos, idiomas, alucinacion ni comportamiento en produccion del modelo base; deben evaluarse antes de desplegar.
- La licencia Apache 2.0 permite uso comercial, pero las condiciones que el modelo base Nanbeige pudiera imponer adicionalmente no estan documentadas en esta ficha.
- No hay resultados de benchmarks de tareas (razonamiento, codigo, matematicas), por lo que no se puede afirmar su rendimiento relativo frente a otros modelos de 30-35B.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Nanbeige4.3-33B-MLX-8bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Nanbeige4.3-33B-MLX-4bit
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-33B
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/nanbeige4.3-33b-mlx-8bit/
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
