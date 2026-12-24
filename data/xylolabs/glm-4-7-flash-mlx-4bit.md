# Xylolabs/GLM-4.7-Flash-MLX-4bit

## Resumen

GLM-4.7-Flash-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo zai-org/GLM-4.7-Flash, publicada por Xylolabs para su ejecucion en Apple Silicon. Emplea una arquitectura de tipo `glm4_moe_lite` (mezcla de expertos) con pesos en safetensors y cuantizacion mixta afin de 4, 6 y 8 bits con escalas y sesgos en BF16. El repositorio ocupa 18,4 GB en disco.

La relevancia de esta ficha radica en que permite ejecutar un modelo de la familia GLM-4.7 en hardware de consumo Apple (MacBook Pro, Mac mini, Mac Studio) con una ventana de contexto declarada de 32K, algo habitual en modelos MoE de gran tamano. El autor proporciona metricas de fidelidad frente a la referencia BF16 (divergencia KL y acuerdo top-1 en WikiText-2 y texto held-out), lo que facilita evaluar la perdida de calidad introducida por la cuantizacion.

Al tratarse de una cuantizacion comunitaria de un modelo base, las capacidades son las del modelo original GLM-4.7-Flash, y el formato MLX restringe su despliegue a entornos Apple Silicon con la libreria mlx-lm. La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | glm4_moe_lite (mezcla de expertos del linaje GLM-4) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 32K (segun tabla de hardware del autor) |
| Tipos de cuantizacion | 4 bits mixta (4/6/8 bits, afin g=64, normas/escalas/sesgos en BF16) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del modelo base zai-org/GLM-4.7-Flash (commit `7dd20894`), que emplea la arquitectura `glm4_moe_lite`, una mezcla de expertos de la familia GLM-4. La cuantizacion se ha realizado con cuantizacion mixta afin de 4, 6 y 8 bits con grupo g=64, manteniendo normas, escalas y sesgos en BF16. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni tecnicas de alineacion como RLHF o DPO, ya que la model card solo describe el proceso de cuantizacion.

El autor declara haberse guiado por un metodo de cuantizacion que denomina "OBS" (en la tabla de precision), no detallado en la informacion proporcionada. Se ofrece una variante complementaria en 8 bits (Xylolabs/GLM-4.7-Flash-MLX-8bit) para comparar fidelidad frente a tamano.

## Capacidades

- Generacion de texto autoregresiva y conversacion multimodal de texto (`text-generation`, `conversational` segun tags).
- Capacidades del modelo base GLM-4.7-Flash: no detalladas en la informacion disponible (no se confirma soporte de tool calling, agentes, vision ni thinking mode).
- Especificamente, la model card no documenta capacidades de razonamiento, codigo o matematicas mas alla de lo implicito en un LLM de proposito general del linaje GLM-4.
- Capacidades multilingues: no disponibles; los idiomas soportados no estan declarados.

## Casos de uso

- Ejecucion local de un LLM de la familia GLM en portatiles Apple Silicon: con 18,4 GB de pesos, cabe en un MacBook Pro de 36 GB de memoria unificada y permite trabajar con 32K de contexto sin GPU dedicada.
- Asistentes conversacionales privados en macOS: al ejecutarse con `mlx_lm.generate`, los datos no salen del equipo, útil para entornos con requisitos de confidencialidad.
- Prototipado de aplicaciones en Apple Silicon: integracion mediante la libreria mlx-lm en scripts Python o lineas de comandos para validar prompts y flujos conversacionales antes de pasar a un despliegue en servidor.
- Generacion de texto offline en Mac mini o Mac Studio para pipelines de documentacion, resumenes o clasificacion de texto en lotes.
- Evaluacion comparativa de cuantizacion: la modelo card ya publica metricas KL y top-1 frente a BF16, por lo que el modelo sirve como caso de estudio para medir la perdida de calidad de cuantizaciones 4-bit en MoE.
- Despliegue en investigacion de LLMs sobre hardware Apple: uso en laboratorios sin GPUs NVIDIA para experimentos de prompts, evaluacion de sesgos o estudios de contexto largo (32K).

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad frente a la referencia BF16 (divergencia KL media y acuerdo top-1 de token), no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.):

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit OBS | 18,38 GB | 0,058462 | 91,48 % | 0,062533 | 92,36 % |
| Xylolabs MLX 8-bit | 31,82 GB | 0,030652 | 93,69 % | 0,051276 | 94,25 % |

