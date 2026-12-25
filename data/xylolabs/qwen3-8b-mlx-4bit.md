# Xylolabs/Qwen3-8B-MLX-4bit

## Resumen

Xylolabs/Qwen3-8B-MLX-4bit es una version cuantizada a 4 bits del modelo Qwen3-8B de Alibaba, convertida al formato MLX y empaquetada para su ejecucion en Apple Silicon mediante la libreria `mlx-lm`. El modelo mantiene la arquitectura y el comportamiento conversacional del original, pero reduce el tamano de los pesos a 4,7 GB para facilitar su despliegue en memoria unificada de equipos Mac, sin necesidad de GPU dedicada.

El modelo resuelve el problema de ejecutar un LLM de 8.000 millones de parametros en hardware de consumo con recursos limitados. Incluye modo de razonamiento activado por defecto —el modelo piensa antes de responder— y puede desactivarse para obtener respuestas directas. Su licencia Apache 2.0 permite uso comercial sin restricciones adicionales, y el repo incluye tablas de fidelidad frente a la version BF16 original medidas con divergencia KL y tasa de coincidencia top-1.

Es relevante ahora porque la cuantizacion a 4 bits en MLX ofrece un equilibrio entre tamano (4,72 GB), velocidad en Apple Silicon y calidad (KL de 0,051 y top-1 del 89,5% en WikiText-2 frente a BF16), lo que lo hace apto para prototipado local, aplicaciones de escritorio y agentes de codigo que corren en un portatil.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3), cuantizado a 4 bits en formato MLX |
| Parametros totales | 8B (modelo base Qwen/Qwen3-8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4-bit (MLX) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX), repo de 4,7 GB |

## Arquitectura y entrenamiento

El modelo es una conversion cuantizada del Qwen3-8B original. La arquitectura subyacente es un transformer denso de 8.000 millones de parametros, y los pesos se han convertido al formato MLX y cuantizado a 4 bits para su uso con `mlx-lm` en Apple Silicon. No se ha entrenado de nuevo: se trata de un proceso de cuantizacion post-entrenamiento (PTQ) sobre los pesos BF16 originales.

La model card no detalla la composicion del dataset de entrenamiento ni si hubo fases de RLHF o DPO, pero si documenta la fidelidad de la cuantizacion frente a BF16 mediante divergencia KL y top-1 en tres conjuntos (WikiText-2, chat y held-out): 0,051408 / 89,49% en WikiText-2, 0,035699 / 93,13% en chat y 0,041108 / 91,87% en held-out. Se ofrece tambien una familia de variantes de 3, 6 y 8 bits con metricas comparativas en el fichero `accuracy-by-size.csv`. El modelo activa por defecto un modo de razonamiento que puede desactivarse con `enable_thinking: false` en la configuracion de la plantilla de chat.

## Capacidades

- Generacion de texto conversacional multi-turno en formato chat.
- Modo de razonamiento (thinking) activado por defecto, desactivable para respuestas directas.
- Generacion de codigo y soporte para agentes de programacion (la model card incluye un prompt de "quickstart with agents" para lanzar el modelo via `mlx-lm`).
- Capacidades multilingues: no disponibles en la informacion proporcionada (el modelo base Qwen3 las soporta, pero la model card de esta cuantizacion no las detalla).
- Ejecucion local en Apple Silicon mediante `mlx-lm` (comandos `mlx_lm.generate` y `mlx_lm.chat`).
- No se documentan capacidades de vision, audio ni tool calling en la informacion disponible.

## Casos de uso

- Prototipado local de chatbots en Mac: el modelo se ejecuta con `mlx_lm.chat` sobre memoria unificada de Apple Silicon y, con 4,72 GB de pesos, deja espacio para el contexto y otras aplicaciones en equipos de 16 GB o mas.
- Asistentes de codigo integrados en el IDE o en la terminal: el modelo puede invocarse desde `mlx_lm.generate` en pipelines locales y la ficha incluye instrucciones para que un agente de codigo lo ponga en marcha automaticamente.
- Aplicaciones de escritorio con inferencia offline: al no requerir GPU dedicada ni conexion a internet, es adecuado para herramientas que deben funcionar sin red y sin coste por token.
- Evaluacion de calidad de cuantizaciones: las metricas de divergencia KL y top-1 frente a BF16 incluidas en la model card permiten comparar el impacto de la cuantizacion en tareas concretas antes de adoptar una variante de 3, 6 u 8 bits.
- Generacion de texto en notebooks de investigacion: `mlx-lm` expone una API Python sencilla para experimentar con prompts, modo de razonamiento activado o desactivado y longitudes de salida.
- Despliegue de agentes multi-paso en local: el modelo admite conversaciones multi-turno y, aunque la model card no documenta tool calling explicito, su uso como agente de codigo esta sugerido en las instrucciones de arranque.
- Aplicaciones educativas y demostraciones: el tamano reducido y la licencia Apache 2.0 facilitan su distribucion en talleres y entornos de docencia sin restricciones comerciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card si publica metricas de fidelidad de la cuantizacion frente a BF16:

