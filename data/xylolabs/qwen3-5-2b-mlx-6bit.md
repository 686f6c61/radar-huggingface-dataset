# Xylolabs/Qwen3.5-2B-MLX-6bit

## Resumen

Qwen3.5-2B-MLX-6bit es una cuantizacion en formato MLX de 6 bits del modelo Qwen/Qwen3.5-2B, publicada por Xylolabs para su ejecucion en Apple Silicon. El modelo base, desarrollado por el equipo Qwen de Alibaba, es un modelo de lenguaje causal de 2.000 millones de parametros con un codificador de vision, disenado para prototipado, ajuste fino especifico de tarea e investigacion. Esta version cuantizada reduce el peso de 4 GB aproximados en BF16 a 1,530 GB manteniendo una fidelidad alta respecto al original.

La relevancia de esta ficha radica en que combina tres elementos poco habituales en un modelo de este tamano: una arquitectura hibrida que alterna Gated DeltaNet (atencion lineal) con atencion con compuertas, un contexto nativo de 262.144 tokens y capacidades multimodales de vision-lenguaje. Todo ello empaquetado en un formato que cabe holgadamente en la memoria unificada de un Mac moderno y se ejecuta con `mlx-lm`.

El modelo emplea una cuantizacion afin de 6 bits con grupo de 64, aplicada mediante OBS de dos pasadas con Hessiano completo y reconstruccion por bloques, con embeddings y cabeza LM en 8 bits y las RMSNorm en BF16. La licencia Apache 2.0 facilita su uso comercial y su integracion en productos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido causal con vision encoder: Gated DeltaNet (atencion lineal) + Gated Attention + FFN, layout 6 x (3 x (Gated DeltaNet -> FFN) -> 1 x (Gated Attention -> FFN)) |
| Parametros totales | 1.881.825.088 (2B nominales) |
| Parametros activos | no disponible (no es MoE en esta variante) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | 6 bits afin, grupo de 64 (esta version); disponibles 8, 6, 4 y 3 bits en el mismo repositorio de autor |
| Idiomas soportados | 201 idiomas y dialectos segun la model card del modelo base; lista concreta no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (`model.safetensors`), libreria `mlx` |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-2B es un transformer causal hibrido. La capa se compone de 24 bloques organizados en seis grupos, cada uno con tres subcapas de Gated DeltaNet seguidas de una subcapa de Gated Attention. La Gated DeltaNet usa 16 cabezas de atencion lineal para V y 16 para QK con dimension de cabeza 128; la Gated Attention usa 8 cabezas para Q y 2 para KV con dimension 256 y RoPE de 64 dimensiones. La dimension oculta es 2048, la FFN intermedia 6144 y el vocabulario de 248.320 tokens esta atado a la cabeza LM. El modelo incorpora un codificador de vision y se entreno con prediccion multi-token (MTP) en varios pasos.

El entrenamiento del modelo base incluye preentrenamiento y postentrenamiento, con entrenamiento de fusion temprana sobre tokens multimodales y RL escalado en entornos multiagente. La model card del modelo base menciona paridad con Qwen3 en razonamiento, codigo, agentes y comprension visual, y superacion de los modelos Qwen3-VL en esos benchmarks. Esta version de Xylolabs no reentrena el modelo: aplica cuantizacion post-entrenamiento con OBS de dos pasadas usando el Hessiano completo y reconstruccion por bloques, con embeddings y cabeza LM en 8 bits y RMSNorm en BF16.

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto muy largo (hasta 262.144 tokens).
- Razonamiento, matematicas y generacion de codigo, segun las capacidades declaradas del modelo base.
- Comprension visual: el modelo base integra un codificador de vision con fusion temprana de tokens multimodales.
- Capacidades de agente y razonamiento multi-paso, reforzadas mediante RL escalado en entornos multiagente.
- Soporte multilingue amplio: 201 idiomas y dialectos declarados por el autor del modelo base.
- Etiquetas think: el modelo base pertenece a la familia Qwen3.5, que emplea modo de razonamiento explicito; la model card de esta cuantizacion no detalla su comportamiento exacto.
- Soporte de tool calling / function calling: no confirmado de forma explicita en la informacion disponible para esta variante.

## Casos de uso

- Prototipado rapido en Mac: ejecutar el modelo con `mlx_lm.generate` para validar prompts, flujos conversacionales y formatos de salida antes de pasar a produccion, aprovechando que ocupa 1,530 GB y cabe en cualquier Mac con 8 GB o mas de memoria unificada.
- Asistente de documentacion tecnica: indexar manuales extensos y responder preguntas con el contexto de 262.144 tokens, sin necesidad de trocear el documento en fragmentos pequenos.
- Generacion de codigo en local: usar el modelo como autocompletado o generador de funciones en un IDE sobre Apple Silicon, con latencia baja gracias a la atencion lineal de Gated DeltaNet.
- Analisis de imagenes en flujos de trabajo: al incorporar codificador de vision, sirve para describir capturas, extraer texto de imagenes o responder preguntas sobre diagramas en herramientas de escritorio.
- Clasificacion y extraccion de informacion multilingue: procesar correos, tickets o resenas en varios idiomas y extraer entidades o categorias, aprovechando la cobertura de 201 idiomas del modelo base.
- Fine-tuning especifico de tarea: al ser un modelo de 2B con licencia Apache 2.0, es viable ajustarlo con LoRA sobre datos propios para dominios verticales (legal, sanitario, soporte interno) sin costes de licencia.
- Evaluacion comparativa de cuantizaciones: usar las variantes 8/6/4/3 bits del mismo autor para medir el impacto de la cuantizacion en la calidad de salida en un pipeline de investigacion.

