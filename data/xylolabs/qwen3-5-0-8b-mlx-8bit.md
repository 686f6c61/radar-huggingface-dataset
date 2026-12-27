# Xylolabs/Qwen3.5-0.8B-MLX-8bit

## Resumen

Qwen3.5-0.8B-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo multimodal Qwen/Qwen3.5-0.8B, publicada por Xylolabs. El objetivo es ofrecer una version del modelo base ejecutable de forma nativa en hardware Apple Silicon mediante MLX y `mlx-lm`, manteniendo una fidelidad muy alta respecto a la referencia BF16 mientras reduce el tamano de pesos hasta aproximadamente 1 GB.

La cuantizacion aplica una combinacion de OBS/GPTQ al modelo de lenguaje y conserva la torre de vision en BF16 sin cuantizar, lo que preserva las capacidades image-text-to-text del modelo original. El repositorio incluye, ademas, un drafter MTP (multi-token prediction) de 8 bits de 24 MB para decodificacion especulativa en `oMLX >= 0.8.6rc1` cuando se activa `mtp_enabled = true`.

Es relevante para desarrolladores que quieran ejecutar un modelo multimodal conversacional de menos de 1.000 millones de parametros en Macs con memoria unificada, con licencia Apache 2.0 y sin depender de GPU NVIDIA. El modelo base esta mapeado a Qwen/Qwen3.5-0.8B (revision `2fc06364`), aunque la model card de este repositorio no documenta la arquitectura interna ni el contexto del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen/Qwen3.5-0.8B; la model card de este repo no detalla la arquitectura) |
| Parametros totales | no disponible (el ID indica 0.8B, dato no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (OBS/GPTQ) en MLX; torre de vision conservada en BF16; existe drafter MTP de 8-bit (24 MB) para decodificacion especulativa |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria `mlx`; incluye `model-mtp.safetensors` de 24 MB) |

Otros datos del repositorio: tamano del repo 1,0 GB; tamano de los pesos cuantizados 1,02 GB; creado el 2026-12-07; actualizado el 2026-12-26; 287 descargas; 0 likes; pipeline `image-text-to-text`; etiquetas `mlx`, `safetensors`, `qwen3_5`, `quantized`, `conversational`, `8-bit`.

## Arquitectura y entrenamiento

Este repositorio no entrena un modelo nuevo: es una cuantizacion del modelo multimodal Qwen/Qwen3.5-0.8B (revision `2fc06364`) realizada con OBS/GPTQ a 8 bits en MLX. El proceso cuantiza los pesos del modelo de lenguaje pero mantiene la torre de vision en BF16, de modo que la capacidad image-text-to-text del modelo original sigue operativa. La model card no detalla la arquitectura interna del modelo base (tipo de transformer, mecanismo de atencion, dataset o proceso de alineacion).

El repositorio anade un drafter MTP de 8 bits (`model-mtp.safetensors`, 24 MB) generado a partir de 29 tensores `language_model.mtp.*` de la revision `2fc06364`, destinado a decodificacion especulativa en `oMLX >= 0.8.6rc1`. La model card indica que la fidelidad frente a BF16 se ha medido con divergencia KL y acuerdo top-1 sobre WikiText-2, un conjunto de chat y un conjunto held-out, ademas de una comprobacion de respuestas de 7 items.

## Capacidades

- **Generacion de texto conversacional**: el pipeline declarado es `image-text-to-text` y las etiquetas incluyen `conversational`, por lo que el modelo admite conversacion multi-turno.
- **Vision**: al conservar la torre de vision en BF16, mantiene la entrada de imagen junto con texto.
- **Decodificacion especulativa**: soporte de MTP mediante el drafter de 8 bits, activable con `mtp_enabled = true` en `oMLX >= 0.8.6rc1`.
- **Ejecucion nativa en Apple Silicon**: integracion directa con `mlx-lm` (`mlx_lm.generate`) y con `omlx serve`.
- **Tool calling / function calling**: no disponible en la informacion proporcionada.
- **Agentes y razonamiento multi-paso**: no disponible en la informacion proporcionada.
- **Capacidades multilingues**: idiomas no disponibles; no se documentan.
- **Etiquetas think / modo de razonamiento**: no disponible en la informacion proporcionada.
- **Audio**: no disponible.

