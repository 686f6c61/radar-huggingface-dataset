# Xylolabs/Qwen3-VL-4B-Instruct-MLX-8bit

## Resumen

Qwen3-VL-4B-Instruct-MLX-8bit es una cuantizacion en 8 bits del modelo multimodal Qwen3-VL-4B-Instruct de Qwen (Alibaba), preparada por Xylolabs especificamente para ejecutarse en Apple Silicon mediante el framework MLX. El modelo base es un modelo vision-lenguaje de 4.000 millones de parametros que procesa imagenes y texto de entrada para generar respuestas conversacionales, con una ventana de contexto de 32.000 tokens segun la tabla de hardware de la model card.

La relevancia de esta variante reside en que permite ejecutar un modelo multimodal de 4B en equipos Apple con 16 GB de memoria unificada o superior, manteniendo una fidelidad del 98,2 % en top-1 y una divergencia KL de 0,0023 frente a la referencia BF16 en WikiText-2. El repositorio ocupa 4,3 GB en disco y se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial y su integracion en aplicaciones locales de macOS.

La cuantizacion se ha realizado con el pipeline tensix-bfp-gptq de Xylolabs y se ofrece junto a variantes de 6, 4 y 3 bits para escenarios con restricciones de memoria. La libreria de ejecucion es `mlx` y el formato de pesos es safetensors cuantizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-lenguaje), familia Qwen3-VL |
| Parametros totales | 4B (modelo base Qwen3-VL-4B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32K tokens (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | 8 bits (esta variante); el autor publica tambien 6, 4 y 3 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors cuantizado (MLX), tamano de repo 4,3 GB |

## Arquitectura y entrenamiento

El modelo base Qwen3-VL-4B-Instruct pertenece a la familia Qwen3-VL de Qwen, con arquitectura transformer multimodal capaz de recibir imagenes y texto y generar texto. Esta variante concreta no ha sido reentrenada: es una cuantizacion post-entrenamiento en 8 bits del checkpoint `ebb281ec` de Qwen/Qwen3-VL-4B-Instruct, realizada por Xylolabs con su pipeline tensix-bfp-gptq y empaquetada para MLX.

La model card no detalla la composicion del dataset de entrenamiento del modelo base ni si hubo fases de RLHF o DPO. La informacion tecnica aportada por el autor se centra en la evaluacion de la cuantizacion: divergencia KL media y acuerdo top-1 frente a la referencia BF16 en WikiText-2, conversacion y prosa reservada, con valores de 0,002275 / 98,22 % en WikiText-2, 0,001722 / 98,20 % en chat y 0,003709 / 97,69 % en prosa reservada para la variante de 8 bits.

## Capacidades

- Generacion de texto conversacional a partir de entradas de imagen y texto (pipeline `image-text-to-text`).
- Comprension de imagenes y descripcion de contenido visual, al tratarse de un modelo de la familia Qwen3-VL.
- Razonamiento multimodal y respuesta a preguntas sobre imagenes.
- Generacion de codigo y texto tecnico (capacidad heredada del modelo base Qwen3-VL-4B-Instruct).
- Soporte multilingue: no disponible en la informacion proporcionada.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente local de vision en macOS: ejecutar el modelo con `mlx_lm.generate` en un MacBook Air o Mac mini de 16 GB para describir imagenes, extraer texto de capturas o responder preguntas sobre fotos sin enviar datos a la nube.
- Clasificacion y etiquetado de imagenes en pipelines de datos: usar el modelo como etiquetador automatico de un corpus de imagenes en un Mac Studio, aprovechando la ventana de 32K tokens para procesar lotes con contexto.
- Atencion al cliente con soporte visual: integrar el modelo en una aplicacion de soporte que reciba capturas de pantalla del usuario y genere respuestas guiadas, con la ventaja de que la inferencia ocurre en local.
- Prototipado rapido de aplicaciones multimodales: validar ideas de producto que combinan imagen y texto en un entorno de desarrollo con MLX antes de escalar a servidores con GPU.
- Analisis de documentos escaneados: procesar facturas, formularios o recibos fotografiados y generar resumenes estructurados en un flujo de trabajo de escritorio.
- Educacion y accesibilidad: generar descripciones alternativas de imagenes para personas con discapacidad visual en herramientas de escritorio, con latencia baja al ejecutarse en memoria unificada.
- Automatizacion de tareas de escritorio en macOS: combinar el modelo con scripts locales para interpretar el contenido de la pantalla y sugerir acciones, dado su soporte nativo en Apple Silicon.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de la cuantizacion frente a la referencia BF16 (no benchmarks de tareas como MMLU o HumanEval):

| Variante | Tamano (GB) | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX 8-bit (esta) | 4,274 | 0,002275 | 98,22 % | 0,001722 | 98,20 % | 0,003709 | 97,69 % |
| MLX 6-bit | 3,437 | 0,003875 | 97,84 % | 0,002506 | 97,84 % | 0,002732 | 97,43 % |
| MLX 4-bit | 2,318 | 0,056242 | 88,06 % | 0,054782 | 89,84 % | 0,057289 | 88,00 % |
| MLX 3-bit | 2,061 | 0,102170 | 87,72 % | 0,095687 | 88,61 % | 0,080917 | 86,22 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Memoria unificada: la model card indica compatibilidad con equipos Apple Silicon desde 16 GB (MacBook Air, Mac mini) hasta 256 GB (Mac Studio Ultra), siempre con contexto de 32K tokens.
- GPU recomendadas: no aplica GPU dedicada; el modelo esta pensado para Apple Silicon con MLX. No se proporcionan datos para A100, H100 ni RTX 4090.
- Cabe en consumer: si, en MacBook Air/Mac mini de 16 GB y superiores con memoria unificada.
- Opciones de despliegue: `mlx_lm.generate` (MLX), con guia en el Model Zoo de Xylolabs. No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta variante.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-VL-4B-Instruct-MLX-8bit | 4B | 32K | 8 bits MLX | Apache 2.0 | Hugging Face, MLX |
| Xylolabs/Qwen3-VL-4B-Instruct-MLX-6bit | 4B | 32K | 6 bits MLX | Apache 2.0 | Hugging Face, MLX |
| Xylolabs/Qwen3-VL-4B-Instruct-MLX-4bit | 4B | 32K | 4 bits MLX | Apache 2.0 | Hugging Face, MLX |
| Qwen/Qwen3-VL-4B-Instruct (BF16) | 4B | no disponible | sin cuantizar | Apache 2.0 | Hugging Face |

La comparativa se limita a variantes del mismo modelo base y a su version original BF16, ya que en la informacion disponible no se detallan otros modelos multimodales comparables.

## Limitaciones y advertencias

- La cuantizacion en 8 bits introduce una divergencia minima frente a BF16 (KL de 0,0023 en WikiText-2), pero no es identica al modelo original; para tareas sensibles a la precision conviene validar con la version BF16.
- El modelo esta empaquetado exclusivamente para MLX y Apple Silicon; no es directamente ejecutable en CUDA, vLLM o llama.cpp sin reconversion.
- No hay informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion especificos de esta variante; deben consultarse las limitaciones del modelo base Qwen3-VL-4B-Instruct.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar los terminos del modelo base Qwen3-VL-4B-Instruct por si anaden condiciones adicionales.
- La model card no documenta tool calling, agentes ni modo thinking; no asumir estas capacidades sin verificar en el modelo base.
- El autor recomienda las variantes de 4 y 3 bits solo para entornos con memoria limitada, dado el descenso de fidelidad (top-1 por debajo del 90 %).

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Variante 6-bit: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-MLX-6bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-MLX-4bit
- Variante 3-bit: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-MLX-3bit
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-vl-4b-instruct-mlx-8bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Pipeline de cuantizacion tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
