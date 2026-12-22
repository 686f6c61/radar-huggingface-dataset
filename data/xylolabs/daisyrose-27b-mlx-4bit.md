# Xylolabs/DaisyRose-27B-MLX-4bit

## Resumen

DaisyRose-27B-MLX-4bit es una cuantizacion en 4 bits para la libreria MLX (Apple Silicon) del modelo RadixArk/DaisyRose-27B, publicada por Xylolabs. El repositorio contiene unicamente los pesos convertidos y cuantizados, no un entrenamiento propio: el modelo base es el que aporta las capacidades, y esta version se limita a reducir el espacio de almacenamiento a 16,0 GB para ejecucion local en hardware Apple.

El pipeline declarado es image-text-to-text y la arquitectura de referencia es qwen3_5, segun las etiquetas del repositorio, aunque la model card aclara que se trata de pesos "text-only" para `mlx-lm`. La licencia es Apache 2.0 y el modelo esta pensado para ejecutarse con `mlx-lm` (version 0.32.2 en los ejemplos) y con `oMLX >= 0.8.6rc1` para decodificacion especulativa MTP.

Su relevancia practica es la de una distribucion optimizada: permite cargar un modelo de 27B en 16 GB de memoria unificada con una perdida de fidelidad medida y publicada frente a BF16 (KL de 0,019 en WikiText-2 y 93,52 % de acuerdo top-1), lo que lo hace candidato para estaciones de trabajo Mac con memoria unificada de 24-32 GB o superiores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (segun etiquetas del repositorio); pesos text-only para `mlx-lm` |
| Parametros totales | 27B (denominacion del modelo; recuento no verificado en el repositorio) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX); existe variante 8-bit del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX), repositorio de 16,0 GB |

## Arquitectura y entrenamiento

El repositorio no documenta el entrenamiento del modelo base ni detalles de su arquitectura interna mas alla de la etiqueta `qwen3_5`. Lo que si documenta es el proceso de conversion: pesos de RadixArk/DaisyRose-27B convertidos a MLX y cuantizados a 4 bits, con un aviso legal (`NOTICE`) que indica que Xylolabs realizo la conversion y la cuantizacion.

La innovacion tecnica destacable de esta ficha es la decodificacion especulativa MTP (multi-token prediction) soportada en `oMLX >= 0.8.6rc1` activando `mtp_enabled = true` en la configuracion del modelo. El autor publica ademas una evaluacion de fidelidad de la cuantizacion frente a BF16 mediante divergencia KL media y acuerdo top-1 sobre WikiText-2, un conjunto de chat y texto reservado, y un changelog que registra una mejora sustancial: el 2026-12-02 se reemplazaron los pesos de 4 bits y la KL en WikiText-2 bajo de 0,0440 a 0,0191.

## Capacidades

- Generacion de texto conversacional, segun la etiqueta `conversational` y el pipeline declarado.
- El pipeline del repositorio es image-text-to-text, pero la model card especifica que estos pesos son text-only para `mlx-lm`; no hay confirmacion de soporte de vision en esta conversion.
- Decodificacion especulativa MTP en `oMLX >= 0.8.6rc1`.
- Ejecucion local en Apple Silicon mediante `mlx-lm` (`mlx_lm.generate`, `mlx_lm.chat`).
- Tool calling, agentes, razonamiento multi-paso, matemeticas, codigo y capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en Mac: el modelo se carga con `mlx_lm.chat` sobre memoria unificada y atiende conversaciones multi-turno sin salida a red, lo que resulta adecuado para entornos con requisitos de privacidad.
- Prototipado de aplicaciones de chat en Apple Silicon: `mlx_lm.generate` permite integrar el modelo en scripts y notebooks con una dependencia unica (`mlx-lm==0.32.2`), sin necesidad de CUDA.
- Evaluacion de tecnicas de cuantizacion: el repositorio publica KL y acuerdo top-1 frente a BF16, por lo que sirve como referencia reproducible para comparar 4-bit frente a 8-bit en tareas de texto.
- Despliegue con servidor local: `omlx serve --model-dir ./models` expone el modelo como servicio y permite activar MTP para reducir la latencia de generacion.
- Generacion de texto por lotes en estaciones de trabajo con memoria unificada limitada: los 16,0 GB del repositorio permiten cargar el modelo en equipos donde una version de 8 bits (29,08 GB) no cabria.
- Base para ajuste fino o experimentacion en MLX: al estar en safetensors y con licencia Apache 2.0, los pesos pueden reutilizarse en flujos de trabajo sobre el ecosistema MLX.

