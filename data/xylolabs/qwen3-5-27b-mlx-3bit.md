# Xylolabs/Qwen3.5-27B-MLX-3bit

## Resumen

Xylolabs/Qwen3.5-27B-MLX-3bit es una version cuantizada a 3 bits en formato MLX del modelo Qwen/Qwen3.5-27B, publicada por Xylolabs con licencia Apache 2.0. Su objetivo es permitir la ejecucion del modelo base de 27B de parametros en entornos con memoria limitada dentro del ecosistema Apple Silicon, reduciendo el peso de los pesos a 11,99 GB gracias a una cuantizacion mixta (3, 4 y 8 bits segun el grupo de capas) realizada con el metodo OBS.

El modelo base Qwen3.5-27B emplea una arquitectura hibrida que combina Gated DeltaNet (atencion lineal) con atencion gated y capas FFN, repartida en 64 capas con una dimension oculta de 5120. Segun la model card del autor original, Qwen3.5 integra un entrenamiento multimodal temprano, escalado de refuerzo con entornos multiagente y soporte para 201 idiomas y dialectos.

La relevancia de esta publicacion radica en que ofrece una alternativa de bajo consumo de memoria (menos de 4,5 bits por peso) para `mlx-lm` y `oMLX`, con mediciones de degradacion de fidelidad frente a BF16 y con soporte para decodificacion especulativa MTP mediante un drafter anadido en la revision del 20 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido causal con Gated DeltaNet (atencion lineal) y atencion gated, mas FFN; modelo base con vision encoder |
| Parametros totales | 27B (modelo base Qwen3.5-27B) |
| Parametros activos | no disponible (la model card del modelo base no desglosa parametros activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 3-bit mixta: 3-bit afine (group_size 64 y 128), 4-bit afine (group_size 128) y 8-bit afine (group_size 64); pesos de norma en BF16/FP32 |
| Idiomas soportados | no disponible en esta ficha; el modelo base declara 201 idiomas y dialectos |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); incluye `model-mtp.safetensors` (500 MB, 29 tensores) para decodificacion especulativa |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-27B tiene 64 capas con layout `16 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN))`, dimension oculta de 5120 y embedding de tokens de 248320 (padded). Las capas Gated DeltaNet usan 48 cabezas lineales para V y 16 para QK con dimension de cabeza 128; las capas de atencion gated usan 24 cabezas para Q, 4 para KV y dimension de cabeza 256. Segun la model card original, el entrenamiento incluye fusion temprana multimodal, RL escalado a entornos de millones de agentes y una infraestructura asincrona de RL; el modelo base se distribuye como modelo post-entrenado en formato Hugging Face Transformers.

La cuantizacion de Xylolabs se aplico con el metodo OBS y un mapa de precision por capas: embeddings y `lm_head` (no atados) en 4-bit afine con group_size 128; `linear_attn.in_proj_a` y `in_proj_b` en 8-bit afine con group_size 64; el resto de proyecciones de atencion y `linear_attn` en 3-bit afine con group_size 64; y las proyecciones MLP (`gate`, `up`, `down`) en 3-bit afine con group_size 128. Los pesos de normalizacion y los parametros `A_log`, `dt_bias` y `conv1d` de Gated DeltaNet se conservan en BF16/FP32. La model card no detalla el numero de tokens de entrenamiento ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y conversacion multi-turno en el modelo base; el pipeline declarado es text-generation.
- Razonamiento, codigo, matematicas y comprension visual en el modelo base Qwen3.5-27B, segun la model card original.
- Soporte multimodal de vision en el modelo base (vision encoder con fusion temprana); no se confirma que la cuantizacion MLX 3-bit incluya el encoder visual.
- Atencion lineal mediante Gated DeltaNet, pensada para alta tasa de procesamiento y baja latencia.
- Soporte de decodificacion especulativa MTP en `oMLX >= 0.8.6rc1` con `mtp_enabled = true`, usando el drafter `model-mtp.safetensors`.
- Compatibilidad con `mlx-lm` para ejecucion local en Apple Silicon.
- Soporte multilingue amplio declarado en el modelo base (201 idiomas y dialectos).
- Etiquetas `think` mencionadas en el ecosistema Qwen3.5; no se detalla su comportamiento en esta cuantizacion.

## Casos de uso

- Ejecucion local en Mac con memoria unificada limitada: con 11,99 GB de pesos, el modelo puede cargarse en equipos Apple Silicon de 16 GB o 24 GB y usarse con `mlx_lm.generate` o `omlx serve` para tareas de generacion de texto sin depender de la nube.
- Asistentes de codigo en portatil: integracion en flujos de desarrollo local mediante `mlx-lm` para autocompletado, explicacion de codigo y generacion de pruebas, aprovechando las capacidades del modelo base en codigo con un consumo de memoria reducido.
- Prototipado de agentes con decodificacion especulativa: activando `mtp_enabled = true` en `oMLX`, se reduce la latencia en tareas de varios pasos, adecuado para prototipos de agentes antes de pasar a un despliegue mayor en GPU.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye mediciones de KL y acuerdo top-1 frente a BF16 en WikiText-2, chat y texto reservado, lo que permite decidir entre 3, 4, 6 y 8 bits segun la memoria disponible.
- Investigacion sobre degradacion por cuantizacion: sirve para estudiar el impacto de la cuantizacion mixta 3-bit en un modelo hibrido con atencion lineal, comparando las metricas publicadas (KL de 0,072723 en WikiText-2 y 88,45 % de acuerdo top-1) frente a versiones de mayor precision.
- Despliegue de bajo coste en entornos Apple Silicon para clasificacion, resumen y generacion de texto en lote, donde el modelo base de 27B ofrece mas capacidad que modelos mas pequenos pero la memoria impide cargar pesos en 4, 6 u 8 bits.