## Casos de uso

- **Asistente multimodal local en macOS**: ejecutar preguntas y respuestas sobre imagenes directamente en un Mac con memoria unificada usando `mlx-lm`, sin subir datos a la nube. El peso de 1,02 GB permite tener el modelo cargado en equipos de 8-16 GB de RAM.
- **Prototipado rapido de agentes con descripcion visual**: usar el modelo como componente de vision-lenguaje en pipelines de desarrollo donde se necesiten respuestas sobre capturas de pantalla o diagramas, aprovechando la torre de vision en BF16 para no degradar la calidad visual.
- **Generacion asistida por drafter MTP**: en `oMLX >= 0.8.6rc1`, activar `mtp_enabled = true` para reducir latencia en generaciones largas mediante decodificacion especulativa con el drafter de 24 MB.
- **Chat conversacional offline en portatiles Apple**: desplegar un asistente conversacional con un modelo Apache 2.0 de menos de 1 GB de pesos, util en entornos sin conectividad o con requisitos de privacidad estrictos.
- **Evaluacion y comparativa de cuantizaciones**: usar este repo como referencia de calidad (KL 0.001132 en WikiText-2, top-1 97,99%) junto con las variantes 4-bit y 6-bit de Xylolabs para elegir el compromiso tamano/calidad en produccion.
- **Integracion en aplicaciones Swift/MLX**: cargar los safetensors desde una app macOS con MLX para clasificar imagenes o describir contenido visual con un modelo compacto y sin dependencias de CUDA.
- **Docencia y experimentacion academica**: entorno de bajo coste para que estudiantes exploren modelos multimodales cuantizados y decodificacion especulativa en equipos de consumo.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de cuantizacion frente a la referencia BF16 del modelo base (no benchmarks de tareas como MMLU, HumanEval o GSM8K, que no estan disponibles):

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit (este repo) | 1.02 GB | 0.001132 | 97.99% | 0.001239 | 98.09% | 0.001217 | 97.89% | 6/7 |
| Xylolabs MLX 6-bit | 0.84 GB | 0.004391 | 96.00% | 0.005776 | 95.62% | 0.005256 | 95.62% | 6/7 |
| Xylolabs MLX 4-bit | 0.65 GB | 0.063234 | 84.86% | 0.082466 | 84.34% | 0.076741 | 84.17% | 6/7 |

La model card indica que existen mas archivos y comparaciones en `BENCHMARKS.md` y dos graficas publicadas (KL media frente a tamano y acuerdo top-1 frente a tamano). No se han publicado resultados de benchmarks de tareas cognitivas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- **Dependencia de plataforma**: formato MLX, por lo que la inferencia nativa requiere Apple Silicon (no soporta GPU NVIDIA ni AMD directamente).
- **VRAM / memoria unificada**: pesos de 1,02 GB en 8-bit; con overhead de ejecucion y KV cache, la model card no indica cifras oficiales. Las variantes alternativas permiten reducir a 0,84 GB (6-bit) y 0,65 GB (4-bit). El dato de VRAM no esta especificado y no debe inferirse del recuento de parametros sin verificar.
- **GPU recomendadas**: no disponibles en la model card; al ser MLX, aplica a chips Apple (M1, M2, M3, M4 y variantes Pro/Max/Ultra). No hay recomendaciones de A100 ni H100 para este formato.
- **Consumer GPU**: si cabe en equipos Mac con memoria unificada de 8 GB o superior en la practica habitual para modelos de este tamano, aunque no es un dato publicado en la model card.
- **Despliegue**: `mlx-lm` (`mlx_lm.generate`) y `oMLX` (`omlx serve --model-dir ./models`), con descarga previa via `hf download`. No se documentan soporte para vLLM, llama.cpp, Ollama ni TGI (son formatos incompatibles con safetensors MLX).
- **Latencia y throughput**: no disponibles. La model card menciona decodificacion especulativa MTP para reducir latencia en `oMLX`, pero sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Cuantizacion | Tamano | Calidad vs BF16 (WikiText-2 KL / top-1) | Pipeline | Licencia | Formato |
|---|---|---|---:|---|---|---|
| Xylolabs/Qwen3.5-0.8B-MLX-8bit | 8-bit | 1.02 GB | 0.001132 / 97.99% | image-text-to-text | apache-2.0 | MLX safetensors |
| Xylolabs/Qwen3.5-0.8B-MLX-6bit | 6-bit | 0.84 GB | 0.004391 / 96.00% | image-text-to-text | apache-2.0 | MLX safetensors |
| Xylolabs/Qwen3.5-0.8B-MLX-4bit | 4-bit | 0.65 GB | 0.063234 / 84.86% | image-text-to-text | apache-2.0 | MLX safetensors |
| Qwen/Qwen3.5-0.8B (base) | BF16 | no disponible | referencia | image-text-to-text | no disponible en esta ficha | safetensors |

