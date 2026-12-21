# Xylolabs/Qwen3-4B-MLX-8bit

## Resumen

Xylolabs/Qwen3-4B-MLX-8bit es una cuantizacion a 8 bits del modelo Qwen/Qwen3-4B, publicada por Xylolabs y distribuida en formato MLX para su ejecucion en Apple Silicon mediante la libreria `mlx-lm`. El modelo base, desarrollado por el equipo Qwen de Alibaba, pertenece a la familia Qwen3, una generacion de modelos densos de proposito general orientados a razonamiento, generacion de texto y conversacion multilingue con modo de pensamiento activado por defecto.

La relevancia de esta ficha radica en que ofrece una alternativa de despliegue local en hardware Apple con una perdida de fidelidad muy baja respecto al modelo de referencia en BF16: segun la model card, la cuantizacion 8-bit alcanza un 97,88 % de acuerdo top-1 en WikiText-2 y un 98,56 % en el conjunto de chat, con una divergencia KL de 0,001937 y 0,001214 respectivamente. El repositorio ocupa 4,3 GB y declara una ventana de contexto de 32K en la tabla de recomendaciones por hardware.

El modelo se publica bajo licencia Apache 2.0, heredada de Qwen/Qwen3-4B, lo que facilita su uso comercial y su integracion en productos. No obstante, la informacion disponible sobre el modelo base es limitada: la model card no detalla parametros activos, composicion del dataset de entrenamiento ni resultados de benchmarks estandar como MMLU o HumanEval.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3; detalles no disponibles en la informacion proporcionada) |
| Parametros totales | No disponible (el recuento del repo no esta verificado; no se infiere del tamano de pesos) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32K (segun la tabla de recomendaciones por hardware de la model card) |
| Tipos de cuantizacion | 8-bit (MLX); la familia Xylolabs publica tambien variantes de 3, 4 y 6 bits |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria `mlx-lm`) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento a 8 bits del checkpoint Qwen/Qwen3-4B, realizada por Xylolabs y empaquetada en el formato nativo de MLX, la libreria de computacion tensorial de Apple para Apple Silicon. La model card no describe el algoritmo de cuantizacion empleado (por ejemplo, si se trata de cuantizacion de grupo con escalas por bloque o de una tecnica derivada de GPTQ, aunque el repositorio enlazado se denomina `tensix-bfp-gptq`), ni detalla la composicion del dataset de calibracion.

No se proporciona informacion sobre el entrenamiento del modelo base Qwen3-4B: numero de tokens, mezcla de datos, uso de RLHF, DPO u otras tecnicas de alineacion. Tampoco se documentan innovaciones tecnicas especificas de la cuantizacion mas alla de las metricas de fidelidad publicadas (KL y acuerdo top-1 frente a la referencia BF16 en WikiText-2, chat y un conjunto held-out).

## Capacidades

