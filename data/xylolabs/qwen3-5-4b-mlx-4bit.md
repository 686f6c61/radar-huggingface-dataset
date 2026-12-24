# Xylolabs/Qwen3.5-4B-MLX-4bit

## Resumen

Xylolabs/Qwen3.5-4B-MLX-4bit es una cuantizacion a 4 bits en formato MLX del modelo multimodal Qwen/Qwen3.5-4B, publicada por Xylolabs. El modelo base, desarrollado por el equipo Qwen de Alibaba, es un modelo de 4.000 millones de parametros con capacidad de entrada de imagen y texto (pipeline image-text-to-text) y conversacional. Esta version cuantizada ocupa 2,56 GB en disco y esta pensada para ejecutarse en Apple Silicon mediante la libreria MLX y `mlx-lm`, con un contexto declarado de 32K tokens en la tabla de recomendaciones de hardware.

La relevancia de esta ficha radica en que ofrece una alternativa de despliegue local y cuantizada de un modelo multimodal de 4B, manteniendo un 89,99% de acuerdo top-1 con la referencia BF16 en WikiText-2 y un 90,05% en el conjunto held-out, segun la propia model card. Incluye ademas un drafter MTP (multi-token prediction) en precision 8 bits de 140 MB para decodificacion especulativa en `oMLX >= 0.8.6rc1`, lo que permite acelerar la generacion en hardware Apple.

La licencia es Apache 2.0, heredada del modelo base, lo que habilita uso comercial y modificaciones siempre que se respeten las condiciones de la licencia y el archivo NOTICE con los cambios realizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal image-text-to-text, familia Qwen3.5) |
| Parametros totales | 4B (segun el nombre del modelo base; recuento no verificado por el autor) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | 32K (segun la tabla de recomendaciones de hardware de la model card) |
| Tipos de cuantizacion | 4 bits (esta version); el ecosistema Xylolabs ofrece tambien 3, 6 y 8 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX); incluye `model-mtp.safetensors` de 140 MB para MTP |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base ni los detalles de entrenamiento (numero de tokens, composicion del dataset, tecnicas de alineacion como RLHF o DPO). Lo que si se documenta es el proceso de cuantizacion: pesos convertidos a 4 bits en formato MLX, con mediciones de divergencia KL y acuerdo top-1 frente a una referencia BF16. El modelo base Qwen/Qwen3.5-4B pertenece a la familia Qwen3.5 y soporta entrada de imagen y texto, ademas de uso conversacional.

Un elemento tecnico destacable es la inclusion de un drafter MTP de 8 bits (`model-mtp.safetensors`, 140 MB, 29 tensores `language_model.mtp.*` procedentes del commit `851bf6e806`), anadido el 2026-12-20, que habilita decodificacion especulativa en `oMLX >= 0.8.6rc1` con `mtp_enabled = true`. El modelo piensa por defecto; se puede desactivar con `--chat-template-config '{"enable_thinking": false}'` en `mlx_lm.generate`.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Comprension de imagen y texto combinados (pipeline image-text-to-text), segun la etiqueta del repositorio.
- Modo de razonamiento activado por defecto (etiquetas think), desactivable en la configuracion de plantilla de chat.
- Decodificacion especulativa mediante drafter MTP en oMLX (requiere version >= 0.8.6rc1).
- Ejecucion local en Apple Silicon con MLX y `mlx-lm`.
- Soporte de cuantizacion adicional en 3, 6 y 8 bits dentro del mismo ecosistema.
- No se dispone de informacion sobre tool calling, function calling, agentes o capacidades de audio en la informacion proporcionada.

## Casos de uso

- Ejecucion local de un modelo multimodal en Mac: un desarrollador con un Mac de Apple Silicon puede lanzar `mlx_lm.generate` o `mlx_lm.chat` para tareas de descripcion de imagenes y dialogo sin salir del equipo, con un peso de 2,56 GB y contexto de 32K.
- Prototipado rapido de asistentes conversacionales en escritorio: el modo de razonamiento activable/desactivable permite alternar entre respuestas directas y respuestas con traza de razonamiento segun la tarea.
- Aplicaciones de imagen y texto en portatiles Apple: la combinacion de cuantizacion 4-bit y MLX reduce la huella de memoria, permitiendo inferencia en equipos con memoria unificada moderada.
- Evaluacion de cuantizacion: los datos de KL y top-1 de la model card permiten usar este repositorio como referencia para comparar tecnicas de cuantizacion (3, 4, 6 y 8 bits) frente a BF16.
- Aceleracion de inferencia con MTP: en versiones de oMLX que soporten drafter MTP, se puede activar decodificacion especulativa para reducir la latencia en generacion larga.
- Integracion en pipelines de investigacion de modelos pequenos: el tamano de 4B y la licencia Apache 2.0 facilitan el uso en experimentos academicos y prototipos con requisitos de reproducibilidad y trazabilidad (archivo NOTICE con cambios).

