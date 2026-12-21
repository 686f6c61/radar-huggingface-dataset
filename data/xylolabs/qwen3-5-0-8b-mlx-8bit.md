# Xylolabs/Qwen3.5-0.8B-MLX-8bit

## Resumen

Qwen3.5-0.8B-MLX-8bit es una cuantizacion en 8 bits del modelo multimodal Qwen/Qwen3.5-0.8B, publicada por Xylolabs para su ejecucion en Apple Silicon mediante la libreria MLX. Se trata de un modelo de 0,8 mil millones de parametros que procesa entradas de imagen y texto y genera respuestas conversacionales, con la torre de vision preservada en BF16 y el resto de pesos cuantizados a 8 bits con la tecnica OBS/GPTQ. El repositorio ocupa 1,0 GB e incluye, ademas de los pesos principales, un drafter MTP de 24 MB para decodificacion especulativa en oMLX.

La relevancia de esta ficha radica en que permite ejecutar un modelo multimodal de Qwen 3.5 en portatiles y equipos Apple Silicon con una perdida de calidad minima: segun las metricas del autor, la divergencia KL frente a la referencia BF16 es de 0,001132 en WikiText-2 con un 97,99 % de acuerdo top-1. Es una alternativa practica para desarrolladores que necesitan inferencia local de vision-lenguaje sin depender de GPU dedicadas.

Al estar cuantizado sobre Qwen/Qwen3.5-0.8B, hereda las capacidades del modelo base (conversacion, razonamiento, codigo, vision), aunque la model card de esta cuantizacion no detalla arquitectura interna, contexto ni datos de entrenamiento, por lo que esos apartados se marcan como no disponibles cuando corresponde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen/Qwen3.5-0.8B, multimodal image-text-to-text) |
| Parametros totales | 0,8B (segun el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (OBS/GPTQ), torre de vision en BF16; el autor publica tambien variantes 4-bit y 6-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), incluye `model-mtp.safetensors` de 24 MB |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base Qwen3.5-0.8B en la informacion proporcionada. La cuantizacion emplea OBS/GPTQ sobre los pesos del modelo base (commit `2fc06364`) manteniendo la torre de vision en BF16, lo que sugiere una arquitectura multimodal con codificador visual separado y un modelo de lenguaje subyacente de 0,8B parametros.

El repositorio incluye un drafter MTP (multi-token prediction) de 24 MB con 29 tensores `language_model.mtp.*`, destinado a decodificacion especulativa en oMLX >= 0.8.6rc1. No se han publicado datos sobre tokens de entrenamiento, composicion del dataset ni procesos de RLHF/DPO en la informacion disponible.

## Capacidades

- Generacion de texto conversacional y procesamiento de entradas imagen-texto (pipeline `image-text-to-text`).
- Razonamiento y respuesta a instrucciones, heredados del modelo base Qwen3.5.
- Capacidades de codigo y matematicas propias de la familia Qwen3.5 (no verificadas en esta ficha por falta de datos).
- Decodificacion especulativa mediante drafter MTP en oMLX, que acelera la generacion.
- Ejecucion local en Apple Silicon mediante MLX y `mlx_lm`.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente multimodal local en macOS: el modelo puede recibir imagenes y texto en un portatil Apple Silicon y generar descripciones o respuestas conversacionales, aprovechando el formato MLX y el tamano reducido de 1,0 GB.
- Prototipado rapido de aplicaciones vision-lenguaje: desarrolladores que quieran validar pipelines image-text-to-text en local sin GPU dedicada pueden usar `mlx_lm.generate` con una sola linea de comando.
- Clasificacion y etiquetado de imagenes en lotes pequenos: con 0,8B parametros y cuantizacion 8-bit, el modelo cabe en memoria unificada de equipos consumer y permite procesar imagenes en local con baja latencia.
- Generacion de texto en entornos con privacidad estricta: al ejecutarse completamente en local, es adecuado para tareas conversacionales donde los datos no pueden salir del dispositivo.
- Evaluacion de cuantizaciones: el repositorio publica metricas KL, top-1 y answer check frente a BF16, lo que lo convierte en un caso de estudio para comparar 4-bit, 6-bit y 8-bit en MLX.
- Integracion en servidores oMLX: mediante `omlx serve --model-dir ./models` se puede exponer el modelo como servicio local con decodificacion especulativa MTP activada.
- Educacion e investigacion: util como modelo de referencia pequeno para experimentos de cuantizacion y multimodalidad sin requerir infraestructura de datacenter.

## Benchmarks y rendimiento

Metricas de precision publicadas por el autor frente a la referencia BF16:

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 1,02 GB | 0,001132 | 97,99 % | 0,001239 | 98,09 % | 0,001217 | 97,89 % | 6/7 |
| Xylolabs MLX 6-bit | 0,84 GB | 0,004391 | 96,00 % | 0,005776 | 95,62 % | 0,005256 | 95,62 % | 6/7 |
| Xylolabs MLX 4-bit | 0,65 GB | 0,063234 | 84,86 % | 0,082466 | 84,34 % | 0,076741 | 84,17 % | 6/7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 1,0 GB (pesos 8-bit de 1,02 GB segun la tabla del autor); con overhead de ejecucion, se estima un consumo de memoria unificado de aproximadamente 2-3 GB, aunque no se proporciona una cifra oficial.
- GPU recomendadas: equipos Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con memoria unificada suficiente; no esta pensado para GPU NVIDIA/AMD por el formato MLX.
- Cabe en equipos consumer: si, en cualquier Mac con Apple Silicon y al menos 8 GB de memoria unificada.
- Opciones de despliegue: `mlx_lm.generate`, `mlx-lm` como libreria Python, y `omlx serve` (oMLX >= 0.8.6rc1) para servidor local con MTP.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-0.8B-MLX-8bit | 0,8B | no disponible | MLX safetensors 8-bit | Apache 2.0 | Hugging Face, 160 descargas |
| Xylolabs/Qwen3.5-0.8B-MLX-6bit | 0,8B | no disponible | MLX safetensors 6-bit | Apache 2.0 | Hugging Face |
| Xylolabs/Qwen3.5-0.8B-MLX-4bit | 0,8B | no disponible | MLX safetensors 4-bit | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-0.8B (base) | 0,8B | no disponible | safetensors BF16 | Apache 2.0 | Hugging Face |

La comparativa se limita a las variantes de cuantizacion del mismo autor y al modelo base, ya que no se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al heredar el comportamiento del modelo base, pueden existir los sesgos tipicos de modelos entrenados con datos web.
- Riesgo de alucinacion: presente como en cualquier modelo de lenguaje de 0,8B parametros; el tamano reducido aumenta la probabilidad de errores factuales.
- La cuantizacion 8-bit introduce una divergencia minima pero no nula frente a BF16 (KL de 0,001132 en WikiText-2); para tareas sensibles a precision puede ser preferible el modelo base.
- Limitaciones de contexto e idioma: no disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; revisar los terminos de la licencia del modelo base Qwen/Qwen3.5-0.8B.
- Dependencia de plataforma: el formato MLX solo es ejecutable en Apple Silicon; no es portable a CUDA sin reconversion.
- El drafter MTP requiere oMLX >= 0.8.6rc1, una version release candidate, lo que implica cierto riesgo de inestabilidad en produccion.
- El recuento de parametros no esta verificado segun la metadata de Hugging Face; el tamano de 0,8B proviene del nombre del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-0.8B-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3.5-0.8B-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Qwen3.5-0.8B-MLX-6bit
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.5-0.8b-mlx-8bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de herramientas de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
