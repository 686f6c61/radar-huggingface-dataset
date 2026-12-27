# Xylolabs/gemma-4-E2B-MLX-6bit

## Resumen

Xylolabs/gemma-4-E2B-MLX-6bit es una cuantizacion a 6 bits en formato MLX del modelo google/gemma-4-E2B, realizada por Xylolabs con tecnicas OBS/GPTQ. El modelo esta pensado para ejecutarse con `mlx-lm` en hardware Apple Silicon, y el repositorio ocupa 3.886 GB en disco. La cuantizacion es de tipo afino (affine) de 6 bits con escalas float16 y tamano de grupo 64/32, con embeddings y cabeza de salida a 8 bits.

El objetivo de esta version es ofrecer un equilibrio entre memoria ocupada y fidelidad respecto al modelo original en BF16: segun la model card, la divergencia KL media es de 0.004587 y la coincidencia top-1 es del 96.39% frente a la referencia exacta en MLX BF16. Es la opcion intermedia de la familia de cuantizaciones publicada por Xylolabs (3, 4, 6 y 8 bits), recomendada por el autor para equipos Mac con 8 GB de memoria unificada.

El modelo base es google/gemma-4-E2B, un modelo de generacion de texto de Google. No se dispone en la informacion proporcionada de datos sobre arquitectura interna, numero de parametros, longitud de contexto ni idiomas soportados del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio solo indica que es el modelo base google/gemma-4-E2B, etiqueta gemma4) |
| Parametros totales | no disponible (el recuento de parametros del repositorio figura como sin verificar y no debe usarse para inferir tamano) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits affine MLX (escalas float16, grupo de tamano 64/32, embeddings y cabeza de 8 bits), cuantizada con OBS/GPTQ |
| Idiomas soportados | no disponible |
| Licencia | Apache License 2.0 |
| Formato de pesos | MLX safetensors (libreria `mlx`) |
| Tamano del repositorio | 3.886 GB (3.9 GB segun metadatos de Hugging Face) |
| Libreria de inferencia | mlx-lm (probado con la version 0.32.2) |
| Pipeline | text-generation (solo texto) |
| Fecha de creacion | 2026-12-08 |
| Ultima actualizacion | 2026-12-26 |
| Descargas / likes | 977 / 1 |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna (transformer, MoE, hibrido u otra) ni sobre los datos de entrenamiento, numero de tokens, composicion del dataset o tecnicas de alineamiento del modelo base google/gemma-4-E2B en la informacion proporcionada.

Lo que si documenta la model card es el proceso de cuantizacion: los pesos se obtienen mediante cuantizacion affine de 6 bits en MLX con escalas en float16, tamano de grupo 64/32 y embeddings y cabeza de salida a 8 bits, usando OBS/GPTQ como metodo de cuantizacion. La evaluacion de fidelidad se realizo en `mlx-lm` frente a la referencia exacta MLX BF16 con `bos=2` y fragmentos de 512 tokens (40 fragmentos de WikiText-2, 20 de Chat y 20 de Held-out). El repositorio incluye `BENCHMARKS.md`, `accuracy-by-size.csv` y graficas de divergencia KL y coincidencia top-1 por tamano.

## Capacidades

- Generacion de texto en modo solo texto (el repositorio no incluye pesos de vision ni audio).
- Compatible con el pipeline `text-generation` de Hugging Face.
- Ejecucion nativa en Apple Silicon a traves de `mlx-lm` 0.32.2.
- Capacidades de razonamiento, codigo, matematicas, tool calling o agentes: no disponibles en la informacion proporcionada (dependen del modelo base y no se detallan aqui).
- Capacidades multilingues: no disponibles.

## Casos de uso

- Inferencia local en MacBook Air o Mac mini con 8 GB de memoria unificada: segun la tabla de hardware de la model card, esta es la cuantizacion recomendada para equipos con 8 GB; el repositorio ocupa 3.886 GB y deja margen para el sistema operativo y el contexto.
- Prototipado offline en estaciones Apple Silicon: permite ejecutar un modelo Gemma 4 sin conexion a red usando `mlx_lm.generate --model Xylolabs/gemma-4-E2B-MLX-6bit --prompt ...`.
- Cuantizacion de referencia en estudios de compresion: el autor publica divergencia KL, coincidencia top-1 y una comprobacion de respuestas (7/7 en 6 bits) que permiten comparar fidelidad entre niveles de cuantizacion.
- Automatizacion de tareas de generacion de texto corto en local: el tamano reducido facilita desplegar generacion en portatiles sin GPU dedicada.
- Evaluacion de calidad de cuantizaciones en pipelines de investigacion: los ficheros `BENCHMARKS.md` y `accuracy-by-size.csv` permiten reproducir la evaluacion frente al modelo BF16.
- Integracion en agentes de codigo locales: la model card incluye una instruccion rapida para que un agente instale o ejecute el modelo en `mlx-lm`, lo que facilita tareas de configuracion automatizada.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de la cuantizacion frente a la referencia MLX BF16 (divergencia KL y coincidencia top-1 en WikiText-2, Chat y Held-out), no benchmarks de tareas como MMLU o HumanEval.