## Benchmarks y rendimiento

Datos de la model card (referencia BF16):

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit (este modelo) | 2,56 GB | 0,036317 | 89,99% | 0,041188 | 90,05% |
| Xylolabs MLX 8-bit | 4,61 GB | 0,001834 | 97,71% | 0,000964 | 98,19% |
| Xylolabs MLX 6-bit | 3,718 GB | 0,002671 | 97,22% | 0,002062 | 97,76% |
| Xylolabs MLX 3-bit | 2,389 GB | 0,095749 | 85,72% | 0,097673 | 85,25% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Memoria en disco: 2,6 GB para el repositorio (model card: 2,56 GB para los pesos 4-bit; 140 MB extra para el drafter MTP 8-bit).
- Hardware objetivo: Apple Silicon con memoria unificada. La model card recomienda este archivo para equipos con 128 GB, 256 GB y 512 GB de memoria unificada, con contexto de 32K.
- No consta soporte CUDA: el formato es MLX, exclusivo del ecosistema Apple.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate`, `mlx_lm.chat`) y `oMLX >= 0.8.6rc1` con `omlx serve --model-dir` para inferencia local y decodificacion especulativa MTP.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-4B-MLX-4bit | 4B | 32K | WikiText-2 top-1 89,99% (vs BF16) | Apache 2.0 | MLX (Hugging Face) |
| Xylolabs/Qwen3.5-4B-MLX-6bit | 4B | 32K | WikiText-2 top-1 97,22% | Apache 2.0 | MLX (Hugging Face) |
| Xylolabs/Qwen3.5-4B-MLX-8bit | 4B | 32K | WikiText-2 top-1 97,71% | Apache 2.0 | MLX (Hugging Face) |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | Referencia BF16 | Apache 2.0 | Hugging Face |

No se dispone de datos de modelos comparables de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion 4-bit reduce el acuerdo top-1 con la referencia BF16 hasta el 89,99% en WikiText-2 y el 90,05% en held-out; si la precision es critica, considerar la 6-bit (97,22-97,76%) o la 8-bit (97,71-98,19%).
- El recuento de parametros no esta verificado por el autor del repositorio; el tamano de pesos real no debe inferirse del nombre del modelo.
- No se documentan idiomas soportados; no hay garantia de rendimiento multilingue fuera de lo que herede el modelo base.
- No se documentan capacidades de tool calling, agentes o razonamiento multi-paso; si se necesitan, deben verificarse directamente sobre el modelo base Qwen/Qwen3.5-4B.
- Formato exclusivo MLX: no es desplegable directamente en entornos CUDA, vLLM, TGI ni llama.cpp sin otra conversion.
- El modo de razonamiento esta activo por defecto; en produccion conviene evaluar el coste de latencia y desactivarlo con la configuracion de plantilla de chat cuando no sea necesario.
- La decodificacion especulativa MTP solo esta disponible en oMLX >= 0.8.6rc1; en otras versiones el drafter no se aprovecha.
- Licencia Apache 2.0 con requisito de conservar el archivo NOTICE con los cambios realizados.
- No hay datos publicados de latencia, throughput ni de evaluaciones estandar (MMLU, HumanEval, GSM8K) que permitan estimar calidad en tareas especificas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Cuantizacion 8-bit: https://huggingface.co/Xylolabs/Qwen3.5-4B-MLX-8bit
- Cuantizacion 6-bit: https://huggingface.co/Xylolabs/Qwen3.5-4B-MLX-6bit
- Cuantizacion 3-bit: https://huggingface.co/Xylolabs/Qwen3.5-4B-MLX-3bit
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.5-4b-mlx-4bit/
- mlx-lm: https://github.com/ml-explore/mlx-lm
- MLX: https://github.com/ml-explore/mlx
- Repositorio auxiliar Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Archivos de benchmarks citados en la model card: `accuracy-by-size.csv`, `BENCHMARKS.md` (relativos al repositorio)
