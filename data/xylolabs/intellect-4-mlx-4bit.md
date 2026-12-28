# Xylolabs/INTELLECT-4-MLX-4bit

## Resumen
INTELLECT-4-MLX-4bit es una cuantizacion en 4 bits del modelo de mezcla de expertos INTELLECT-4 de Prime Intellect, publicada por Xylolabs para su ejecucion con la libreria MLX de Apple (mediante `mlx-vlm`). El modelo original, con 284 000 millones de parametros totales y 13 000 millones activos, deriva de DeepSeek-V4-Flash-Base y se entrenó de forma nativa como modelo de lenguaje recursivo (RLM) orientado a trabajo agéntico de largo horizonte. Esta variante reduce el espacio de pesos de 296,30 GB (MXFP8) a 164,07 GB.

La cuantizacion emplea el formato 4-bit propio de Xylolabs (Tensix BFP-GPTQ) sobre los pesos originales, con una fidelidad medida frente al upstream MXFP8 de 0,0309 de divergencia KL media y un 94,1 % de coincidencia top-1. Es relevante para desarrolladores en Apple silicon con memoria unificada elevada (al menos 256 GB) que necesiten ejecutar localmente un modelo de razonamiento agéntico sin recurrir a hardware NVIDIA.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (base DeepSeek-V4-Flash, tag `deepseek_v4`) |
| Parametros totales | 284B (dato del modelo base INTELLECT-4) |
| Parametros activos | 13B (dato del modelo base INTELLECT-4) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX, safetensors); el mismo modelo se ofrece tambien en GGUF y NVFP4 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria `mlx`, repo de 164,1 GB) |

## Arquitectura y entrenamiento
La arquitectura es una mezcla de expertos derivada de DeepSeek-V4-Flash, con 284B parametros totales y 13B activos por token. El modelo base INTELLECT-4 se obtuvo mediante post-entrenamiento sobre DeepSeek-V4-Flash-Base con el framework `prime-rl` y `verifiers`, con el objetivo especifico de trabajo agéntico prolongado (long-horizon agentic work).

La innovacion destacable es el entrenamiento nativo como RLM: el modelo actua escribiendo Python en un kernel persistente, invoca herramientas desde codigo, compacta su propio contexto para operar mas alla de la ventana nominal y delega subtareas a sub-agentes. Ademas, expone niveles de esfuerzo de razonamiento (`low`, `high`, `max`) que controlan la longitud del bloque de raciocinio previo a la respuesta. Sobre esta base, Xylolabs aplico una cuantizacion 4-bit BFP-GPTQ evaluada con divergencia KL y acuerdo top-1 frente al modelo MXFP8 de referencia.

## Capacidades
- Generacion de texto y razonamiento con modo de pensamiento configurable (`low`, `high`, `max`).
- Escritura y ejecucion de codigo Python en un kernel persistente como mecanismo de actuacion.
- Llamada a herramientas desde codigo (tool calling en entorno de ejecucion).
- Gestion autonoma de contexto mediante compactacion, para tareas que superan la ventana nominal.
- Delegacion de subtareas a sub-agentes (orquestacion multi-agente).
- Razonamiento multi-paso y flujos agenticos de larga duracion.
- Formato de prompt propio, tomado de `chat_template.jinja` (necesario para la correccion de tokens; sin el, `mlx-vlm` aplicaria el prompt de DeepSeek-V4, incorrecto para este modelo).
- Salida completa de turno: primero el bloque de razonamiento y luego la respuesta entre delimitadores content.

## Casos de uso
- Agentes de programacion autonomos en local: el modelo escribe y ejecuta Python en un kernel persistente, lo que permite tareas de refactorizacion, depuracion o scripting que requieren estado entre pasos, en un Mac con 256 GB de memoria unificada.
- Pipelines de investigacion de largo plazo: la compactacion propia de contexto y la delegacion a sub-agentes permiten procesar corpus extensos o tareas que exceden la ventana de contexto sin intervencion manual.
- Orquestacion multi-agente: uso como controlador que descompone un objetivo y reparte subtareas entre sub-agentes, aprovechando el entrenamiento RLM.
- Analisis de codigo en entornos sin GPU NVIDIA: despliegue en Apple silicon (macOS con MLX) para revision, generacion de parches y explicacion de repositorios.
- Automatizacion de tareas tecnicas con tool calling: integracion en scripts que invocan APIs y herramientas externas desde codigo generado por el modelo.
- Prototipado e investigacion en RL y agentes: al ser un modelo abierto (MIT) con niveles de esfuerzo de razonamiento, sirve para experimentar con politicas de razonamiento variable y entornos agenticos reproducibles con `prime-rl` y `verifiers`.