## Benchmarks y rendimiento

La model card del autor proporciona mediciones de fidelidad frente a BF16 realizadas en NVIDIA H200 con `mlx-lm`, comparando esta cuantizacion con otras versiones del mismo autor. No se incluyen benchmarks de tareas estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

| Cuantizacion | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Texto reservado KL | Texto reservado top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit | 11,990 | 0,072723 | 88,45 % | 0,059633 | 90,39 % | 0,089828 | 88,05 % | 7/7 |
| Xylolabs MLX 4-bit | 15,995 | 0,017967 | 93,84 % | 0,013345 | 95,18 % | 0,019931 | 94,05 % | 7/7 |
| Xylolabs MLX 6-bit | 22,998 | 0,003230 | 97,97 % | 0,001296 | 98,42 % | 0,001827 | 98,24 % | 7/7 |
| Xylolabs MLX 8-bit | 29,080 | 0,002319 | 98,41 % | 0,000775 | 98,69 % | 0,000902 | 98,64 % | 7/7 |

El resto de comparaciones y archivos esta referenciado en el archivo `BENCHMARKS.md` del repositorio.

## Requisitos de hardware

- VRAM/memoria unificada estimada para inferencia: al menos 12 GB solo para los pesos; con contexto y cache KV se recomienda disponer de 16 GB o mas de memoria unificada en Apple Silicon.
- GPU recomendadas: los pesos estan en formato MLX, por lo que el objetivo natural son chips Apple M-series; segun la model card las mediciones de fidelidad se realizaron en NVIDIA H200 con `mlx-lm`, pero el despliegue principal es en Apple Silicon.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con 16 GB o 24 GB de memoria unificada, al ser una cuantizacion de menos de 4,5 bits por peso; no es el formato adecuado para GPU NVIDIA convencionales sin conversion.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate`), `oMLX >= 0.8.6rc1` con `omlx serve` y descarga mediante `hf download`; el modelo base en formato Transformers es compatible con vLLM, SGLang y KTransformers, pero no esta cuantizacion MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada; se indica que `oMLX` puede activar MTP para decodificacion especulativa con un drafter de 500 MB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (fidelidad frente a BF16) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-27B-MLX-3bit | 27B | no disponible | KL 0,072723 en WikiText-2, top-1 88,45 % | Apache 2.0 | Hugging Face, 421 descargas, 0 likes |
| Xylolabs/Qwen3.5-27B-MLX-4bit | 27B | no disponible | KL 0,017967 en WikiText-2, top-1 93,84 % | Apache 2.0 | Hugging Face |
| Xylolabs/Qwen3.5-27B-MLX-8bit | 27B | no disponible | KL 0,002319 en WikiText-2, top-1 98,41 % | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-27B (BF16, base) | 27B | no disponible | referenca BF16 | Apache 2.0 (segun esta ficha) | Hugging Face, compatible con Transformers, vLLM, SGLang, KTransformers |

No se dispone de datos de benchmarks de tareas ni de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 3 bits introduce degradacion medible: un KL de 0,072723 en WikiText-2 y un acuerdo top-1 del 88,45 % frente a BF16, inferior al 94 % de la version 4-bit y al 98,4 % de la 8-bit.
- La model card advierte de que esta version es para uso con memoria limitada (menos de 4,5 bits por peso); para aplicaciones que requieran alta fidelidad se recomiendan las versiones 6 u 8 bits.
- No se detalla si la cuantizacion incluye el encoder visual del modelo base; las capacidades de vision del Qwen3.5-27B original no estan garantizadas en este repositorio.
- Los idiomas soportados no estan documentados en esta ficha; el modelo base declara 201 idiomas y dialectos, pero la degradacion por idioma en la cuantizacion 3-bit no se ha medido.
- La longitud de contexto no esta indicada en la informacion disponible, lo que dificulta planificar despliegues con ventanas largas.
- El formato MLX limita el despliegue a entornos Apple Silicon y herramientas compatibles (`mlx-lm`, `oMLX`); no es directamente utilizable en vLLM o TGI sin reconversion.
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones de sesgo ni de seguridad en la informacion proporcionada; la cuantizacion agresiva puede ampliar errores en tareas sensibles.
- Uso comercial permitido por la licencia Apache 2.0, pero conviene verificar los terminos del modelo base Qwen3.5-27B y las condiciones de la licencia del repositorio (`LICENSE`).
- El recuento de parametros de la ficha de Hugging Face no esta verificado; el tamano de 27B procede de la model card del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-27B-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Version 8-bit: https://huggingface.co/Xylolabs/Qwen3.5-27B-MLX-8bit
- Version 6-bit: https://huggingface.co/Xylolabs/Qwen3.5-27B-MLX-6bit
- Version 4-bit: https://huggingface.co/Xylolabs/Qwen3.5-27B-MLX-4bit
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Chat de Qwen: https://chat.qwen.ai
- Repositorio de herramientas de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Archivo de benchmarks: https://huggingface.co/Xylolabs/Qwen3.5-27B-MLX-3bit/blob/main/BENCHMARKS.md