## Benchmarks y rendimiento

La model card de Xylolabs publica metricas de fidelidad de la cuantizacion respecto al modelo BF16, no benchmarks de tarea (MMLU, HumanEval, GSM8K). Se reproducen a continuacion:

| Cuantizacion | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Chat KL | Chat top-1 (%) | Held-out KL | Held-out top-1 (%) | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 2,000 | 0,000400 | 98,77 | 0,000457 | 98,88 | 0,000563 | 98,22 | 5/7 |
| Xylolabs MLX 6-bit | 1,530 | 0,003406 | 95,65 | 0,003778 | 96,65 | 0,004244 | 95,57 | 6/7 |
| Xylolabs MLX 4-bit | 1,079 | 0,044418 | 87,91 | 0,044917 | 88,22 | 0,056776 | 86,12 | 6/7 |
| Xylolabs MLX 3-bit | 0,824 | 0,202989 | 75,69 | 0,234034 | 75,14 | 0,286883 | 69,39 | 6/7 |

La metrica KL mide la divergencia respecto a la distribucion del modelo BF16 (menor es mejor) y top-1 la coincidencia del token mas probable. La variante de 6 bits mantiene una coincidencia superior al 95 % en las tres suites, con un coste de almacenamiento de 6,48 bits por peso. No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada para inferencia: aproximadamente 1,6 GB para los pesos en 6 bits, mas overhead de activaciones y cache KV; en la practica, entre 2 y 3 GB para contextos moderados.
- Cabe en GPU de consumo: si, en cualquier Apple Silicon con 8 GB o mas de memoria unificada (M1, M2, M3, M4 y variantes Pro/Max/Ultra). No esta pensado para GPU NVIDIA en este formato.
- GPU recomendadas: no aplica; el formato MLX requiere Apple Silicon. Para NVIDIA habria que usar los pesos originales de Qwen/Qwen3.5-2B en Transformers, vLLM, SGLang o KTransformers.
- Opciones de despliegue: `mlx-lm` (recomendado por el autor), con comando `mlx_lm.generate`; tambien puede integrarse mediante la API de Python de `mlx-lm`. Para otros backends, usar el modelo base.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. La arquitectura hibrida con Gated DeltaNet reduce el coste de atencion en contextos largos, lo que deberia mejorar el throughput frente a un transformer denso equivalente, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-2B-MLX-6bit | 1,88 B | 262.144 | Apache 2.0 | MLX safetensors, 1,530 GB | Cuantizacion 6 bits con OBS; foco en Apple Silicon |
| Xylolabs/Qwen3.5-2B-MLX-8bit | 1,88 B | 262.144 | Apache 2.0 | MLX safetensors, 2,000 GB | Mayor fidelidad (KL 0,0004), mas memoria |
| Xylolabs/Qwen3.5-2B-MLX-4bit | 1,88 B | 262.144 | Apache 2.0 | MLX safetensors, 1,079 GB | Menor huella, top-1 cae a ~88 % |
| Qwen/Qwen3.5-2B (BF16) | 2 B | 262.144 | Apache 2.0 | Transformers, vLLM, SGLang | Referencia de calidad; requiere ~4 GB |

No se dispone de datos de benchmarks de tarea para comparar el rendimiento absoluto con modelos de otros fabricantes de tamano similar; la comparativa se limita a variantes de cuantizacion del mismo modelo base.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo base; al ser un modelo entrenado con datos web a gran escala, es probable que herede sesgos sociales y culturales, pero no se cuantifican.
- Riesgo de alucinacion inherente a los modelos de lenguaje de 2B; en tareas de hechos verificables conviene anadir recuperacion aumentada y validacion.
- El contexto nativo es de 262.144 tokens, pero el rendimiento efectivo en ventanas muy largas no se ha verificado en esta cuantizacion; la atencion lineal puede degradar la recuperacion exacta de informacion en posiciones lejanas.
- La lista concreta de idiomas soportados no esta disponible; la cifra de 201 idiomas procede de la model card del modelo base y no se ha validado en la version cuantizada.
- El formato MLX solo se ejecuta en Apple Silicon; no es portable a CUDA ni a CPU x86 sin conversion.
- La cuantizacion a 6 bits introduce una divergencia medible (KL 0,0034 en WikiText-2) respecto al BF16; para tareas sensibles a la precision conviene usar la variante de 8 bits o el modelo original.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos del modelo base Qwen3.5-2B por si el autor anade condiciones adicionales.
- El modelo esta pensado por el autor del modelo base para prototipado, ajuste fino e investigacion; no se declara como apto para produccion de alta exigencia sin evaluacion previa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-2B-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Variante 8 bits: https://huggingface.co/Xylolabs/Qwen3.5-2B-MLX-8bit
- Variante 4 bits: https://huggingface.co/Xylolabs/Qwen3.5-2B-MLX-4bit
- Variante 3 bits: https://huggingface.co/Xylolabs/Qwen3.5-2B-MLX-3bit
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Repositorio del autor (herramientas de cuantizacion): https://github.com/XylolabsInc/tensix-bfp-gptq
- Qwen Chat: https://chat.qwen.ai
