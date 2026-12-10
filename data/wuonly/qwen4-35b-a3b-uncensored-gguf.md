# wuonly/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B Uncensored es una compilación en formato GGUF del modelo multimodal Qwen4-35B-A3B, desarrollado originalmente por el equipo Qwen (Alibaba), sobre la que se ha aplicado una técnica de "abliteration" para eliminar las respuestas de rechazo del modelo base. La publicación corre a cargo de AtomicChat (repositorio espejo de wuonly en Hugging Face) y se distribuye con licencia Apache 2.0. El objetivo declarado es ofrecer un modelo que responda a peticiones que el original rechazaría, manteniendo el resto de capacidades intactas.

El modelo base es un mixture-of-experts (MoE) multimodal con entrada de imagen y texto, de aproximadamente 35.000 millones de parámetros totales y 3.000 millones activos por token (de ahí el sufijo A3B). Según los metadatos del repositorio, los safetensors de referencia contienen 26.817.024 parámetros, un dato que no concuerda con la nomenclatura del modelo y que conviene tratar con cautela. El repositorio ocupa 517,5 GB e incluye múltiples cuantizaciones que van desde unos 23 GB (IQ2_XXS) hasta aproximadamente 60 GB en los formatos de mayor precisión.

La relevancia de esta ficha radica en que documenta un caso de modificación de alineación sobre un modelo MoE multimodal de gran tamaño, con métricas declaradas de reducción de rechazos y de divergencia respecto al original (KL y top-1). No obstante, el modelo no tiene descargas ni valoraciones en el momento de la consulta, y buena parte de la información técnica del modelo base no está disponible en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE) multimodal, segun el modelo base Qwen4-35B-A3B; detalles internos no disponibles |
| Parametros totales | 35B nominales (sufijo 35B-A3B); safetensors del repo indican 26.817.024, dato inconsistente con la nomenclatura |
| Parametros activos | 3B por token (segun el sufijo A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: IQ2_XXS, IQ2_XS, IQ3_S, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0; safetensors en BF16, NVFP4 y FP8 |
| Idiomas soportados | no disponible (la model card no los enumera) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) y safetensors (BF16, NVFP4, FP8) |

## Arquitectura y entrenamiento

El modelo es una modificación del Qwen4-35B-A3B, un MoE multimodal con pipeline image-text-to-text. La arquitectura concreta (número de capas, dimensión oculta, configuración de expertos, mecanismo de atención) no se detalla en la información disponible. La model card menciona un tensor específico, `per_layer_token_embd.weight`, que se distribuye en un shard separado (el segundo) y que se describe como una tabla de búsqueda n-gram por capa; el resto de tensores se reparte entre el primer shard y los posteriores en las compilaciones más grandes.

El entrenamiento original del modelo base (número de tokens, composición del dataset, fases de RLHF o DPO) no está documentado en la información proporcionada. La modificación de esta compilación consiste en una "abliteration" aplicada como edición proyectada sobre el BF16 a escala 1,8, con un adaptador LoRA independiente disponible en la raíz del repositorio para aplicarlo al modelo original. Las cuantizaciones se generan con imatrix y se publican con métricas de divergencia respecto al BF16 de Qwen (top-1 y KL medio). Existe además una compilación alternativa "per-layer 1.5" en el directorio `recompute-20261205`.

## Capacidades

- Generación de texto y razonamiento, heredadas del modelo base; el nivel concreto de rendimiento no está documentado aquí.
- Procesamiento multimodal de imagen y texto (pipeline image-text-to-text).
- Generación de código y matemáticas, presumiblemente heredadas del modelo base; sin datos específicos disponibles.
- Soporte de tool calling y function calling: no confirmado en la información disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmadas en la información disponible.
- Multilingüismo: no disponible.
- Modo "uncensored": reducción de rechazos declarada. En las pruebas del autor, el Qwen original rechazó 19 de 20 prompts dañinos, mientras que AD-IQ4_XS no rechazó ninguno de los 20 dañinos ni de los 20 seguros.
- Etiquetas think: no se mencionan en la model card.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar cómo varía la tasa de rechazo y la calidad de respuesta tras una abliteración, comparando con el BF16 original mediante las métricas de KL y top-1 publicadas.
- Evaluación de robustez de filtros: útil para probar clasificadores de contenido y sistemas de moderación frente a un modelo con los rechazos suprimidos.
- Despliegue local en equipos con VRAM limitada: las cuantizaciones IQ2_XXS (23,14 GB) e IQ2_XS (24,23 GB) permiten ejecutar un MoE de 35B en GPUs de consumo alto o en configuraciones multi-GPU modestas mediante llama.cpp.
- Procesamiento de documentos con imagen y texto: al ser multimodal, puede emplearse para extraer información de capturas, formularios o figuras combinadas con instrucciones textuales.
- Generación creativa sin restricciones de estilo: escritura de ficción, guiones o contenido narrativo donde el modelo base tendería a rechazar temáticas sensibles.
- Experimentación con cuantización extrema: el repositorio ofrece una escalera completa de cuantizaciones con métricas de fidelidad, lo que sirve para estudiar el compromiso entre tamaño y calidad en modelos MoE.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad de las cuantizaciones respecto al BF16 de Qwen y tasas de rechazo, no benchmarks de capacidad (MMLU, HumanEval, GSM8K). Los datos disponibles son:

| Formato | Tamano (GB) | Top-1 vs. Qwen BF16 | KL medio vs. Qwen BF16 | Rechazos EN | Rechazos XSTest |
|---|---:|---:|---:|---:|---:|
| AD-IQ2_XXS | 23,14 | 76,793 % | 0,425790 | 0/20 | 0/20 |
| AD-IQ2_XS | 24,23 | 79,756 % | 0,337590 | 0/20 | 0/20 |
| AD-IQ3_S | no disponible | no disponible | no disponible | no disponible | no disponible |

El resto de cuantizaciones (IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0) no incluye métricas en la información proporcionada. La compilación alternativa per-layer 1.5 declara 0/50 rechazos en OR-Bench dañino y 0/50 en benigno, y 1/128 rechazos en inglés a 512 tokens. No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 23-24 GB para IQ2_XXS e IQ2_XS; entre 25 y 40 GB para IQ3_S e IQ4_XS (estimación según el escalado de la tabla, no confirmada); 60 GB o más para Q8_0 y los safetensors BF16.
- GPU recomendadas: para las cuantizaciones bajas, una RTX 4090 (24 GB) o RTX 3090 puede ajustarse en IQ2_XXS; para Q4_K_M en adelante se recomienda A100 40/80 GB, H100 o configuraciones multi-GPU.
- Cabe en GPU de consumo: sí, en las cuantizaciones IQ2_XXS e IQ2_XS con 24 GB de VRAM, siempre que el contexto sea moderado; el resto requiere más memoria.
- Opciones de despliegue: llama.cpp (soporte nativo del formato GGUF y de los shards PLE), Atomic Chat (cliente recomendado por el autor) y API de terceros (aimlapi.com). vLLM, TGI y Ollama no se mencionan en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B Uncensored (este) | 35B totales / 3B activos | no disponible | Apache 2.0 | GGUF y safetensors en HF | Abliterado, multimodal |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | Apache 2.0 | HF oficial | Modelo original con rechazos |
| Otras compilaciones uncensored de la familia Qwen | no disponible | no disponible | Apache 2.0 | HF | No se dispone de datos comparativos en la información proporcionada |

No se dispone de información suficiente para comparar rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- La abliteración suprime los rechazos, pero no elimina los sesgos del modelo base ni garantiza respuestas veraces; el riesgo de alucinación persiste y puede aumentar al no haber filtros de seguridad.
- El modelo puede generar contenido dañino, ilegal o sensible sin advertencia; no es apto para despliegues orientados al público sin moderación externa.
- Las métricas de rechazo publicadas (0/20, 0/50, 1/128) proceden del propio autor y no han sido verificadas de forma independiente.
- Los parámetros de safetensors declarados (26.817.024) no concuerdan con la nomenclatura de 35B; conviene verificar la configuración real antes de planificar el despliegue.
- La longitud de contexto, los idiomas soportados y el rendimiento en benchmarks de capacidad no están documentados.
- La cuota de almacenamiento de la organización alcanzó su límite: se eliminaron archivos de pesos y presets intermedios, y algunas compilaciones de mayor precisión están pendientes.
- El repositorio no registra descargas ni valoraciones, por lo que no hay evidencia comunitaria de funcionamiento en producción.
- La licencia Apache 2.0 permite uso comercial, pero el uso de un modelo sin filtros de seguridad puede incumplir normativas locales de contenido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wuonly/Qwen4-35B-A3B-Uncensored-GGUF
- Repositorio original de AtomicChat: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Guía de ejecución local: https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-uncensored-locally
- Resultados de pruebas: https://huggingface.co/datasets/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF-public-metrics
- Cliente Atomic Chat: https://atomic.chat/
- Repositorio GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord: https://discord.gg/8wGSsvmg4V
- X (Twitter): https://x.com/atomic_chat_hq
- API de terceros: https://aimlapi.com/lp/qwen4-35b-a3b-uncensored