No se han publicado resultados de benchmarks de tareas estandar en la informacion disponible.

## Requisitos de hardware

- VRAM (memoria unificada) estimada: 18,38 GB de pesos en 4 bits; el autor indica que cabe en equipos con 36 GB de memoria unificada o superior.
- Hardware recomendado por el autor: MacBook Pro 36 GB, MacBook Pro/Mac mini 48 GB, MacBook Pro/Mac Studio 64 GB, Mac Studio 128 GB y Mac Studio Ultra 256 GB, todos con contexto de 32K.
- GPU compatibles: Apple Silicon (chips M con memoria unificada). No se ha documentado soporte para GPU NVIDIA/AMD en formato MLX.
- Opciones de despliegue: mlx-lm (`mlx_lm.generate --model Xylolabs/GLM-4.7-Flash-MLX-4bit --prompt "Hello"`). No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (KL/top-1) | Licencia | Formato |
|---|---:|---|---|---|---|
| Xylolabs/GLM-4.7-Flash-MLX-4bit | no disponible | 32K | KL 0,058 / top-1 91,48 % en WikiText-2 | MIT | MLX safetensors |
| Xylolabs/GLM-4.7-Flash-MLX-8bit | no disponible | no disponible | KL 0,031 / top-1 93,69 % en WikiText-2 | MIT (derivada) | MLX safetensors |
| zai-org/GLM-4.7-Flash (base BF16) | no disponible | no disponible | referencia | MIT | no disponible |

No hay en la informacion proporcionada datos sobre otros modelos comparables de la misma categoria; no disponible.

## Limitaciones y advertencias

- La cuantizacion a 4 bits introduce perdida de fidelidad medible: la KL frente a BF16 es de 0,058 en WikiText-2 y el acuerdo top-1 del 91,48 %, inferior al 8-bit (KL 0,031, top-1 93,69 %). Para tareas sensibles a errores de logit, considerar la variante 8-bit.
- El formato MLX solo es compatible con Apple Silicon y la libreria mlx-lm; no funciona en GPU NVIDIA/AMD ni en infraestructura Linux/CUDA sin conversion.
- El contexto de 32K documentado lleva asociado el requisito de memoria del equipo; con menos memoria disponible el contexto util se reduce.
- Idiomas soportados y sesgos no estan documentados en la informacion disponible; no puede confirmarse el rendimiento en espanol ni el sesgo del modelo.
- La licencia MIT permite uso comercial, pero el autor no incluya terminos adicionales ni garantias.
- El repositorio tiene 420 descargas y 0 likes en el momento de la consulta; es una cuantizacion comunitaria, no oficial de zai-org, sin soporte garantizado.
- Los parametros totales y activos no estan verificados ni publicados en la ficha, por lo que no se puede dimensionar el modelo MoE mas alla del tamaño de pesos en disco.

## Enlaces

- Hugging Face (4-bit): https://huggingface.co/Xylolabs/GLM-4.7-Flash-MLX-4bit
- Hugging Face (8-bit): https://huggingface.co/Xylolabs/GLM-4.7-Flash-MLX-8bit
- Modelo base: https://huggingface.co/zai-org/GLM-4.7-Flash
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/glm-4.7-flash-mlx-4bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- BENCHMARKS.md: https://huggingface.co/Xylolabs/GLM-4.7-Flash-MLX-4bit/blob/main/BENCHMARKS.md
- Repositorio Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