Frente a las otras cuantizaciones de la misma familia, la 8-bit es la que ofrece mayor fidelidad (97,99% de acuerdo top-1 en WikiText-2) a cambio de 1,02 GB frente a 0,84 GB (6-bit) y 0,65 GB (4-bit). La caida de calidad del 4-bit es muy pronunciada (84,86% top-1, con KL 56 veces mayor que la 8-bit), por lo que la 6-bit o 8-bit son las opciones recomendadas si la fidelidad importa. No se dispone de comparativas con otras familias de modelos cuantizados en MLX en la informacion proporcionada.

## Limitaciones y advertencias

- **Tamano muy reducido**: el modelo base tiene escala 0.8B segun el ID, por lo que es esperable una capacidad de razonamiento y generacion limitada en comparacion con modelos de mayor tamano; no se documenta ninguna evaluacion de tareas que lo cuantifique.
- **Riesgo de alucinacion**: no evaluado en la model card; los modelos de esta escala y las cuantizaciones agresivas suelen aumentar el riesgo.
- **Idiomas**: no documentados en la model card, por lo que el soporte multilingue (incluido el castellano) no esta verificado.
- **Contexto**: no disponible; no se puede asumir un contexto concreto sin consultar la model card del modelo base.
- **Calidad visual**: la torre de vision se conserva en BF16, pero no se publica una evaluacion de calidad visual especifica.
- **Compatibilidad**: solo MLX; requiere Apple Silicon y las herramientas `mlx-lm` u `oMLX`. No es ejecutable en CUDA, vLLM, llama.cpp ni TGI sin conversion adicional.
- **Drafter MTP**: requiere `oMLX >= 0.8.6rc1` y la opcion `mtp_enabled = true`; es una version RC, por lo que su estabilidad en produccion no esta garantizada.
- **Licencia**: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen/Qwen3.5-0.8B y las condiciones de redistribucion aplicables.
- **Mantenimiento**: repositorio con 0 likes y 287 descargas, publicado por un tercero (Xylolabs) sobre un modelo de Qwen; la trazabilidad depende de la revision `2fc06364`.
- **Datos no verificados**: la model card advierte que el recuento de parametros no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/Xylolabs/Qwen3.5-0.8B-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Variante 6-bit: https://huggingface.co/Xylolabs/Qwen3.5-0.8B-MLX-6bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3.5-0.8B-MLX-4bit
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.5-0.8b-mlx-8bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks del repositorio: https://huggingface.co/Xylolabs/Qwen3.5-0.8B-MLX-8bit/blob/main/BENCHMARKS.md
- Grafica de KL media: https://huggingface.co/Xylolabs/Qwen3.5-0.8B-MLX-8bit/resolve/main/accuracy-mean-kl-dark.png
- Grafica de acuerdo top-1: https://huggingface.co/Xylolabs/Qwen3.5-0.8B-MLX-8bit/resolve/main/accuracy-top1-dark.png