| Variante | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 4,72 GB | 0,051408 | 89,49% | 0,035699 | 93,13% | 0,041108 | 91,87% |
| Xylolabs MLX 6-bit | 6,655 GB | 0,002370 | 97,91% | - | - | 0,001966 | 98,27% |
| Xylolabs MLX 8-bit | 8,703048 GB | 0,000602 | 98,824% | 0,000565 | 99,098% | 0,000502 | 99,059% |
| Xylolabs MLX 3-bit | 4,419 GB | 0,115225 | 86,42% | - | - | 0,096281 | 87,94% |

La variante de 4 bits sacrifica aproximadamente 9-11 puntos de top-1 frente a 8 bits a cambio de reducir el tamano de 8,7 GB a 4,72 GB.

## Requisitos de hardware

- VRAM/memoria: el repo ocupa 4,7 GB en disco; en ejecucion, la memoria necesaria es el tamano de los pesos mas la cache KV del contexto, por lo que el total depende de la longitud de contexto elegida (no disponible en la informacion proporcionada).
- GPU/plataforma recomendada: Apple Silicon con MLX (series M1, M2, M3, M4). No esta pensado para GPU NVIDIA/AMD con CUDA o ROCm, ya que usa el formato MLX.
- Equipos consumer: cabe en Mac con 8 GB de memoria unificada para contextos cortos, y con margen holgado en equipos de 16 GB o mas.
- Opciones de despliegue: `mlx-lm` (version 0.32.2 recomendada en la ficha), con los comandos `mlx_lm.generate` y `mlx_lm.chat`; tambien es posible integrarlo en Python a traves de la API de `mlx-lm`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano | Cuantizacion | Plataforma | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|---|
| Xylolabs/Qwen3-8B-MLX-4bit | 8B | 4,72 GB | 4-bit MLX | Apple Silicon (MLX) | Apache 2.0 | HF Hub (427 descargas) |
| Xylolabs/Qwen3-8B-MLX-8bit | 8B | 8,70 GB | 8-bit MLX | Apple Silicon (MLX) | Apache 2.0 | HF Hub |
| Xylolabs/Qwen3-8B-MLX-6bit | 8B | 6,66 GB | 6-bit MLX | Apple Silicon (MLX) | Apache 2.0 | HF Hub |
| Xylolabs/Qwen3-8B-MLX-3bit | 8B | 4,42 GB | 3-bit MLX | Apple Silicon (MLX) | Apache 2.0 | HF Hub |
| Qwen/Qwen3-8B | 8B | no disponible | BF16 | multi-plataforma | Apache 2.0 | HF Hub |

Frente a la version de 8 bits, la de 4 bits reduce el tamano un 46% a costa de unos 9-11 puntos de top-1; frente a la de 3 bits, mejora la fidelidad (89,5% vs 86,4% en WikiText-2) con un incremento de tamano de solo 0,3 GB. No se dispone de comparativas directas con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Solo funciona en el ecosistema MLX (Apple Silicon); no es directamente ejecutable con llama.cpp, vLLM, Ollama ni TGI.
- La cuantizacion a 4 bits introduce una perdida medible de fidelidad: KL de 0,051 y top-1 del 89,49% en WikiText-2 frente a BF16.
- No se documentan los idiomas soportados ni la longitud de contexto maxima en la ficha; debe consultarse la model card de Qwen/Qwen3-8B para esos datos.
- No se documentan capacidades de tool calling, vision ni audio; aunque el modelo base las pudiera tener, esta cuantizacion no las confirma.
- Riesgo de alucinacion inherente a los modelos de 8B; no se han publicado evaluaciones de seguridad ni de sesgo.
- El modo de razonamiento viene activado por defecto y aumenta la latencia y el consumo de tokens; hay que desactivarlo explicitamente con `enable_thinking: false` si se desean respuestas directas.
- Licencia Apache 2.0 con aviso de atribucion (fichero `NOTICE`): obliga a conservar avisos de licencia y cambios al redistribuir.
- Alcance del recuento de parametros sin verificar segun los metadatos de Hugging Face; no se deben inferir tamanos de pesos ni VRAM a partir del campo de parametros del repo.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Xylolabs/Qwen3-8B-MLX-4bit
- Modelo base Qwen/Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3-8B-MLX-8bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Qwen3-8B-MLX-6bit
- Variante 3-bit: https://huggingface.co/Xylolabs/Qwen3-8B-MLX-3bit
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-8b-mlx-4bit/
- Repositorio ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio MLX de Apple: https://github.com/ml-explore/mlx
- Repositorio de herramientas de cuantizacion del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Tabla de fidelidad completa: ./accuracy-by-size.csv (en la raiz del repo)
- Benchmarks completos: ./BENCHMARKS.md (en la raiz del repo)
