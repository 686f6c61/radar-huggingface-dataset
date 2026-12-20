# Xylolabs/gemma-4-12B-it-MLX-6bit

## Resumen

Xylolabs/gemma-4-12B-it-MLX-6bit es una cuantizacion a 6 bits en formato MLX del modelo google/gemma-4-12B-it, publicada por Xylolabs para su uso con la libreria `mlx-lm` en hardware Apple Silicon. El modelo base es un modelo de generacion de texto conversacional de aproximadamente 12.000 millones de parametros, y esta version cuantizada reduce el peso en disco a 9,676 GB, lo que permite ejecutarlo en equipos con 16 GB de memoria unificada (MacBook Pro, Mac mini).

La cuantizacion se ha realizado con OBS (Optimization-Based Quantization / Optimal Brain Surgeon), un metodo que ajusta los pesos para minimizar el error de reconstruccion introducido por la reduccion de precision. El autor publica metricas de divergencia KL y acuerdo top-1 frente al modelo original en WikiText-2, datos de chat y prosa reservada, lo que permite evaluar el coste de precision de la cuantizacion frente a las variantes de 8, 4 y 3 bits del mismo repositorio.

Es relevante ahora porque ofrece una via practica para ejecutar un modelo de 12B en local en portatiles Apple sin GPU dedicada, manteniendo una fidelidad alta respecto al modelo original (89,11% de acuerdo top-1 en chat), y se distribuye con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el modelo base usa la arquitectura `gemma4_unified` segun los tags; no se detalla en la informacion proporcionada) |
| Parametros totales | no disponible (el nombre indica 12B; el recuento no esta verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits (MLX), cuantizado con OBS |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX, libreria `mlx-lm`) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura del modelo base google/gemma-4-12B-it en los datos proporcionados. Los tags de Hugging Face indican `gemma4_unified` como arquitectura y `gemma4` como familia, y el pipeline es `text-generation` con caracter conversacional (`it`, instruction-tuned). No se especifican datos de entrenamiento, numero de tokens, composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La innovacion tecnica destacable de esta publicacion es el proceso de cuantizacion: pesos de 6 bits generados con OBS para `mlx-lm`, con un tamano de repositorio de 9,676 GB. El autor proporciona metricas de fidelidad frente al modelo original (KL y acuerdo top-1) y comparativas con sus variantes de 8, 4 y 3 bits, lo que permite elegir el equilibrio precision/memoria segun el hardware.

## Capacidades

- Generacion de texto conversacional en modo instruction-tuned (`-it`).
- Razonamiento y respuesta a instrucciones, heredados del modelo base google/gemma-4-12B-it.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.
- Ejecucion local en Apple Silicon mediante `mlx-lm`.

## Casos de uso

- Asistente conversacional local en portatiles Apple: con 9,676 GB de pesos, el modelo cabe en equipos con 16 GB de memoria unificada, permitiendo un chatbot privado sin conexion a la nube para tareas de redaccion, resumen y preguntas y respuestas.
- Generacion de texto en aplicaciones de escritorio para macOS: integrable mediante `mlx-lm` en herramientas nativas que requieran inferencia local con baja dependencia de servicios externos.
- Prototipado de pipelines de generacion de texto: util para desarrolladores que quieran evaluar el comportamiento de un modelo de 12B instruction-tuned antes de desplegarlo en infraestructura mayor (vLLM, TGI).
- Procesamiento de documentos confidenciales: al ejecutarse en local, evita el envio de datos sensibles a APIs externas, adecuado para entornos con requisitos de privacidad.
- Educacion e investigacion: permite estudiar el efecto de la cuantizacion a 6 bits comparando las metricas KL y top-1 publicadas frente a las variantes de 8, 4 y 3 bits.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye `BENCHMARKS.md` y `accuracy-by-size.csv`, utiles para analizar el compromiso entre tamano y fidelidad en modelos de 12B.

## Benchmarks y rendimiento

Metricas de fidelidad frente al modelo original publicadas por el autor (KL divergence y acuerdo top-1):

| Cuantizacion | Tamano (GB) | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 6-bit | 9,676 | 0,389066 | 81,03% | 0,194013 | 89,11% | 0,302420 | 85,05% | - |
| Xylolabs MLX 8-bit | 12,652 | 0,291552 | 84,32% | 0,179488 | 89,66% | 0,186692 | 88,50% | - |
| Xylolabs MLX 4-bit (below 4.5 bpw) | 6,896 | 1,145092 | 62,83% | 0,688582 | 76,06% | 0,724360 | 72,08% | 6/7 |
| Xylolabs MLX 3-bit (below 4.5 bpw) | 5,071 | 2,345752 | 46,72% | 1,708824 | 60,41% | 2,014449 | 53,67% | 7/7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 9,676 GB de pesos; el autor recomienda 16 GB de memoria unificada para la variante de 6 bits.
- Hardware recomendado: MacBook Pro o Mac mini con 16 GB de memoria unificada (Apple Silicon).
- Para la variante de 8 bits (12,652 GB) se recomienda MacBook Pro o Mac Studio con 24 GB o mas.
- GPU dedicadas (A100, H100, RTX 4090): no aplica directamente, ya que el formato MLX esta orientado a Apple Silicon; no se proporcionan datos para GPUs NVIDIA.
- Opciones de despliegue: `mlx-lm` (version 0.32.2 indicada en la model card) mediante `mlx_lm.generate`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano en disco | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-12B-it-MLX-6bit | 12B (no verificado) | no disponible | 9,676 GB | Apache 2.0 | Cuantizacion 6-bit MLX con OBS; 89,11% top-1 en chat |
| Xylolabs/gemma-4-12B-it-MLX-8bit | 12B (no verificado) | no disponible | 12,652 GB | Apache 2.0 | Mayor fidelidad (89,66% top-1 en chat), requiere 24 GB+ |
| Xylolabs/gemma-4-12B-it-MLX-4bit | 12B (no verificado) | no disponible | 6,896 GB | Apache 2.0 | Menor fidelidad (76,06% top-1 en chat), para setups con poca memoria |
| google/gemma-4-12B-it | 12B (no verificado) | no disponible | no disponible | Apache 2.0 | Modelo base original sin cuantizar |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 6 bits introduce perdida de fidelidad respecto al modelo original: 81,03% de acuerdo top-1 en WikiText-2 y 89,11% en chat, con divergencia KL de 0,389 y 0,194 respectivamente.
- El modelo esta orientado a Apple Silicon (formato MLX); no es directamente ejecutable en GPUs NVIDIA sin conversion.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion especifico del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el archivo `NOTICE` por los cambios respecto al modelo original.
- El recuento de parametros no esta verificado; el tamano de 12B procede del nombre del modelo.
- No se han publicado benchmarks estandar de rendimiento (MMLU, HumanEval, GSM8K), por lo que la evaluacion de capacidades se limita a las metricas de fidelidad de cuantizacion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-12B-it-MLX-6bit
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Variante 8-bit: https://huggingface.co/Xylolabs/gemma-4-12B-it-MLX-8bit
- Variante 4-bit: https://huggingface.co/Xylolabs/gemma-4-12B-it-MLX-4bit
- Variante 3-bit: https://huggingface.co/Xylolabs/gemma-4-12B-it-MLX-3bit
- Guia de ejecucion: https://modelzoo.xylolabs.com/m/gemma-4-12b-it-mlx-6bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
