# Xylolabs/Qwen3-8B-MLX-4bit

## Resumen

Xylolabs/Qwen3-8B-MLX-4bit es una version cuantizada a 4 bits del modelo Qwen/Qwen3-8B, convertida al formato MLX para su ejecucion en hardware de Apple (chips de la serie M) mediante la libreria ml-explore/mlx-lm. El modelo base Qwen3-8B pertenece a la familia Qwen3 de Alibaba y esta orientado a generacion de texto, conversacion y razonamiento, con un modo de pensamiento (etiquetas think) activado por defecto.

Este repositorio no entrena un modelo nuevo: aplica cuantizacion de 4 bits sobre los pesos en BF16 del Qwen3-8B original y los empaqueta en safetensors para MLX. El resultado ocupa 4,72 GB, lo que permite ejecutar un modelo de 8.000 millones de parametros en equipos con memoria unificada modesta, algo relevante para desarrolladores que trabajan en portatiles y estaciones Mac sin GPU dedicada NVIDIA.

La relevancia actual reside en la combinacion de un modelo de razonamiento de 8B con un formato de despliegue ligero y una licencia Apache 2.0 permisiva, que facilita su integracion en aplicaciones locales y en entornos de investigacion sin dependencias de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3; detalles de capas y atencion no disponibles en la informacion proporcionada) |
| Parametros totales | 8B (segun el modelo base Qwen/Qwen3-8B; recuento de parametros del repo sin verificar) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (MLX); el autor publica tambien variantes de 3, 6 y 8 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |
| Tamano del repositorio | 4,72 GB |
| Libreria | mlx-lm (version recomendada 0.32.2) |
| Modelo base | Qwen/Qwen3-8B |

## Arquitectura y entrenamiento

El modelo es una cuantizacion de 4 bits del Qwen3-8B original. La arquitectura subyacente es la de Qwen3-8B, un transformer decoder-only de la familia Qwen3; la informacion proporcionada no detalla el numero de capas, cabezas de atencion ni la composicion exacta del dataset de entrenamiento del modelo base. Tampoco se indica si el entrenamiento original incluyo RLHF o DPO.

La innovacion tecnica de este repositorio es el proceso de cuantizacion y conversion a MLX realizado por Xylolabs, con metricas de fidelidad frente a BF16 publicadas por el autor. La cuantizacion de 4 bits se evalua mediante divergencia KL y acuerdo top-1 sobre WikiText-2, un conjunto de chat y un conjunto held-out. El autor indica que el 2026-12-01 reemplazo los pesos de 4 bits por una build de 4,72 GB que redujo la KL de WikiText-2 de 0,0992 a 0,0514. El modelo conserva el modo de pensamiento del Qwen3 original (etiquetas think), activado por defecto y desactivable mediante el parametro de plantilla de chat `enable_thinking: false`.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline text-generation, etiqueta conversational).
- Razonamiento con modo de pensamiento (etiquetas think) activado por defecto; se puede desactivar para respuestas directas.
- Generacion de codigo y matematicas: capacidades heredadas del modelo base Qwen3-8B, aunque no se aportan benchmarks especificos en la informacion disponible.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; la model card no lista idiomas.
- Capacidades de vision o audio: no disponibles; el modelo es exclusivamente de texto.
- Ejecucion local en Apple Silicon mediante MLX, con comandos `mlx_lm.generate` y `mlx_lm.chat`.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede ejecutarse con `mlx_lm.chat` sobre memoria unificada de Apple Silicon, gestionando conversaciones multi-turno sin conexion a la nube y con los pesos en 4,72 GB.
- Generacion de texto en aplicaciones de escritorio para macOS: integrable via la libreria mlx-lm en herramientas nativas que necesiten un modelo de 8B con razonamiento y bajo consumo de memoria.
- Prototipado de agentes de razonamiento: el modo de pensamiento por defecto permite obtener cadenas de razonamiento antes de la respuesta, util para experimentos de investigacion sobre razonamiento multi-paso, aunque el soporte de tool calling no esta documentado.
- Evaluacion de cuantizacion en investigacion: el repositorio publica metricas de KL y top-1 frente a BF16 para 3, 4, 6 y 8 bits, lo que lo convierte en un punto de referencia para estudiar el impacto de la cuantizacion en modelos de 8B.
- Despliegue en entornos con restricciones de memoria: la version de 4 bits (4,72 GB) ofrece un equilibrio entre fidelidad (top-1 del 89,49% en WikiText-2) y tamano, adecuado para equipos con 8-16 GB de memoria unificada.
- Educacion y demostraciones offline: al no requerir GPU NVIDIA ni servicios externos, es adecuado para talleres y demos en portatiles Mac con licencia Apache 2.0 para redistribucion.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de la cuantizacion frente a BF16 (divergencia KL y acuerdo top-1) sobre WikiText-2, un conjunto de chat y un conjunto held-out. No se publican benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Variante | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 4,72 GB | 0,051408 | 89,49% | 0,035699 | 93,13% | 0,041108 | 91,87% |
| Xylolabs MLX 8-bit | 8,703048 GB | 0,000602 | 98,824% | 0,000565 | 99,098% | 0,000502 | 99,059% |
| Xylolabs MLX 6-bit | 6,655 GB | 0,002370 | 97,91% | - | - | 0,001966 | 98,27% |
| Xylolabs MLX 3-bit | 4,419 GB | 0,115225 | 86,42% | - | - | 0,096281 | 87,94% |

