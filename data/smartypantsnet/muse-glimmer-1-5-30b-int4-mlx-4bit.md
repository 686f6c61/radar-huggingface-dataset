# smartypantsnet/Muse-Glimmer-1.5-30B-INT4-MLX-4bit

## Resumen

Muse-Glimmer-1.5-30B-INT4-MLX-4bit es una conversión no oficial del modelo Muse Glimmer 1.5 de 30B de Meta, publicada por smartypantsnet (SomeNodes) para su uso en Apple Silicon con el framework MLX. No se trata de una nueva cuantización: Meta ya publica los pesos en 4 bits entrenados de forma nativa para esa precisión, y este repositorio reempaqueta esos mismos códigos cuantizados en el formato que MLX espera (`weight`, `scales` y `biases`), ajustando además la normalización a float16 para evitar el fallback a 32 bits que ralentizaba la inferencia.

La conversión es solo de texto: la torre de visión del modelo original se ha eliminado, por lo que esta copia no procesa imágenes ni vídeo. El repositorio ocupa 15,7 GB y se distribuye bajo licencia Apache-2.0, la misma que el modelo base de Meta, e incluye su `USAGE_POLICY.md`. Está pensado para ejecutarse con mlx-lm 0.32.2 o superior en equipos Mac.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer para generacion de texto (familia `muse_glimmer` de mlx-lm); detalles internos no disponibles |
| Parametros totales | 30B segun el nombre del modelo (no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits nativo (pesos entrenados para 4 bits por Meta); reempaquetado para MLX |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (con `USAGE_POLICY.md` de Meta aplicable) |
| Formato de pesos | safetensors (layout MLX, libreria `mlx`) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base (tipo exacto de transformer, atencion, datos de entrenamiento, numero de tokens ni si hubo RLHF o DPO). Lo que si se sabe es que Meta publica Muse Glimmer 1.5 30B con pesos cuantizados a 4 bits entrenados de forma nativa para esa precision, lo que reduce la perdida de calidad frente a una cuantizacion post-entrenamiento.

La innovacion de este repositorio es puramente de empaquetado para MLX: los codigos empaquetados de cada capa cuantizada se almacenan como `weight` de MLX sin modificar los bytes, mientras que `scales` y `biases` se derivan de la escala y el offset de Meta (`bias = offset * scale`), replicando la escala de Meta (una por cada 256 columnas) en grupos de 64 columnas para MLX. Ademas, las normalizaciones se guardan en float16 en lugar de bfloat16, lo que permite que MLX compute en 16 bits y evita una caida de rendimiento de aproximadamente un tercio. Los nombres de tensor siguen el esquema `language_model.model.*` de mlx-lm.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento con control de esfuerzo: la plantilla de chat acepta el parametro `reasoning_effort` con valores `low`, `medium`, `high` y `xhigh`.
- Capacidades de codigo, matematicas o tool calling: no disponibles en la informacion proporcionada.
- Capacidades de vision: no disponibles en esta copia (la torre de vision fue eliminada).
- Capacidades multilingues: no disponibles.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede ejecutarse en Apple Silicon mediante mlx-lm con un prompt de chat y el parametro `reasoning_effort` para ajustar la profundidad de razonamiento segun la tarea, sin depender de la nube.
- Prototipado rapido de aplicaciones de texto en macOS: al estar en formato MLX y ocupar 15,7 GB, permite integrar generacion de texto en herramientas de desarrollo para Mac con una sola llamada a `mlx_lm.generate`.
- Evaluacion de modelos de 30B cuantizados en 4 bits: util para investigadores que quieran medir el impacto de la cuantizacion nativa a 4 bits frente a variantes de mayor precision en tareas de generacion.
- Procesamiento por lotes de texto en local: para tareas de resumen, clasificacion o generacion de contenido donde no se requiere vision y se prefiere mantener los datos en el dispositivo.
- Razonamiento con presupuesto de computo ajustable: el parametro `reasoning_effort` permite usar el modo `low` para respuestas rapidas y `high` o `xhigh` para problemas que requieren mas pasos de razonamiento.
- Base para despliegues experimentales en MLX: al seguir la nomenclatura de mlx-lm, sirve como punto de partida para integrar el modelo en pipelines de investigacion sobre Apple Silicon.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona que el uso de float16 en las normalizaciones evita el fallback a 32 bits de MLX, con una mejora de velocidad de aproximadamente un tercio respecto a bfloat16.

## Requisitos de hardware

- VRAM/unified memory estimada: el repositorio ocupa 15,7 GB en disco; en Apple Silicon la memoria unificada debe acomodar al menos ese tamano mas el overhead de inferencia (no se proporciona cifra exacta).
- GPU recomendadas: equipos Apple Silicon (Mac con memoria unificada suficiente para ~16 GB o mas); no se mencionan GPU NVIDIA.
- Cabe en GPU consumer: si, en Mac con al menos 16-24 GB de memoria unificada (estimacion no confirmada en la informacion).
- Opciones de despliegue: mlx-lm 0.32.2 o superior (comando `mlx_lm.generate`). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles; la model card solo indica una mejora relativa de ~1/3 al usar float16 en lugar de bfloat16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-INT4-MLX-4bit (este) | 30B (no verificado) | no disponible | 4 bits nativo, repack MLX | Apache-2.0 | Hugging Face, solo texto |
| meta-models/Muse-Glimmer-1.5-30B-INT4 (base) | 30B (no verificado) | no disponible | 4 bits nativo | Apache-2.0 | Hugging Face, incluye vision |
| Otros modelos de 30B en 4 bits | no disponible | no disponible | no disponible | no disponible | no disponible |

El unico comparable directo identificado es el modelo base de Meta, del que este repositorio difiere en el layout de pesos (MLX frente al original), la precision de las normalizaciones (float16 frente a bfloat16) y la ausencia de la torre de vision.

## Limitaciones y advertencias

- Solo texto: la torre de vision fue eliminada, por lo que no procesa imagenes ni video.
- Conversion no oficial: SomeNodes reempaqueta los pesos de Meta; no es una cuantizacion nueva ni un modelo entrenado por el autor del repositorio.
- Licencia: Apache-2.0, pero la `USAGE_POLICY.md` de Meta se incluye y aplica, por lo que conviene revisarla antes de uso comercial.
- Compatibilidad: requiere mlx-lm 0.32.2 o superior y esta orientado exclusivamente a MLX (Apple Silicon); no es directamente usable en otros runtimes.
- Idiomas soportados, contexto y sesgos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no se documenta en la model card; debe asumirse el riesgo habitual de los modelos generativos de 30B en tareas abiertas.
- El recuento de parametros (30B) proviene del nombre del modelo y no esta verificado.

## Enlaces

- Hugging Face: https://huggingface.co/smartypantsnet/Muse-Glimmer-1.5-30B-INT4-MLX-4bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4 (commit `a40eef960bfbb0afd41ced4ba1fc168f46d968bf`)
- SomeNodes: https://somenodes.com
- Script de conversion: `scripts/model-factory/glimmer_int4_repack.py` en el codigo de SomeNodes (no se proporciona URL directa)
- Digest de los pesos (sha256): `7bc2fef7b76ae2110b02b55dd6440d0b174bac51144a28e9c8acb0fd3fba0fdc`