## Benchmarks y rendimiento

El autor publica unicamente metricas de fidelidad de cuantizacion frente a BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 16,00 GB | 0,019141 | 93,52 % | 0,030330 | 94,82 % | 0,037781 | 93,60 % |
| Xylolabs MLX 8-bit | 29,080144 GB | 0,001034 | 97,887 % | 0,002293 | 98,623 % | 0,001117 | 98,539 % |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 16,0 GB en disco; la carga en memoria requiere al menos esa cantidad mas el overhead de contexto y el runtime de MLX, por lo que se recomienda un minimo de 24 GB de memoria unificada.
- GPU recomendadas: Apple Silicon con memoria unificada (series M con 24 GB o mas). No aplica a GPU NVIDIA/AMD, ya que el formato es MLX.
- Cabe en GPU de consumo: si, en equipos Mac con memoria unificada suficiente; no en GPUs de consumo con 16 GB o menos de VRAM dedicada, porque MLX no las soporta.
- Opciones de despliegue: `mlx-lm` (0.32.2 en los ejemplos), `oMLX >= 0.8.6rc1` con `omlx serve` y `mtp_enabled = true` para decodificacion especulativa.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Xylolabs/DaisyRose-27B-MLX-4bit | 27B (no verificado) | no disponible | 4-bit MLX | 16,00 GB | Apache 2.0 | Hugging Face, 325 descargas |
| Xylolabs/DaisyRose-27B-MLX-8bit | 27B (no verificado) | no disponible | 8-bit MLX | 29,08 GB | Apache 2.0 | Hugging Face |
| RadixArk/DaisyRose-27B | 27B (no verificado) | no disponible | BF16 (modelo base) | no disponible | Apache 2.0 (heredada) | Hugging Face |

La comparativa se limita a las tres variantes del mismo modelo base; no hay datos suficientes para comparar con modelos de otros autores.

## Limitaciones y advertencias

- La cuantizacion a 4 bits introduce una perdida medible: KL de 0,0191 en WikiText-2 y 93,52 % de acuerdo top-1 frente a BF16, frente a 0,0010 y 97,887 % de la version 8-bit. Para tareas sensibles a la fidelidad, la variante 8-bit es preferible.
- El pipeline declarado es image-text-to-text, pero la model card indica que los pesos son text-only; no debe asumirse soporte de vision en esta conversion.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni longitud de contexto del modelo base.
- El recuento de parametros no esta verificado en el repositorio y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- La licencia Apache 2.0 permite uso comercial, pero el aviso `NOTICE` debe respetarse al redistribuir los pesos convertidos.
- Dependencia de Apple Silicon: no es ejecutable en CUDA sin una conversion adicional a otro formato.
- El repositorio tiene 325 descargas y 0 likes, por lo que la validacion comunitaria es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/DaisyRose-27B-MLX-4bit
- Modelo base: https://huggingface.co/RadixArk/DaisyRose-27B
- Variante 8-bit: https://huggingface.co/Xylolabs/DaisyRose-27B-MLX-8bit
- Guia de ejecucion: https://modelzoo.xylolabs.com/m/daisyrose-27b-mlx-4bit/
- Libreria MLX-LM: https://github.com/ml-explore/mlx-lm
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
