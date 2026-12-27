# Xylolabs/Mistral-7B-Instruct-v0.3-MLX-8bit

## Resumen

Mistral-7B-Instruct-v0.3-MLX-8bit es una cuantizacion en 8 bits del modelo Mistral-7B-Instruct-v0.3 de Mistral AI, preparada por Xylolabs para su uso con MLX, el framework de aprendizaje automatico de Apple para silicio propio (Apple silicon). El modelo resuelve el problema de ejecutar un LLM de 7.000 millones de parametros con calidad casi identica a la version BF16 original dentro de entornos Apple (Mac con chip M-series), donde MLX ofrece un rendimiento nativo superior a otras alternativas. Se distribuye con el tokenizador y la plantilla de chat originales del modelo base, lo que simplifica su integracion en pipelines existentes.

La relevancia actual de esta ficha es doble: por un lado, permite ejecutar localmente un modelo instructivo de uso comercial (licencia Apache 2.0) en portatiles Apple con 16 GB de memoria unificada; por otro lado, incluye metricas de calidad rigurosas frente a la referencia BF16 (KL divergence y top-1 agreement), lo que facilita decidir si la cuantizacion es aceptable para una tarea determinada. El modelo mide 7.70 GB en disco y retiene un acuerdo top-1 del 98.60% en WikiText-2 respecto a la referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base: Mistral-7B-Instruct-v0.3) |
| Parametros totales | No disponible en la informacion proporcionada (el modelo base tiene 7.000 millones, segun la denominacion) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | 8-bit affine, group size 64, con escalas, sesgos y normas en bfloat16 |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (libreria mlx-lm) |

## Arquitectura y entrenamiento

Esta ficha describe una cuantizacion, no un entrenamiento nuevo. El modelo subyacente es Mistral-7B-Instruct-v0.3, un transformer decoder-only de 7.000 millones de parametros afinado para instrucciones. Xylolabs convirtio los pesos originales a formato MLX y los cuantizo con cuantizacion afin de 8 bits (group size 64), manteniendo escalas, sesgos y normas en bfloat16. El tokenizador y la plantilla de chat son los originales del modelo base. No se proporcionan datos sobre el dataset de entrenamiento, el numero de tokens o si se uso RLHF o DPO en el modelo base.

La innovacion tecnica destacable es la propia cuantizacion con metricas de calidad publicadas: el autor reporta KL divergence y top-1 agreement frente a una referencia BF16 GGUF del mismo modelo (commit c170c708), evaluados con 80 bloques de 512 tokens de WikiText-2 y 40 bloques de 512 tokens de texto reservado (held-out), con 1 token BOS por bloque. El modelo esta disenado para ejecutarse con `mlx-lm`, la libreria de MLX para LLMs.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, modelo instructivo).
- Razonamiento, codigo y matematicas propios del modelo base Mistral-7B-Instruct-v0.3 (no se detallan capacidades especificas en la informacion proporcionada).
- No se documentan capacidades de vision, audio ni tool calling en la informacion disponible.
- Compatible con plantilla de chat original del modelo base.
- Ejecucion nativa en Apple silicon mediante MLX (mlx-lm).

## Casos de uso

- Ejecucion local en Mac con Apple silicon: un desarrollador puede correr el modelo con `mlx_lm.generate` en un Mac de 16 GB de memoria unificada, ya que los pesos ocupan 7.70 GB y se beneficiaria del rendimiento nativo de MLX.
- Prototipado de asistentes conversacionales en portatil: la plantilla de chat original permite integrar el modelo en aplicaciones de chat sin adaptar prompts, ideal para pruebas de concepto sin GPU dedicada.
- Evaluacion de calidad de cuantizaciones: las metricas publicadas (KL 0.000540 y top-1 98.60% en WikiText-2) permiten comparar frente a las variantes de 4 y 6 bits del mismo autor y decidir el punto de equilibrio entre tamano y fidelidad.
- Pipelines de generacion de texto offline: al ser Apache 2.0 y pesos locales, apto para entornos sin conexion o con requisitos de privacidad en los que no se quiera enviar datos a la nube.
- Aplicaciones de educacion e investigacion: uso en cuadernos y experimentos con `mlx-lm` para estudiar el efecto de la cuantizacion con metrica de divergencia KL frente a BF16.
- Integracion en agentes de codigo con MLX: el autor propone un flujo en el que un agente de programacion ejecuta el quickstart del modelo, util para automatizar pruebas de modelos en CI sobre runners Mac.
- Inferencia en dispositivos con memoria unificada compartida: el modelo cabe comodamente en Mac de 16 GB, dejando margen para el sistema y la ventana de contexto.