## Requisitos de hardware

- VRAM/memoria unificada estimada: los pesos ocupan 4,72 GB; el total en ejecucion depende de la longitud de contexto y del overhead de MLX (no disponible en la informacion proporcionada). Como referencia, se recomienda al menos 8 GB de memoria unificada en Apple Silicon para contexto moderado.
- GPU recomendadas: chips de Apple Silicon (serie M) con soporte MLX; no se especifican modelos concretos en la informacion disponible.
- Compatibilidad con GPU consumer NVIDIA: no aplica; el formato MLX esta disenado para Apple Silicon.
- Opciones de despliegue: mlx-lm (version 0.32.2 recomendada por el autor) mediante `mlx_lm.generate` y `mlx_lm.chat`. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI para este repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-8B-MLX-4bit | 8B (base) | no disponible | top-1 89,49% WikiText-2 frente a BF16 | Apache 2.0 | Hugging Face (MLX) |
| Xylolabs/Qwen3-8B-MLX-8bit | 8B (base) | no disponible | top-1 98,824% WikiText-2 frente a BF16 | Apache 2.0 | Hugging Face (MLX) |
| Xylolabs/Qwen3-8B-MLX-6bit | 8B (base) | no disponible | top-1 97,91% WikiText-2 frente a BF16 | Apache 2.0 | Hugging Face (MLX) |
| Xylolabs/Qwen3-8B-MLX-3bit | 8B (base) | no disponible | top-1 86,42% WikiText-2 frente a BF16 | Apache 2.0 | Hugging Face (MLX) |
| Qwen/Qwen3-8B (BF16) | 8B | no disponible | referencia BF16 del autor | Apache 2.0 | Hugging Face |

La comparativa se limita a las variantes del mismo autor y al modelo base, ya que la informacion proporcionada no incluye otros modelos comparables de la misma categoria.

## Limitaciones y advertencias

- La cuantizacion a 4 bits introduce perdida de fidelidad: el acuerdo top-1 frente a BF16 es del 89,49% en WikiText-2 y del 91,87% en held-out, con divergencia KL de 0,0514 y 0,0411 respectivamente. Para tareas sensibles a la precision, la variante de 6 u 8 bits es mas fiable.
- El recuento de parametros del repositorio esta sin verificar; no se debe inferir el tamano de los pesos ni la VRAM a partir de el.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion especifico ni evaluaciones de seguridad del modelo base en la informacion proporcionada.
- Los idiomas soportados no estan documentados; no se garantiza un rendimiento multilingue equivalente al del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el autor indica que la conversion y cuantizacion son propias y remite a `NOTICE` para avisos adicionales.
- El modelo esta empaquetado para MLX; no es directamente utilizable en entornos NVIDIA o CUDA sin reconvertir los pesos.
- El modo de pensamiento esta activado por defecto, lo que incrementa la longitud de las respuestas y el coste computacional si no se desactiva explicitamente.
- No hay soporte documentado de tool calling, agentes ni vision; no se debe asumir su disponibilidad en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-8B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3-8B-MLX-8bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Qwen3-8B-MLX-6bit
- Variante 3-bit: https://huggingface.co/Xylolabs/Qwen3-8B-MLX-3bit
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-8b-mlx-4bit/
- Repositorio ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio MLX: https://github.com/ml-explore/mlx
- Repositorio de herramientas de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- CSV de precision por tamano: https://huggingface.co/Xylolabs/Qwen3-8B-MLX-4bit/blob/main/accuracy-by-size.csv
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen3-8B-MLX-4bit/blob/main/BENCHMARKS.md
