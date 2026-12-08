# Xylolabs/Qwen3-4B-Instruct-2507-Tensix-BFP4

## Resumen

Qwen3-4B-Instruct-2507-Tensix-BFP4 es una cuantizacion del modelo Qwen3-4B-Instruct-2507 de Alibaba Qwen, adaptada especificamente para las NPU Tensix de Tenstorrent. El trabajo lo firma Xylolabs, que publica los pesos en formato block floating point (BFP4 y BFP8) empaquetados con su herramienta tensix-bfp-gptq, de modo que puedan cargarse directamente en hardware Tenstorrent mediante ttnn y tt-metal. El modelo base es un transformer causal de 4.411 millones de parametros (4.411.424.256 segun los safetensors), con 4.000 millones declarados por el autor y 3.600 millones sin contar embeddings.

La relevancia de esta ficha no esta en el modelo linguistico en si, sino en el formato de despliegue: es una de las pocas publicaciones que ofrece pesos ya cuantizados a bfloat4_b y bfloat8_b con verificacion de round-trip contra el BF16 original y con metricas de divergencia KL documentadas. Frente al BF16 de referencia, la variante BFP4 ocupa 2,822 GB empaquetados y presenta una KL media de 0,04267; la BFP8 ocupa 4,639 GB con una KL de 0,00092. Ambas se miden sobre 16.272 posiciones de texto en ingles y coreano, en formato plano y con plantilla de chat.

El modelo hereda las capacidades del Qwen3-4B-Instruct-2507 original: modo no-thinking, contexto largo de hasta 256K tokens, mejoras en instrucciones, razonamiento logico, matematicas, codigo y uso de herramientas. La licencia es Apache 2.0 tanto para el modelo base como para la cuantizacion. Esta ficha debe leerse como una opcion de inferencia en aceleradores Tenstorrent, no como un modelo nuevo con entrenamiento propio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (decoder-only), base Qwen3-4B-Instruct-2507 |
| Parametros totales | 4.411.424.256 (safetensors); 4.0B declarados por el autor, 3.6B sin embeddings |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256K tokens (heredado del modelo base) |
| Tipos de cuantizacion | BFP4 (bfloat4_b en atencion y MLP, resto bf16) y BFP8 (bfloat8_b en atencion y MLP, resto bf16) |
| Idiomas soportados | no disponible en la informacion proporcionada; el modelo base declara cobertura multilingue amplia |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, con metadatos JSON de cuantizacion (quant4.json) e indice de shards |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen3-4B-Instruct-2507: un transformer decoder-only causal de 4.000 millones de parametros, entrenado en dos fases (pretraining y post-training) por el equipo Qwen. Esta version 2507 corresponde al modo no-thinking del modelo y se presenta como una actualizacion del Qwen3-4B original, con mejoras en seguimiento de instrucciones, razonamiento, matematicas, ciencia, codigo y uso de herramientas, ademas de mayor cobertura de conocimiento en lenguas de cola larga.

Sobre esa base, Xylolabs aplica una cuantizacion de punto flotante por bloques (block floating point) orientada al formato nativo de las NPU Tensix. En la variante BFP4, las matrices de atencion y MLP se almacenan como bfloat4_b y el resto de pesos permanece en bf16; en BFP8 se usa bfloat8_b con la misma politica. El repositorio incluye las herramientas pack_tensix.py y verify_grid.py, que permiten empaquetar una matriz en ttnn, comprobar que el round-trip a torch reproduce exactamente los valores originales y verificar la rejilla de cuantizacion. No se documenta en la informacion disponible ningun reentrenamiento, destilacion ni ajuste fino adicional: es una conversion de pesos, no un modelo nuevo.

## Capacidades

- Generacion de texto y conversacion multi-turno con plantilla de chat compatible con transformers.
- Razonamiento logico, comprension lectora y tareas de conocimiento general y cientifico.
- Matematicas y resolucion de problemas cuantitativos, con mejoras declaradas frente al Qwen3-4B previo.
- Generacion y comprension de codigo, incluido uso de herramientas y function calling segun el modelo base.
- Comprension de contexto largo de hasta 256K tokens.
- Capacidades multilingues amplias y mejor cobertura de conocimiento en lenguas de cola larga (el modelo base lo declara; el repositorio no lista idiomas concretos).
- Modo no-thinking: el modelo responde sin las etiquetas think del modo razonamiento de Qwen3.
- Despliegue en hardware Tenstorrent Tensix mediante ttnn, tt-metal y tt-forge, con pesos ya empaquetados en bfloat4_b y bfloat8_b.
- Verificacion reproducible de la cuantizacion: round-trip exacto a torch y comprobacion de rejilla incluidas en el repo.

## Casos de uso