## Benchmarks y rendimiento

Metricas de calidad de la cuantizacion frente a la referencia BF16 GGUF del mismo modelo (WikiText-2: 80 bloques de 512; held-out: 40 bloques de 512):

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 7.70 GB | 0.000540 | 98.60% | 0.000732 | 98.65% |
| Xylolabs MLX 6-bit | 5.957 GB | 0.001894 | 97.90% | 0.002579 | 97.77% |
| Xylolabs MLX 4-bit | 4.203310 GB | 0.021049 | 93.495% | 0.025143 | 93.569% |
| Xylolabs MLX 3-bit | 3.390 GB | 0.102687 | 86.45% | 0.133357 | 84.07% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: los pesos MLX 8-bit ocupan 7.70 GB; el modelo cabe en Mac con 16 GB de memoria unificada dejando margen para el sistema y el contexto.
- GPU recomendadas: Apple silicon (M-series) con MLX; no se documenta soporte para CUDA en esta ficha.
- Cabe en consumer: si, en Mac de 16 GB o superiores; no aplica a GPUs NVIDIA consumer con esta cuantizacion MLX.
- Opciones de despliegue: `mlx-lm` version 0.32.2 o posterior (`mlx_lm.generate`); el autor tambien referencia la variante GGUF para otros entornos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Rendimiento | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs MLX 8-bit (este) | 7.70 GB | No disponible | top-1 98.60% WikiText-2 frente a BF16 | Apache 2.0 | MLX, Apple silicon |
| Xylolabs MLX 6-bit | 5.957 GB | No disponible | top-1 97.90% WikiText-2 | Apache 2.0 | 22% menos disco, menor fidelidad |
| Xylolabs MLX 4-bit | 4.203310 GB | No disponible | top-1 93.495% WikiText-2 | Apache 2.0 | Mitad de disco, caida notable de fidelidad |
| Xylolabs GGUF | No disponible | No disponible | No disponible | Apache 2.0 | Para runtimes GGUF (llama.cpp) |
| Mistral-7B-Instruct-v0.3 (BF16 original) | No disponible en la ficha | No disponible | Referencia de fidelidad | Apache 2.0 | Base sin cuantizar |

## Limitaciones y advertencias

- La cuantizacion 8-bit introduce una divergencia medible frente a BF16 (KL 0.000540/0.000732), baja pero no nula; para tareas sensibles conviene validar con la referencia.
- No se detallan sesgos conocidos, idiomas soportados ni riesgos de alucinacion en la informacion proporcionada.
- El modelo esta empaquetado en formato MLX y depende de `mlx-lm`; no es directamente ejecutable en vLLM, TGI o llama.cpp sin conversion.
- La longitud de contexto y los parametros exactos no estan verificados en la ficha; el recuento de parametros aparece "sin verificar" y no debe inferirse de el.
- Licencia Apache 2.0 permite uso comercial, con las obligaciones habituales de atribucion y aviso; revisar `NOTICE` del repositorio.
- Al ser una cuantizacion de un modelo de terceros, el soporte y mantenimiento corresponden a su autor (Xylolabs), no a Mistral AI.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-MLX-8bit
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3
- Variante 4-bit: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-MLX-6bit
- Variante 3-bit: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-MLX-3bit
- Variante GGUF: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-GGUF
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/mistral-7b-instruct-v0.3-mlx-8bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio MLX: https://github.com/ml-explore/mlx
