# Xylolabs/Qwen3.5-4B-Base-MLX-4bit

## Resumen

`Xylolabs/Qwen3.5-4B-Base-MLX-4bit` es una cuantizacion a 4 bits en formato MLX del modelo base `Qwen/Qwen3.5-4B-Base` de Qwen, publicada por Xylolabs el 1 de diciembre de 2026. El paquete ocupa 2,5 GB en el repositorio de Hugging Face y esta pensado para ejecutarse con `mlx-lm` y `oMLX` sobre Apple silicon, con una ventana de contexto declarada de 32K tokens en la tabla de recomendacion de hardware de la model card.

El modelo resuelve el problema de desplegar un modelo de 4.000 millones de parametros en memoria unificada de Apple silicon con una huella inferior a 3 GB y sin salir del ecosistema MLX. La model card reporta una divergencia KL de 0,029900 en WikiText-2 y un 90,35% de coincidencia top-1 frente a la referencia BF16, lo que permite evaluar de antemano el coste de la cuantizacion. Incluye ademas un drafter MTP de 140 MB para decodificacion especulativa en versiones de oMLX iguales o superiores a 0.8.6rc1.

Es relevante ahora porque el modelo base es un modelo de tipo base (no instruct), etiquetado como `image-text-to-text`, y esta cuantizacion habilita experimentacion local en portatiles y equipos de escritorio Mac con 16-32 GB de memoria unificada, un perfil donde las alternativas GGUF requieren recompilacion o herramientas distintas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de Qwen/Qwen3.5-4B-Base; no se detalla en la model card) |
| Parametros totales | no disponible (el nombre indica 4B, dato no verificado en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | 32K (segun la tabla de recomendacion de hardware de la model card) |
| Tipos de cuantizacion | 4 bits (MLX); existe una variante 8 bits del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors para MLX (`mlx`), mas `model-mtp.safetensors` de 140 MB para el drafter MTP |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base ni el proceso de entrenamiento. El identificador del pipeline es `image-text-to-text`, y la etiqueta de arquitectura de la familia es `qwen3_5`, pero no se aportan detalles sobre tipo de atencion, capas, dimensiones ni composicion del dataset. Tampoco se indica si hubo fases de RLHF, DPO u otro ajuste por preferencias; se trata, segun las etiquetas, de un `base-model`, es decir, weights preentrenados sin ajuste instructivo.

Lo unico documentado a nivel tecnico es el proceso de cuantizacion: pesos a 4 bits en el formato de MLX, con una comparativa de fidelidad frente a BF16 y frente a la propia variante de 8 bits del mismo autor (KL de 0,000775 en WikiText-2 y 97,77% de top-1). El changelog del 20 de diciembre de 2026 anade el drafter MTP de 8 bits con 29 tensores `language_model.mtp.*`, que habilita decodificacion especulativa (MTP) en oMLX >= 0.8.6rc1 mediante el flag `mtp_enabled = true`. No se documenta en la card el algoritmo exacto de cuantizacion empleado (por ejemplo, si es group-wise o con calibracion), aunque el repositorio del autor enlazado se denomina `tensix-bfp-gptq`.

## Capacidades

- Generacion de texto autoregresiva en modo base: no hay plantilla de chat ni ajuste instructivo documentado, por lo que el modelo completa secuencias mas que seguir instrucciones.
- Procesamiento de entradas de imagen y texto segun el pipeline declarado (`image-text-to-text`), aunque la model card solo muestra ejemplos de generacion de texto.
- Ventana de contexto de 32K tokens segun la tabla de hardware de la model card.
- Decodificacion especulativa mediante MTP (drafter `model-mtp.safetensors` de 140 MB) en oMLX >= 0.8.6rc1.
- Soporte de cuantizacion a 4 bits con fidelidad medida frente a BF16 (90,35% de coincidencia top-1 en WikiText-2).
- No se documentan capacidades de tool calling, function calling, agentes, modo thinking ni multilingueismo en la informacion disponible.

## Casos de uso

- Prototipado local en Mac con `mlx-lm`: ejecutar `mlx_lm.generate` para evaluar la calidad del modelo base antes de elegir una variante instruct o un modelo mayor, gracias a que el repo ocupa 2,5 GB y cabe en memoria unificada de 16 GB o mas.
- Completado de texto y evaluacion de perplejidad: usar el modelo como referencia de base para medir KL y top-1 frente a BF16 con flujos propios, replicando la tabla de accuracy de la model card.
- Servidor local con oMLX y MTP: desplegar `omlx serve --model-dir ./models` en un Mac con 32K de contexto y decodificacion especulativa activada para reducir la latencia por token en tareas de generacion larga.
- Ajuste fino ligero sobre Apple silicon: partir de pesos a 4 bits o cargar la version BF16 del base para LoRA/QLoRA local, dado que la licencia Apache-2.0 permite uso comercial y modificaciones.
- Investigacion de cuantizacion: comparar la fidelidad de 4 bits frente a 8 bits del mismo autor usando los CSV de accuracy publicados en el repo (`accuracy-by-size.csv`, `BENCHMARKS.md`).
- Pipeline de vision-lenguaje experimental: aprovechar la etiqueta `image-text-to-text` para tareas de descripcion o VQA en entornos sin GPU dedicada, verificando antes que la implementacion MLX soporta el componente de vision.
- Generacion de codigo o matematicas en modo base: el modelo no esta ajustado para instrucciones, por lo que estos usos requeriran prompting few-shot o un ajuste posterior.

## Benchmarks y rendimiento

Datos de fidelidad de cuantizacion frente a la referencia BF16 publicados en la model card:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 2,51 GB | 0,029900 | 90,35% | 0,033316 | 90,46% |
| Xylolabs MLX 8-bit | 4,61 GB | 0,000775 | 97,77% | 0,000784 | 98,19% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Memoria: el repositorio pesa 2,5 GB; la model card recomienda el archivo de 4 bits para Apple silicon con 128 GB, 256 GB y 512 GB de memoria unificada, aunque por tamano deberia caber en equipos con mucha menos memoria.
- GPU recomendadas: Apple silicon con memoria unificada (M-series). No se mencionan GPU NVIDIA ni AMD en la documentacion.
- Cabe en GPU de consumo: si, en Mac con memoria unificada; no se documenta soporte para RTX 4090 u otras GPU de consumo con CUDA.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate`) y `oMLX >= 0.8.6rc1` para decodificacion especulativa MTP. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al ser pesos en formato MLX.
- Latencia y throughput: no disponibles; la model card no publica cifras de tokens por segundo.
- Contexto en despliegue: 32K tokens segun la tabla de la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-4B-Base-MLX-4bit | no disponible (nombre indica 4B) | 32K | KL 0,0299 / top-1 90,35% (WikiText-2) | Apache-2.0 | Hugging Face, 317 descargas |
| Xylolabs/Qwen3.5-4B-Base-MLX-8bit | no disponible | no disponible | KL 0,000775 / top-1 97,77% (WikiText-2) | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-4B-Base (BF16) | no disponible | no disponible | referencia BF16 | Apache-2.0 | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo base: no sigue instrucciones de forma fiable sin few-shot o ajuste posterior.
- La cuantizacion a 4 bits degrada la fidelidad frente a BF16: KL de 0,0299 y 90,35% de top-1 en WikiText-2, frente a 0,000775 y 97,77% de la variante 8 bits.
- Riesgo de alucinacion propio de un modelo de lenguaje sin ajuste instructivo; no hay evaluaciones de factualidad publicadas.
- Idiomas soportados no documentados; no se puede asumir cobertura multilingue.
- La arquitectura y el proceso de entrenamiento no estan documentados en la model card; cualquier evaluacion de capacidades debe hacerse empiricamente.
- La etiqueta `image-text-to-text` sugiere soporte de vision, pero no se documenta ni el componente de vision ni ejemplos de uso multimodal en MLX.
- Requiere macOS con Apple silicon: los pesos MLX no son directamente utilizables en CUDA, vLLM ni llama.cpp.
- El alcance del recuento de parametros no esta verificado y no debe inferirse tamano de pesos ni VRAM a partir de el.
- El MTP especulativo solo funciona en oMLX >= 0.8.6rc1; en otras versiones la ruta de decodificacion sera estandar.
- Licencia Apache-2.0 permite uso comercial, pero existen cambios respecto al modelo base listados en `NOTICE` que conviene revisar.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-Base-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Variante 8 bits: https://huggingface.co/Xylolabs/Qwen3.5-4B-Base-MLX-8bit
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.5-4b-base-mlx-4bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio MLX: https://github.com/ml-explore/mlx
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
