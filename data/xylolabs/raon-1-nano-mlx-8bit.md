# Xylolabs/Raon-1-nano-MLX-8bit

## Resumen

Raon-1-nano-MLX-8bit es una conversion a 8 bits en formato MLX del modelo KRAFTON/Raon-1-nano, publicada por Xylolabs para su uso con la libreria `mlx-lm` en hardware Apple Silicon. El modelo original es un modelo de generacion de texto conversacional de KRAFTON, con soporte para coreano e ingles, y esta version cuantizada reduce el peso del repositorio a 3,4 GB conservando una fidelidad alta respecto al original en BF16.

La conversion elimina el bloque MTP (multi-token prediction) del modelo base y aplica cuantizacion de 8 bits a los pesos, manteniendo la licencia Apache 2.0. Segun las metricas publicadas por Xylolabs, el modelo 8-bit presenta una divergencia KL de 0,001343 en WikiText-2 y un 97,14 % de acuerdo top-1 frente al BF16, lo que lo situa como una opcion de despliegue local en Mac con perdida de precision muy contenida.

Es relevante ahora porque permite ejecutar un modelo conversacional bilingue coreano-ingles en equipos Apple sin GPU dedicada, con una degradacion medible y documentada frente a la version sin cuantizar, y con un flujo de uso sencillo via `mlx_lm`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformador (no se detalla en la informacion disponible); incluye bloque MTP en el original, eliminado en esta conversion |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (MLX); existe tambien una variante 4 bits de Xylolabs |
| Idiomas soportados | coreano (ko) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base KRAFTON/Raon-1-nano ni su proceso de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO). Lo unico documentado es que el modelo original incluye un bloque MTP, que Xylolabs elimina en la conversion a MLX para `mlx-lm`, y que la cuantizacion se aplica a 8 bits sobre los pesos.

La conversion preserva el codigo del modelo (`raon_mlx_model.py`) de KRAFTON y mantiene los avisos y textos de licencia en los ficheros `NOTICE` y `LICENSES/`. El modelo tiene un modo de razonamiento activado por defecto (etiquetas think), que puede desactivarse en la plantilla de chat con `enable_thinking: false`.

## Capacidades

- Generacion de texto conversacional en coreano e ingles.
- Modo de razonamiento (thinking) activado por defecto, desactivable mediante configuracion de la plantilla de chat.
- Ejecucion local en Apple Silicon mediante `mlx-lm` (comandos `mlx_lm.generate` y `mlx_lm.chat`).
- Soporte de plantilla de chat configurable.
- No se documentan capacidades de vision, audio, tool calling ni agentes en la informacion disponible.

## Casos de uso

- Asistente conversacional local en Mac: ejecutar `mlx_lm.chat` para mantener conversaciones en coreano o ingles sin conexion a servicios en la nube, aprovechando la integracion nativa de MLX con Apple Silicon.
- Generacion de texto en aplicaciones de escritorio para macOS: integrar el modelo como motor de texto dentro de una app que use el framework MLX, con un peso de 3,4 GB en disco.
- Prototipado rapido de aplicaciones bilingues coreano-ingles: usar el modelo para validar flujos de chat y plantillas de prompt antes de pasar a un despliegue en servidor.
- Evaluacion de cuantizacion en pipelines de investigacion: comparar las metricas KL y top-1 publicadas frente a BF16 y frente a la variante 4 bits para decidir el equilibrio precision-tamano.
- Generacion de texto en entornos con recursos limitados: utilizar la cuantizacion 8 bits para reducir el uso de memoria frente al modelo en BF16 manteniendo un 97 % de acuerdo top-1.
- Automatizacion de tareas de redaccion en coreano e ingles en equipos de desarrollo: generar borradores o resumenes mediante `mlx_lm.generate` con prompts controlados.

## Benchmarks y rendimiento

Metricas de fidelidad publicadas por Xylolabs frente al modelo en BF16 (KL y acuerdo top-1):

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 3,36 GB | 0,001343 | 97,14 % | 0,001630 | 97,75 % | 0,001125 | 97,43 % |
| Xylolabs MLX 4-bit | 2,175 GB | 0,011911 | 93,529 % | 0,025136 | 92,882 % | 0,010451 | 94,059 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 3,4 GB en disco; se requiere memoria suficiente para cargar los pesos en 8 bits mas el espacio de trabajo de inferencia (no se especifica cantidad exacta).
- Hardware objetivo: Apple Silicon con soporte de MLX (el modelo usa la libreria `mlx` y `mlx-lm`, por lo que no esta pensado para GPU NVIDIA).
- GPU recomendadas: no disponible para CUDA; en Apple Silicon se ejecuta sobre la GPU integrada via MLX.
- Despliegue: `mlx-lm` (comandos `mlx_lm.generate` y `mlx_lm.chat`), con dependencias `mlx==0.32.4`, `mlx-lm==0.32.2` y `transformers==5.20.2`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Cuantizacion | Tamano | WikiText-2 KL | top-1 | Licencia |
|---|---|---:|---:|---:|---|
| Xylolabs/Raon-1-nano-MLX-8bit | 8 bits | 3,36 GB | 0,001343 | 97,14 % | Apache 2.0 |
| Xylolabs/Raon-1-nano-MLX-4bit | 4 bits | 2,175 GB | 0,011911 | 93,529 % | Apache 2.0 |
| KRAFTON/Raon-1-nano (BF16) | BF16 | no disponible | referencia | referencia | Apache 2.0 |

No se dispone de comparativas con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta coreano e ingles; no se documentan otros idiomas.
- La longitud de contexto no esta disponible, lo que impide planificar casos de uso con ventanas largas.
- El numero de parametros no esta verificado y no debe inferirse del tamano del repositorio.
- La conversion elimina el bloque MTP del modelo original, por lo que puede diferir en comportamiento respecto al base en tareas que dependan de esa capacidad.
- El modo de razonamiento esta activado por defecto; en produccion conviene desactivarlo con `enable_thinking: false` si se busca menor latencia.
- Al ser una conversion de terceros, conviene revisar los ficheros `NOTICE` y `LICENSES/` para cumplir con las atribuciones de KRAFTON.
- Riesgo de alucinacion y sesgos: no documentado en la informacion disponible.
- Requiere hardware Apple Silicon con MLX; no es directamente desplegable en GPU NVIDIA sin reconvertir los pesos.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Raon-1-nano-MLX-8bit
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-nano
- Variante 4 bits: https://huggingface.co/Xylolabs/Raon-1-nano-MLX-4bit
- Guia de ejecucion: https://modelzoo.xylolabs.com/m/raon-1-nano-mlx-8bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de conversion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Fichero de benchmarks: BENCHMARKS.md (en el repositorio del modelo)