- Inferencia en aceleradores Tenstorrent: el caso principal. Los pesos estan empaquetados para cargarse directamente en una NPU Tensix con ttnn, evitando la conversion manual de cada matriz y aprovechando el formato bfloat4_b nativo del hardware.
- Despliegue en entornos con memoria limitada: la variante BFP4 ocupa 2,822 GB empaquetados frente al BF16 del modelo base, lo que permite alojar el modelo completo en un solo dispositivo de capacidad moderada y con un coste de calidad medido (KL media de 0,04267).
- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto de hasta 256K tokens, suficiente para hilos largos o historiales de tickets extensos, con la ventaja de ejecutarse en hardware de bajo consumo.
- Procesamiento de documentos largos: resumen, extraccion de entidades y respuesta sobre contratos, informes o expedientes que superan la ventana tipica de 8K-32K tokens, aprovechando la ventana de 256K.
- Generacion de codigo en pipelines internos: con soporte de tool calling y function calling heredado del base, puede integrarse en asistentes de IDE o en flujos de CI/CD para generar parches, tests o documentacion tecnica.
- Analisis de texto multilingue: el modelo base declara mejoras en lenguas de cola larga; util para clasificacion, traduccion asistida o extraccion de informacion en corpus con mezcla de idiomas.
- Prototipado e investigacion en cuantizacion: el repositorio incluye BENCHMARKS.md con la comparativa BFP4/BFP8 frente a BF16 y herramientas de verificacion, lo que lo convierte en una referencia practica para estudiar el impacto de BFP en calidad.
- Asistente local en estaciones de trabajo con acelerador Tenstorrent: al ser un modelo de 4B con licencia Apache 2.0, puede desplegarse en entornos on-premise sin dependencia de la nube.

## Benchmarks y rendimiento

La model card publica metricas de divergencia KL frente al BF16 del modelo base, no benchmarks de tareas (MMLU, HumanEval, GSM8K). La KL se calcula sobre 16.272 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), en formato plano y con plantilla de chat.

| Variante | Formatos | Tamano empaquetado (GB) | KL media vs BF16 |
|---|---|---|---|
| Xylolabs BFP4 | bfloat4_b en atencion y MLP, resto bf16 | 2,822 | 0,04267 |
| Xylolabs BFP8 | bfloat8_b en atencion y MLP, resto bf16 | 4,639 | 0,00092 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card remite a BENCHMARKS.md para la comparativa completa, pero su contenido no se incluye en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada: la variante BFP4 ocupa 2,822 GB empaquetados y la BFP8 4,639 GB; a ello hay que sumar el resto de pesos en bf16 y la cache KV, que crece con el contexto. Para 256K tokens la cache KV puede superar ampliamente el tamano de los pesos.
- GPU: el destino principal no es una GPU convencional, sino las NPU Tensix de Tenstorrent (tt-metal, ttnn, tt-forge). El ejemplo de la model card carga los pesos con transformers en dtype bfloat16 y device_map auto, por lo que tambien puede ejecutarse en GPU con memoria suficiente.
- GPU consumer: un modelo de 4B en bf16 requiere aproximadamente 8-9 GB de VRAM, por lo que cabe en tarjetas de 12 GB o mas (RTX 3060 12 GB, RTX 4070, RTX 4090). En BFP4 empaquetado el peso baja a 2,822 GB, pero el soporte de bfloat4_b fuera de Tensix no esta documentado en la informacion disponible.
- Despliegue: transformers (ejemplo oficial), ttnn/tt-metal para Tensix, tt-forge. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Almacenamiento: el repositorio completo ocupa 16,1 GB; conviene descargar solo la carpeta bfp4 o bfp8 con el filtro --include del ejemplo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Qwen3-4B-Instruct-2507-Tensix-BFP4 | 4,41B (4,0B declarados) | 256K | BFP4 y BFP8 para Tensix | Apache 2.0 | Hugging Face, 149 descargas |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4,0B | 256K | bf16 original | Apache 2.0 | Hugging Face, ampliamente usado |
| Otras cuantizaciones del mismo base (GPTQ, AWQ, GGUF) | 4,0B | 256K | 4-8 bits por peso | Apache 2.0 | Hugging Face |

La comparativa de rendimiento entre estas alternativas no esta disponible en la informacion proporcionada: solo se documenta la KL de las variantes BFP frente al BF16, sin datos de tareas que permitan situar el modelo frente a otras cuantizaciones del mismo base. La diferencia practica frente a GPTQ/AWQ/GGUF es el formato destino: BFP esta pensado para el pipeline ttnn de Tenstorrent, no para GPUs convencionales.

## Limitaciones y advertencias

- Es una cuantizacion, no un modelo nuevo: hereda los sesgos, alucinaciones y limitaciones del Qwen3-4B-Instruct-2507 original, que no se detallan en la informacion disponible.
- La variante BFP4 introduce una divergencia medible (KL media 0,04267), muy superior a la de BFP8 (0,00092); para tareas sensibles a la fidelidad conviene evaluar BFP8 o el BF16 original.
- La KL se midio solo sobre ingles y coreano; el comportamiento en castellano no esta verificado en la informacion proporcionada.
- El soporte de bfloat4_b y bfloat8_b esta ligado a ttnn y al hardware Tensix; fuera de ese ecosistema el formato puede no ser utilizable directamente.
- La ventana de 256K exige una cache KV muy grande; en la practica el contexto efectivo dependera de la memoria del dispositivo.
- El modelo es de 4B: su conocimiento factual y su rendimiento en razonamiento complejo son inferiores a modelos de mayor tamano, aunque no hay benchmarks en la informacion disponible para cuantificarlo.
- Licencia Apache 2.0 permite uso comercial, pero deben conservarse el LICENSE y el NOTICE con los cambios, y respetarse la atribucion de las herramientas tensix-bfp-gptq v0.1.0.
- El repositorio tiene muy poca traccion (149 descargas, 0 likes) y fue creado en noviembre de 2026; no hay evidencia de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Model card upstream del base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507/blob/cdbee75f17c01a7cc42f958dc650907174af0554/README.md
- Repositorio de codigo tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Herramientas de empaquetado y verificacion: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0/tools
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Qwen Chat: https://chat.qwen.ai
- Paper de referencia (arxiv:2505.09388): https://arxiv.org/abs/2505.09388