## Benchmarks y rendimiento
No hay resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible para esta cuantizacion. La model card del repositorio indica que el modelo base INTELLECT-4 obtiene una puntuacion media de 54,3 % en un conjunto de seis benchmarks (43,2 % en programacion y 62,0 % en trabajo de conocimiento), pero no se detallan los benchmarks individuales.

Metricas de fidelidad de la cuantizacion frente al MXFP8 upstream:

| Metrica | Xylolabs MLX 4-bit (164,07 GB) |
|---|---|
| WikiText-2 KL | 0,0606 |
| Chat KL | 0,0136 |
| Held-out KL | 0,0183 |
| Mean KL | 0,0309 |
| Mean Top-1 | 94,1 % |

## Requisitos de hardware
- Memoria unificada recomendada: al menos 256 GB en Apple silicon (requisito explicito de la model card).
- Tamano de pesos en 4-bit: 164,07 GB, frente a 296,30 GB en MXFP8.
- No cabe en GPUs de consumo convencionales (24 GB) ni en Macs con memoria unificada estandar (16-128 GB); requiere configuraciones Apple de gama alta (ultra) con 256 GB o mas.
- Despliegue: libreria MLX mediante `mlx-vlm` 0.8.6 o superior (comando `mlx_vlm.generate`). No se indica soporte para vLLM, llama.cpp u Ollama para esta variante concreta con `deepseek_v4`.
- Latencia y throughput: no disponibles.
- Se ofrecen versiones alternativas del mismo modelo en GGUF y NVFP4 para otros entornos.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| INTELLECT-4-MLX-4bit (este) | 284B totales / 13B activos | no disponible | 54,3 % medio segun modelo base; KL 0,0309 frente a MXFP8 | MIT | Hugging Face, MLX |
| PrimeIntellect/INTELLECT-4 (MXFP8) | 284B / 13B | no disponible | referencia de calidad (pesos 296,30 GB) | MIT | Hugging Face |
| INTELLECT-4-GGUF (Xylolabs) | 284B / 13B | no disponible | no disponible | MIT (heredada) | Hugging Face |
| INTELLECT-4-NVFP4 (Xylolabs) | 284B / 13B | no disponible | no disponible | MIT (heredada) | Hugging Face |

Nota: no se dispone de datos de modelos comparables de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias
- Requiere al menos 256 GB de memoria unificada en Apple silicon; no es viable en equipos de consumo convencionales.
- Es imprescindible descargar `chat_template.jinja` junto con los pesos: sin el, `mlx-vlm` generaria prompts de DeepSeek-V4, incorrectos para este modelo (advertencia del 27-12-2026).
- El formato de prompt es propio; el soporte se limita a `mlx-vlm` 0.8.6 o superior, y la coincidencia de tokens con el renderer oficial de Prime Intellect se probo en 117 de 120 conversaciones, con posibles discrepancias en el resto.
- La fidelidad de la cuantizacion no es total: divergencia KL media de 0,0309 y coincidencia top-1 del 94,1 % frente al upstream.
- Riesgo de alucinacion propio de un modelo de lenguaje generativo; no se documentan sesgos en la informacion disponible.
- Longitud de contexto e idiomas soportados no disponibles; no se puede verificar el multilingue.
- La licencia MIT cubre derechos de cuantizacion y evaluacion de Jiyong Youn (hletrd) y Xylolabs Inc., con avisos en LICENSE y NOTICE.
- No hay informacion sobre latencia, throughput ni soporte fuera del ecosistema MLX/Apple.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Xylolabs/INTELLECT-4-MLX-4bit
- Modelo base: https://huggingface.co/PrimeIntellect/INTELLECT-4
- Variante MXFP8 del modelo base: https://huggingface.co/PrimeIntellect/INTELLECT-4
- Base DeepSeek-V4-Flash-Base: https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash-Base
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/intellect-4-mlx-4bit/
- `mlx-vlm`: https://github.com/Neywa-Labs/mlx-vlm
- Variante GGUF: https://huggingface.co/Xylolabs/INTELLECT-4-GGUF
- Variante NVFP4: https://huggingface.co/Xylolabs/INTELLECT-4-NVFP4
- Repositorio Tensix BFP-GPTQ de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Informe tecnico de INTELLECT-4: https://www.primeintellect.ai/papers/intellect-4.pdf
- Blog de INTELLECT-4: https://www.primeintellect.ai/blog/intellect-4
- `prime-rl`: https://github.com/PrimeIntellect-ai/prime-rl
- `verifiers`: https://github.com/PrimeIntellect-ai/verifiers
- Renderers de Prime Intellect: https://github.com/PrimeIntellect-ai/renderers
- Prime Agent: https://github.com/PrimeIntellect-ai/prime-agent
- Metodologia y textos de evaluacion: https://huggingface.co/Xylolabs/INTELLECT-4-MLX-4bit/blob/main/BENCHMARKS.md