- Generacion de texto y conversacion multi-turno en el formato de chat de Qwen3.
- Modo de pensamiento activado por defecto: el modelo genera etiquetas think antes de responder; puede desactivarse pasando `--chat-template-config '{"enable_thinking": false}'` a `mlx_lm.generate`.
- Razonamiento y resolucion de problemas, segun la naturaleza del modelo base Qwen3.
- Generacion de codigo y matematicas: capacidades esperables del modelo base, aunque no se documentan resultados de benchmarks en la informacion disponible.
- Soporte de tool calling y function calling: no documentado en la model card proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision y audio: no soportados (el pipeline declarado es `text-generation`).

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede ejecutarse con `mlx_lm.chat` en Apple Silicon con memoria unificada, ofreciendo conversaciones multi-turno con un contexto de 32K tokens sin depender de servicios en la nube.
- Generacion de texto en aplicaciones de escritorio para macOS: integrable mediante `mlx-lm` en herramientas nativas que requieran inferencia local con baja latencia y sin conexion.
- Prototipado de agentes con razonamiento: el modo de pensamiento por defecto permite obtener cadenas de razonamiento antes de la respuesta final, util para tareas de planificacion y descomposicion de problemas en entornos de desarrollo.
- Evaluacion comparativa de cuantizaciones: la model card publica metricas de fidelidad (KL y top-1) frente a BF16 y frente a las variantes de 3, 4 y 6 bits, lo que permite elegir el equilibrio entre tamano y precision para un caso concreto.
- Educacion e investigacion: ejecucion local de un modelo de 4B en equipos Apple para experimentos de prompting, evaluacion de tecnicas de razonamiento o analisis de comportamiento del modo think sin coste de API.
- Generacion de codigo asistida en editores locales: el modelo base Qwen3 esta orientado a tareas de codigo; esta variante cuantizada permite autocompletado y explicacion de codigo en flujos de desarrollo sobre macOS.
- Procesamiento de documentos largos: con 32K tokens de contexto, es adecuado para resumen y extraccion de informacion en documentos de extension media ejecutados localmente.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de la cuantizacion frente a la referencia BF16 del modelo base:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 4,27 GB | 0,001937 | 97,88 % | 0,001214 | 98,56 % | 0,001736 | 97,89 % |
| Xylolabs MLX 6-bit | 3,366 GB | 0,004043 | 97,16 % | no disponible | no disponible | 0,003486 | 97,42 % |
| Xylolabs MLX 4-bit | 2,318 GB | 0,060429 | 89,18 % | 0,047676 | 92,04 % | 0,067858 | 88,93 % |
| Xylolabs MLX 3-bit | 2,039 GB | 0,157093 | 84,89 % | no disponible | no disponible | 0,138248 | 85,34 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 4,3 GB; la model card recomienda ejecutarlo en Apple Silicon con 128 GB, 256 GB o 512 GB de memoria unificada, con contexto de 32K.
- GPU recomendadas: exclusivamente Apple Silicon (M-series) con soporte de MLX; no se documenta ejecucion en GPU NVIDIA o AMD con esta variante.
- Compatibilidad con GPU de consumo: si, en equipos Apple con memoria unificada suficiente; no aplica a GPU NVIDIA de consumo porque el formato es MLX.
- Opciones de despliegue: `mlx-lm` (comandos `mlx_lm.generate` y `mlx_lm.chat`); no se documentan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Rendimiento documentado |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-MLX-8bit | No disponible (base Qwen3-4B) | 32K | MLX safetensors 8-bit | Apache 2.0 | KL 0,001937 en WikiText-2; 97,88 % top-1 |
| Xylolabs/Qwen3-4B-MLX-6bit | No disponible | No disponible | MLX 6-bit | Apache 2.0 | KL 0,004043; 97,16 % top-1 |
| Xylolabs/Qwen3-4B-MLX-4bit | No disponible | No disponible | MLX 4-bit | Apache 2.0 | KL 0,060429; 89,18 % top-1 |
| Qwen/Qwen3-4B (BF16) | 4B (segun nombre del modelo base) | No disponible en la informacion | safetensors BF16 | Apache 2.0 | Referencia BF16 de las metricas anteriores |

La comparativa se limita a variantes del mismo modelo base y a la referencia BF16, ya que no se dispone de datos de modelos alternativos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al heredar el comportamiento de Qwen3-4B, pueden aparecer los sesgos tipicos de modelos entrenados con datos web.
- Riesgo de alucinacion: no se documenta una evaluacion especifica; el modo de pensamiento por defecto no elimina el riesgo de respuestas incorrectas.
- Limitaciones de contexto e idioma: la model card indica 32K de contexto en la tabla de hardware, pero no detalla idiomas soportados ni comportamiento en contextos largos.
- Restricciones de licencia: Apache 2.0, igual que el modelo base; se permite uso comercial con atribucion y conservacion de avisos. Los cambios de la cuantizacion se listan en el fichero `NOTICE`.
- Caveat de produccion: la cuantizacion 8-bit introduce una divergencia KL pequena pero no nula (0,001937 en WikiText-2); para tareas sensibles a la precision exacta conviene validar frente al modelo BF16.
- Dependencia de plataforma: el formato MLX solo es ejecutable en Apple Silicon; no es portable a entornos Linux con GPU NVIDIA sin reconversion.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir el tamano de pesos ni los requisitos de VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3-4B-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Qwen3-4B-MLX-6bit
- Variante 3-bit: https://huggingface.co/Xylolabs/Qwen3-4B-MLX-3bit
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-4b-mlx-8bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio MLX: https://github.com/ml-explore/mlx
- Repositorio de cuantizacion (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
