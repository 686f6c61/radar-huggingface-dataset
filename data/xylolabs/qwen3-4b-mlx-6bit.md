# Xylolabs/Qwen3-4B-MLX-6bit

## Resumen

Xylolabs/Qwen3-4B-MLX-6bit es una cuantizacion en formato MLX de 6 bits del modelo Qwen/Qwen3-4B, desarrollada por Xylolabs para ejecucion en Apple Silicon. El modelo base, Qwen3-4B, es un transformer causal denso de 4.000 millones de parametros (3.600 millones sin embeddings) con 36 capas, atencion con GQA (32 cabezas de consulta y 8 de clave/valor) y una longitud de contexto nativa de 32.768 tokens, ampliable a 131.072 mediante YaRN.

La cuantizacion se ha realizado con el metodo OBS/GPTQ en formato affine de 6 bits con tamano de grupo 64, produciendo un checkpoint de 3,366 GB (6,69 bits por peso). Segun la model card, la perdida de fidelidad frente al modelo BF16 es muy contenida: divergencia KL de 0,004043 en WikiText-2 y 0,003486 en un conjunto held-out, con una tasa de coincidencia top-1 del 97,16 % y 97,42 % respectivamente.

Su relevancia radica en que permite ejecutar un modelo de la familia Qwen3 con capacidad de razonamiento y soporte multilingue en equipos con Apple Silicon y memoria unificada moderada, manteniendo una degradacion de calidad minima respecto al modelo original en BF16. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3), 36 capas, GQA con 32 cabezas Q y 8 KV |
| Parametros totales | 4,0B (3,6B sin embeddings) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens nativos; 131.072 con YaRN |
| Tipos de cuantizacion | MLX affine 6 bits (grupo 64) con OBS/GPTQ; embeddings y LM head en 8 bits; RMSNorms en BF16 |
| Idiomas soportados | 100+ idiomas y dialectos (segun la model card del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B es un transformer causal denso de la generacion Qwen3, con 36 capas y atencion con Grouped Query Attention (32 cabezas de consulta y 8 de clave/valor), lo que reduce el coste de memoria de la cache KV respecto a atencion multi-cabeza completa. La model card del modelo base indica que fue entrenado en dos fases: preentrenamiento y postentrenamiento, e incluye soporte para conmutar entre modo de razonamiento (thinking) y modo sin razonamiento dentro del mismo modelo.

La cuantizacion de Xylolabs aplica OBS/GPTQ en las proyecciones de atencion y de MLP (gate/up/down_proj) a 6 bits affine con grupo 64, mantiene los embeddings y la LM head en 8 bits y los RMSNorms en BF16. El checkpoint ocupa 3,366 GB con 6,69 bits por peso. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base dentro de la informacion proporcionada.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Razonamiento logico y matematico, con conmutacion entre modo de razonamiento (thinking) y modo directo dentro del mismo modelo.
- Generacion de codigo.
- Seguimiento de instrucciones y alineacion con preferencias humanas.
- Capacidades de agente: integracion con herramientas externas en ambos modos (con y sin razonamiento).
- Soporte multilingue de mas de 100 idiomas y dialectos, incluyendo traduccion e instrucciones multilingues.
- Escritura creativa y role-playing.
- No se indica soporte de vision ni audio en la informacion disponible.

## Casos de uso

- Asistente conversacional local en macOS: ejecutable con `mlx-lm` sobre Apple Silicon, adecuado para prototipos y uso personal con memoria unificada de 8-16 GB gracias a sus 3,366 GB de pesos.
- Generacion de codigo en editor o CLI: integrable en flujos de desarrollo local para autocompletado y explicacion de codigo, con la ventaja de no requerir GPU dedicada.
- Razonamiento matematico y resolucion de problemas paso a paso: el modo thinking permite cadenas de razonamiento para tareas de matematicas y logica.
- Atencion al cliente automatizada: conversaciones multi-turno con contexto de hasta 32.768 tokens nativos (ampliable a 131.072 con YaRN), suficiente para historiales extensos.
- Agentes con tool calling: integracion en pipelines que requieren llamadas a funciones externas y razonamiento en varios pasos.
- Traduccion y procesamiento multilingue: cobertura de mas de 100 idiomas para tareas de traduccion y atencion en varios idiomas.
- Analisis de documentos largos: con la extension YaRN a 131.072 tokens, resumen y extraccion de informacion sobre documentos extensos.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad de la cuantizacion frente al modelo base Qwen/Qwen3-4B en BF16 (step=1024):

| Cuantizacion | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Held-out KL | Held-out top-1 (%) | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 4,274 | 0,001937 | 97,88 | 0,001736 | 97,89 | no disponible |
| Xylolabs MLX 6-bit | 3,366 | 0,004043 | 97,16 | 0,003486 | 97,42 | 6/7 |
| Xylolabs MLX 4-bit | 2,318 | 0,060429 | 89,18 | 0,067858 | 88,93 | no disponible |
| Xylolabs MLX 3-bit | 2,039 | 0,157093 | 84,89 | 0,138248 | 85,34 | 6/7 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para esta cuantizacion concreta.

## Requisitos de hardware

- Inferencia orientada a Apple Silicon mediante la libreria MLX (`mlx-lm`).
- Peso del checkpoint: 3,366 GB; con cache KV y overhead de ejecucion, se recomienda al menos 8 GB de memoria unificada para contexto moderado y 16 GB para contextos largos.
- No esta pensado para GPU NVIDIA; el formato MLX es especifico de Apple Silicon.
- Despliegue mediante `mlx-lm` (comando `mlx_lm.generate` o API Python). No es compatible directamente con vLLM, llama.cpp, Ollama ni TGI en su formato actual.
- No se dispone de datos de latencia o throughput en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-MLX-6bit | 4,0B | 32.768 (131.072 con YaRN) | MLX safetensors | Apache 2.0 | Cuantizacion 6-bit OBS/GPTQ para Apple Silicon |
| Xylolabs/Qwen3-4B-MLX-8bit | 4,0B | 32.768 (131.072 con YaRN) | MLX safetensors | Apache 2.0 | Misma familia, 4,274 GB, mayor fidelidad |
| Xylolabs/Qwen3-4B-MLX-4bit | 4,0B | 32.768 (131.072 con YaRN) | MLX safetensors | Apache 2.0 | 2,318 GB, mayor degradacion (KL 0,060429) |
| Qwen/Qwen3-4B (BF16) | 4,0B | 32.768 (131.072 con YaRN) | safetensors | Apache 2.0 | Modelo base sin cuantizar |

La comparativa con alternativas de otros formatos (GGUF, AWQ) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 6 bits introduce una degradacion medible: KL de 0,004043 en WikiText-2 y tasa de coincidencia top-1 del 97,16 %, frente al 97,88 % de la version 8-bit.
- El modelo base puede presentar sesgos heredados de los datos de entrenamiento; no se detallan en la informacion disponible.
- Riesgo de alucinacion propio de los modelos de 4B parametros; la model card del base advierte de repeticiones infinitas si no se ajustan los parametros de muestreo (recomienda `presence_penalty` de 1,5).
- El formato MLX limita su uso a Apple Silicon; no es portable a GPU NVIDIA ni a entornos Linux con CUDA sin reconversion.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen3-4B.
- No se dispone de informacion sobre idiomas concretos ni evaluaciones de seguridad en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-4b-mlx-6bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3-4B-MLX-8bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3-4B-MLX-4bit
- Variante 3-bit: https://huggingface.co/Xylolabs/Qwen3-4B-MLX-3bit
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Repositorio de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
