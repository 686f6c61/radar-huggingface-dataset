# Xylolabs/Qwen3-4B-MLX-8bit

## Resumen

Xylolabs/Qwen3-4B-MLX-8bit es una cuantizacion en 8 bits del modelo Qwen3-4B de Alibaba Qwen, publicada por Xylolabs en formato MLX (safetensors) para su ejecucion en silicio de Apple mediante la libreria mlx-lm. El modelo base es un transformer denso de aproximadamente 4.000 millones de parametros, con soporte de modo de razonamiento (etiquetas think) y plantilla de chat conversacional; la cuantizacion reduce el peso a unos 4,27 GB y lo hace viable en Mac con memoria unificada.

Su relevancia es practica: ofrece una alternativa de inferencia local en Apple silicon con perdida de calidad minima frente al BF16 de referencia (KL de 0,001937 en WikiText-2 y 97,88 % de acuerdo top-1), lo que permite desplegar un modelo conversacional con contexto de 32K en equipos de consumo y estaciones de trabajo Mac sin GPU dedicada. La ficha se centra en la variante cuantizada de Xylolabs; los detalles de arquitectura y entrenamiento no vienen documentados en la model card y se marcan como no disponibles cuando no constan.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-4B); detalles de atencion no documentados en la model card |
| Parametros totales | ~4B (derivado del nombre del modelo base; recuento no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32K (segun la tabla de hardware de la model card) |
| Tipos de cuantizacion | 8 bits (MLX); la familia Xylolabs publica tambien variantes de 3, 4 y 6 bits |
| Idiomas soportados | no disponible (la model card no lista idiomas) |
| Licencia | Apache 2.0 (misma que Qwen/Qwen3-4B) |
| Formato de pesos | safetensors (formato MLX), tamano del repo 4,3 GB; pesos cuantizados 4,27 GB |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna ni el procedimiento de cuantizacion de Xylolabs mas alla de indicar que se trata de una cuantizacion en 8 bits de Qwen/Qwen3-4B ejecutable con mlx-lm sobre MLX. El modelo base es un transformer denso de la familia Qwen3, con modo de razonamiento activado por defecto y plantilla de chat conversacional; se puede desactivar el razonamiento con la opcion de configuracion de plantilla de chat `enable_thinking`.

Los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. La model card incluye medidas de degradacion por cuantizacion frente a una referencia BF16 (divergencia KL y tasa de acuerdo top-1) en WikiText-2, en un conjunto de chat y en un conjunto held-out, que permiten evaluar el impacto de la cuantizacion de 8 bits frente a las variantes de 4, 6 y 3 bits del mismo autor. No se mencionan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto conversacional y de uso general con plantilla de chat.
- Modo de razonamiento activado por defecto (etiquetas think), desactivable mediante `enable_thinking` en la configuracion de la plantilla de chat.
- Razonamiento multi-paso, codigo y matematicas: capacidad heredada del modelo base Qwen3-4B, aunque no se documenta de forma explicita en la model card.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: la model card incluye un flujo orientado a agentes de programacion para ejecutar los pesos en mlx-lm.
- Capacidades multilingues: no disponible (idiomas no listados).
- Capacidades especiales de vision o audio: no disponibles.

## Casos de uso

- Asistente conversacional local en Mac: el modelo se ejecuta con `mlx_lm.chat` en Apple silicon con 128 GB o mas de memoria unificada, con contexto de 32K, lo que permite conversaciones largas sin salida a la nube.
- Generacion de codigo asistida en el portatil: la variante de 8 bits ocupa 4,27 GB y mantiene el 97,88 % de acuerdo top-1 con el BF16 en WikiText-2, por lo que es adecuada para autocompletado y explicacion de codigo en entornos sin red.
- Procesamiento de documentos largos con contexto de 32K: resumen, extraccion y preguntas y respuestas sobre documentos extensos, aprovechando la ventana de contexto declarada en la model card.
- Evaluacion de calidad de cuantizacion en pipelines de investigacion: la familia Xylolabs permite comparar 3, 4, 6 y 8 bits con metricas KL y top-1 publicadas, util para elegir el compromiso memoria-calidad antes de pasar a produccion.
- Prototipado de agentes de programacion: la model card proporciona un prompt para que un agente ejecute los pesos en mlx-lm, lo que facilita integrar el modelo en flujos de desarrollo asistido.
- Razonamiento offline en entornos aislados: al ejecutarse en local con MLX no requiere conexion, lo que resulta util en espacios con restricciones de privacidad o conectividad.
- Despliegue en estaciones Mac compartidas: el modelo cabe en memoria unificada de equipos Apple de gama alta y puede servir de backend de chat para grupos pequenos mediante la API de mlx-lm.

## Benchmarks y rendimiento

La model card publica medidas de fidelidad de cuantizacion frente a la referencia BF16 (divergencia KL y acuerdo top-1), no benchmarks academicos estandar como MMLU o HumanEval:

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 4,27 GB | 0,001937 | 97,88 % | 0,001214 | 98,56 % | 0,001736 | 97,89 % |
| Xylolabs MLX 6-bit | 3,366 GB | 0,004043 | 97,16 % | - | - | 0,003486 | 97,42 % |
| Xylolabs MLX 4-bit | 2,318 GB | 0,060429 | 89,18 % | 0,047676 | 92,04 % | 0,067858 | 88,93 % |
| Xylolabs MLX 3-bit | 2,039 GB | 0,157093 | 84,89 % | - | - | 0,138248 | 85,34 % |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: el archivo de pesos pesa 4,27 GB (repo de 4,3 GB); la model card solo lista configuraciones de Apple silicon con memoria unificada de 128 GB, 256 GB o 512 GB, sin especificar un minimo oficial.
- GPUs recomendadas: no se documentan GPU dedicadas (A100, H100, RTX 4090); el formato MLX esta orientado a silicio de Apple (M-series en macOS).
- Cabe en consumer GPU: no disponible; la model card no proporciona requisitos para GPU NVIDIA o AMD.
- Opciones de despliegue: `mlx-lm` sobre MLX (`mlx_lm.generate`, `mlx_lm.chat`), segun el quickstart de la model card. Otras opciones como vLLM, llama.cpp, Ollama o TGI no aparecen mencionadas para esta variante.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-MLX-8bit | 4,27 GB (8 bits) | 32K | WikiText-2 KL 0,001937; top-1 97,88 % frente a BF16 | Apache 2.0 | Hugging Face, via mlx-lm |
| Xylolabs/Qwen3-4B-MLX-6bit | 3,366 GB | no disponible | WikiText-2 KL 0,004043; top-1 97,16 % | Apache 2.0 | Hugging Face, via mlx-lm |
| Xylolabs/Qwen3-4B-MLX-4bit | 2,318 GB | no disponible | WikiText-2 KL 0,060429; top-1 89,18 % | Apache 2.0 | Hugging Face, via mlx-lm |
| Xylolabs/Qwen3-4B-MLX-3bit | 2,039 GB | no disponible | WikiText-2 KL 0,157093; top-1 84,89 % | Apache 2.0 | Hugging Face, via mlx-lm |
| Qwen/Qwen3-4B (BF16) | no disponible | no disponible | referencia BF16 | Apache 2.0 | Hugging Face |

Las metricas de esta tabla son relativas a la referencia BF16, no comparables con benchmarks academicos de otros modelos de 4B.

## Limitaciones y advertencias

- Sesgos: no disponibles; no se documenta una evaluacion de sesgos en la model card.
- Alucinacion: no hay mediciones de tasa de alucinacion; el modelo hereda el riesgo tipico de los modelos de lenguaje de su tamano.
- Contexto e idioma: el contexto declarado es de 32K en la tabla de hardware, pero los idiomas soportados no estan listados, por lo que no se puede confirmar el calidad en castellano desde la informacion proporcionada.
- Restricciones de licencia: Apache 2.0, con la misma licencia que Qwen/Qwen3-4B; los cambios respecto al modelo base aparecen en el archivo `NOTICE` del repositorio.
- Caveat de hardware: los pesos estan en formato MLX y se ejecutan via mlx-lm sobre Apple silicon; no hay constancia de soporte en CUDA ni de conversiones a GGUF.
- Caveat de razonamiento: el modelo piensa por defecto (etiquetas think activas); si se necesita respuesta directa hay que desactivar `enable_thinking` en la configuracion de la plantilla de chat.
- Caveat de cuantizacion: la perdida de calidad crece rapidamente al bajar a 4 y 3 bits (KL de 0,060429 y 0,157093), por lo que la variante de 8 bits es la recomendada para usos sensibles a la fidelidad.
- Madurez: el repositorio tiene 296 descargas y 0 likes en la fecha de consulta, y el recuento de parametros no esta verificado.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Variante 4 bits: https://huggingface.co/Xylolabs/Qwen3-4B-MLX-4bit
- Variante 6 bits: https://huggingface.co/Xylolabs/Qwen3-4B-MLX-6bit
- Variante 3 bits: https://huggingface.co/Xylolabs/Qwen3-4B-MLX-3bit
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/qwen3-4b-mlx-8bit/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- MLX: https://github.com/ml-explore/mlx
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
