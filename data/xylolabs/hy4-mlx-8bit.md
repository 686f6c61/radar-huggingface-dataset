# Xylolabs/Hy4-MLX-8bit

## Resumen

Hy4-MLX-8bit es una cuantizacion en 8 bits del modelo Tencent Hy4 (770B parametros totales, 49B activos), convertida al formato MLX para su ejecucion con la libreria `mlx-lm` en hardware Apple Silicon. El trabajo lo firma Xylolabs, que parte de los pesos originales de `tencent/Hy4` y los transforma en una distribucion apta para inferencia local en Mac mediante cuantizacion de 8 bits con safetensors como formato de pesos.

El modelo base es un transformer de tipo Mixture of Experts (MoE) con capacidad multimodal image-text-to-text, orientado a generacion de texto conversacional en ingles y chino. La relevancia de esta ficha radica en que permite ejecutar un modelo de escala 770B con solo 49B parametros activos por token en equipos Apple, algo impracticable con los pesos BF16 originales, a costa de un repositorio de 828,7 GB.

La distribucion incluye, ademas de los pesos cuantizados, una torre de vision y un drafter DFly2 en archivos separados para decodificacion especulativa, lo que permite acelerar la generacion en `mlx-lm` sin modificar el modelo principal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), multimodal image-text-to-text |
| Parametros totales | 770B |
| Parametros activos | 49B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (MLX); existe variante 4 bits del mismo autor |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Tencent Hy License, Version 1.0 (`tencent-hy-license`) |
| Formato de pesos | safetensors (formato MLX), con torre de vision y drafter DFly2 en archivos separados |
| Tamano del repositorio | 828,7 GB |
| Libreria de inferencia | mlx-lm (version 0.32.2 en el ejemplo de uso) |
| Pipeline | image-text-to-text |
| Modelo base | tencent/Hy4 |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture of Experts con 770B parametros totales y 49B activos por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso del mismo tamano. La distribucion es multimodal: el pipeline declarado es image-text-to-text y el repositorio separa la torre de vision en archivos independientes, de modo que el nucleo de texto puede cargarse sin ella.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El autor tampoco documenta innovaciones de atencion o decodificacion mas alla de la decodificacion especulativa, que se implementa mediante un drafter DFly2 (`dfly_v4`) y un modulo `speculative_v4` con estadisticas (`SpecStats`) para medir la aceptacion de tokens. La cuantizacion a 8 bits se realizo con la herramienta de Xylolabs y se evalua frente a los pesos BF16 originales con metricas de divergencia KL y acuerdo top-1.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento y respuesta a preguntas de proposito general, segun el pipeline image-text-to-text.
- Procesamiento de imagenes y texto combinados mediante la torre de vision incluida en archivos separados.
- Decodificacion especulativa con el drafter DFly2 para acelerar la generacion.
- Ejecucion local en Apple Silicon a traves de `mlx-lm` (`generate`, `chat` y `server`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito (thinking mode): no disponible en la informacion proporcionada.
- Capacidades de audio: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el modelo se carga con `mlx_lm.generate` o `mlx_lm.chat` usando `--trust-remote-code`, lo que permite ejecutar un MoE de 770B con 49B activos sin GPU dedicada, siempre que el equipo disponga de memoria unificada suficiente para los 828,7 GB del repositorio.
- Servidor de chat interno: `mlx_lm.server` expone el modelo como endpoint HTTP, adecuado para prototipos de asistente conversacional en ingles y chino dentro de una red local.
- Aceleracion de generacion con decodificacion especulativa: el drafter DFly2 y el modulo `speculative_v4` permiten reducir la latencia en tareas de generacion larga, con `SpecStats` para monitorizar la tasa de aceptacion.
- Analisis de imagenes con descripcion textual: la torre de vision separada permite tareas image-text-to-text, como describir capturas o extraer informacion de documentos escaneados, en un flujo local.
- Evaluacion comparativa de cuantizaciones: las metricas de divergencia KL y acuerdo top-1 frente a BF16 (WikiText-2, Chat y held-out) sirven para decidir entre la variante 8 bits y la 4 bits segun el presupuesto de memoria.
- Experimentacion en investigacion de MoE: al estar los pesos en safetensors MLX y el codigo en `hy_v4.py`, es util para estudiar el comportamiento de un MoE de gran escala con activacion dispersa en hardware Apple.
- Integracion en pipelines de generacion de texto multilingue ingles-chino: el soporte declarado de ambos idiomas lo hace apto para traduccion y resumen en entornos con esos dos idiomas.

## Benchmarks y rendimiento

Metricas de fidelidad frente a BF16 publicadas por el autor:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 828,681 GB | 0,038634 | 94,118% | 0,119845 | 93,565% | 0,016506 | 96,088% |
| Xylolabs MLX 4-bit | 456,629788217 GB | 0,1425278112316929 | 88,54901960784314% | 0,19301077975582598 | 90,1256913021619% | 0,06618458081589519 | 92,36274509803921% |

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las cifras anteriores miden la degradacion de la cuantizacion respecto a BF16, no la calidad absoluta del modelo.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 828,7 GB, por lo que la inferencia requiere memoria unificada o VRAM del orden de esa cifra; no se ha publicado una estimacion oficial de memoria en ejecucion.
- GPU recomendadas: el formato es MLX, orientado a Apple Silicon (chips M-series); no se documenta soporte para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no en GPUs consumer convencionales por el tamano del repositorio; en Apple Silicon solo en configuraciones de memoria unificada muy alta.
- Opciones de despliegue: `mlx-lm` 0.32.2 con `--trust-remote-code` (`mlx_lm.generate`, `mlx_lm.chat`, `mlx_lm.server`); no se documenta vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la decodificacion especulativa con DFly2 esta pensada para mejorarlos, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Hy4-MLX-8bit | 770B totales / 49B activos | no disponible | MLX safetensors, 8 bits | Tencent Hy License 1.0 | Repo de 828,7 GB; incluye torre de vision y drafter DFly2 |
| Xylolabs/Hy4-MLX-4bit | 770B totales / 49B activos | no disponible | MLX safetensors, 4 bits | Tencent Hy License 1.0 | Repo de 456,6 GB; mayor divergencia KL (0,1425 en WikiText-2) |
| tencent/Hy4 | 770B totales / 49B activos | no disponible | no disponible | Tencent Hy License 1.0 | Modelo base en BF16; referencia de fidelidad para las cuantizaciones |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles y chino; no se declara castellano ni otros idiomas.
- La licencia Tencent Hy License, Version 1.0 es de tipo "other": deben revisarse sus terminos antes de cualquier uso comercial.
- El repositorio ocupa 828,7 GB, lo que restringe enormemente el hardware capaz de cargarlo.
- La cuantizacion introduce degradacion medible: KL de 0,119845 y acuerdo top-1 del 93,565% en el conjunto Chat frente a BF16.
- No se publican datos de sesgos, tasa de alucinacion ni longitud de contexto, por lo que no pueden evaluarse riesgos especificos en produccion.
- El codigo `hy_v4.py` incorpora codigo de Transformers y mlx-lm bajo sus propias licencias (`LICENSE.transformers`, `NOTICE`), que deben respetarse.
- La ejecucion requiere `--trust-remote-code`, lo que implica ejecutar codigo del repositorio y supone un riesgo de seguridad a valorar.
- No hay soporte documentado de tool calling, agentes ni modo de razonamiento explicito.
- El recuento de parametros no esta verificado por la plataforma y no debe usarse para inferir tamano de pesos o VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Hy4-MLX-8bit
- Modelo base: https://huggingface.co/tencent/Hy4
- Variante 4 bits: https://huggingface.co/Xylolabs/Hy4-MLX-4bit
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/hy4-mlx-8bit/
- mlx-lm: https://github.com/ml-explore/mlx-lm
- MLX: https://github.com/ml-explore/mlx
- Repositorio de herramientas de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: https://huggingface.co/Xylolabs/Hy4-MLX-8bit/blob/main/BENCHMARKS.md