| Cuantizacion | Tamano | KL media | KL WikiText-2 | Top-1 WikiText-2 | KL Chat | Top-1 Chat | KL Held-out | Top-1 Held-out | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 4.918 GB | 0.002538 | 0.002460 | 97.44% | 0.002426 | 98.08% | 0.002728 | 97.18% | 6/7 |
| Xylolabs MLX 6-bit (esta ficha) | 3.886 GB | 0.004587 | 0.004603 | 96.39% | 0.004071 | 97.02% | 0.005087 | 95.94% | 7/7 |
| Xylolabs MLX 4-bit | 3.160 GB | 0.027182 | 0.026901 | 92.80% | 0.026750 | 93.04% | 0.027896 | 92.06% | 6/7 |
| Xylolabs MLX 3-bit | 2.542 GB | 0.176556 | 0.189982 | 80.97% | 0.166531 | 82.80% | 0.173156 | 79.23% | 7/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Memoria: el repositorio ocupa 3.886 GB en disco; la model card lo recomienda para equipos con 8 GB de memoria unificada (MacBook Air o Mac mini). No se especifica la VRAM o memoria de trabajo adicional para el contexto.
- GPU recomendadas: hardware Apple Silicon; la model card distingue MacBook Air / Mac mini (8 GB unificados, 6 bits) y MacBook Pro / Mac Studio (16 GB o mas, 8 bits). No se menciona soporte para GPUs NVIDIA en esta version.
- GPU de consumo: el formato MLX esta orientado a Apple Silicon, no a CUDA; no se documentan opciones para tarjetas graficas de consumo tipo RTX 4090.
- Despliegue: `mlx-lm` 0.32.2 mediante `mlx_lm.generate`; el autor enlaza tambien la guia de Model Zoo de Xylolabs.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tamano del repo | Cuantizacion | Licencia | Bibliotecas | Notas |
|---|---:|---|---|---|---|
| Xylolabs/gemma-4-E2B-MLX-6bit | 3.886 GB | 6 bits OBS/GPTQ, MLX | Apache 2.0 | mlx-lm | KL media 0.004587; answer check 7/7 |
| Xylolabs/gemma-4-E2B-MLX-8bit | 4.918 GB | 8 bits OBS/GPTQ, MLX | Apache 2.0 | mlx-lm | KL media 0.002538; recomendada para 16 GB o mas |
| Xylolabs/gemma-4-E2B-MLX-4bit | 3.160 GB | 4 bits OBS/GPTQ, MLX | Apache 2.0 | mlx-lm | KL media 0.027182; answer check 6/7 |
| Xylolabs/gemma-4-E2B-MLX-3bit | 2.542 GB | 3 bits OBS/GPTQ, MLX | Apache 2.0 | mlx-lm | KL media 0.176556; answer check 7/7 |

No se dispone de comparativas con modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 6 bits introduce perdida de fidelidad frente a BF16: divergencia KL media de 0.004587 y coincidencia top-1 del 96.39% en WikiText-2, con un minimo del 95.94% en Held-out.
- El repositorio es solo de texto; no incluye pesos de vision ni audio del modelo base.
- El formato MLX limita el despliegue a entornos Apple Silicon con `mlx-lm`; no es directamente compatible con vLLM, TGI, llama.cpp u Ollama en su formato actual.
- No se han publicado datos de sesgos, alucinacion, idiomas soportados ni longitud de contexto maximas para esta cuantizacion.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base es google/gemma-4-E2B y hay que revisar los terminos del modelo base y las modificaciones listadas en `NOTICE`.
- El recuento de parametros del repositorio figura como sin verificar; no debe usarse para inferir tamano de pesos ni VRAM.
- El modelo fue creado y actualizado en 2026; conviene comprobar el estado de la libreria `mlx-lm` y la compatibilidad con la version indicada (0.32.2).

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E2B-MLX-6bit
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- Benchmark de la cuantizacion (MLX 8-bit): https://huggingface.co/Xylolabs/gemma-4-E2B-MLX-8bit
- Benchmark de la cuantizacion (MLX 4-bit): https://huggingface.co/Xylolabs/gemma-4-E2B-MLX-4bit
- Benchmark de la cuantizacion (MLX 3-bit): https://huggingface.co/Xylolabs/gemma-4-E2B-MLX-3bit
- Guia de Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-e2b-mlx-6bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
