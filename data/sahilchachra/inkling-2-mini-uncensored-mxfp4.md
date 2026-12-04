# sahilchachra/Inkling-2-Mini-Uncensored-MXFP4

## Resumen

Inkling-2-Mini-Uncensored-MXFP4 es una cuantización en formato MXFP4 del modelo OpenUncensored/Inkling-2-Mini-Uncensored, una variante sin mecanismos de rechazo (refusals ablated) del Inkling-2-Mini de Thinking Machines. El modelo original es un transformer de mezcla de expertos (MoE) con 26.388.641.280 parámetros totales y aproximadamente 3.400 millones de parámetros activos, un decodificador con bucles (looped decoder) y capacidad de entrada de imágenes. Esta versión ha sido convertida específicamente para Apple Silicon mediante la librería mlx-vlm, con el objetivo de reducir el peso de los pesos de 19,53 GB (checkpoint nativo en NVFP4/MXFP8) a 14,75 GB, permitiendo su ejecución íntegra en un Mac de 24 GB de memoria unificada.

El trabajo de cuantización, publicado por el usuario sahilchachra, aplica MXFP4 (E2M1 con grupos de 32 y escalas E8M0) a todos los expertos enrutados (capas 0-23) y a determinadas matrices densas (atención q/k/v/r/gate, o_proj en capas 0-3, embedding de tokens y LM head). Se preservan en precisión original la torre de visión, los pesos del router, los controladores de bucle, las consultas de atención residual y cross-pass (FP32), todas las normas, las proyecciones de atención-sink y las 20 proyecciones de salida de atención (o_proj / wo_ud, capas 4-23) que OpenUncensored editó para eliminar los rechazos, manteniéndolas en BF16.

La relevancia de esta ficha radica en que documenta una conversión técnica reproducible (incluye convert.py) con validación explícita de errores de cuantización y comparación frente al checkpoint nativo, lo que permite evaluar el compromiso entre tamaño, fidelidad y velocidad en hardware de consumo Apple. No se dispone de datos de benchmarks estándar (MMLU, HumanEval, GSM8K) ni de información sobre idiomas soportados más allá de lo indicado en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con decodificador con bucles (looped decoder) y torre de visión |
| Parametros totales | 26.388.641.280 |
| Parametros activos | Aproximadamente 3.400 millones (3.4B active MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (E2M1, grupo 32, escalas E8M0); pesos sensibles en BF16 y FP32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX, 14 shards principales + 1 draft mtp.safetensors) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con un decodificador con bucles, lo que implica que ciertas capas se reutilizan en pasadas sucesivas para aumentar la profundidad efectiva sin incrementar proporcionalmente el número de parámetros. Cuenta con 26.388 millones de parámetros totales y unos 3.400 millones activos por token, e incorpora una torre de visión que permite la entrada de imágenes (pipeline image-text-to-text). El checkpoint nativo almacena los expertos en NVFP4 (capas 0-19, entrenados así) y MXFP8 (capas 20-23), lo que indica que el modelo original ya fue entrenado y distribuido con cuantización de precisión reducida en los expertos.

El proceso de cuantización de esta versión decodifica cada módulo cuantizado una sola vez a FP32 mediante el loader de mlx-vlm (códigos FP4 × escalas de bloque E4M3 × la escala externa FP32 por experto) y lo redondea directamente al formato destino MXFP4, sin paso intermedio de reconstrucción a BF16. Los expertos que ya estaban en el formato destino se copian bit a bit. La conversión se realiza de forma streaming módulo a módulo con un pico de memoria de aproximadamente 9 GB, usando el script convert.py incluido en el repositorio. El error relativo medio introducido es de 0,122 para matrices densas MXFP4 (n=126), 0,122 para expertos MXFP8→MXFP4 (n=12) y 0,118 para expertos NVFP4→MXFP4 (n=60). No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generación de texto y razonamiento multi-paso, incluyendo modo de pensamiento (thinking mode) con etiquetas think, según se deduce de la validación con presupuesto de tokens agotado durante el razonamiento.
- Razonamiento matemático: resuelve problemas aritméticos y de palabras (por ejemplo, 17×19 = 323 y un problema de tipo rate con resultado 72).
- Generación de código: produce funciones como is_prime y razona sobre ellas.
- Comprensión de imágenes: pipeline image-text-to-text con torre de visión; identifica formas y colores sintéticos (círculo rojo, cuadrado azul).
- Capacidades multilingües limitadas: se ha validado traducción inglés→francés; no hay lista oficial de idiomas.
- Recuperación de información en contexto: localiza un código dentro de un prompt de 1645 tokens.
- Variante sin rechazos: el modelo base ha sido editado para eliminar respuestas de rechazo (refusals ablated), lo que afecta a su comportamiento ante peticiones sensibles.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon: el modelo cabe íntegramente en un Mac de 24 GB (14,4 GiB cargados en LM Studio) y de forma holgada en 32 GB o más, lo que permite ejecutar un MoE de 26B con visión sin GPU dedicada. Adecuado para desarrolladores que trabajan en portátiles Mac y necesitan privacidad de datos.
- Prototipado de asistentes multimodales: al aceptar image-text-to-text, se puede usar para describir imágenes, responder preguntas sobre capturas o clasificar contenido visual en flujos de trabajo locales, con la ventaja de no requerir conexión a la nube.
- Razonamiento matemático y educativo: la validación muestra resolución de problemas aritméticos y de palabras; puede integrarse en herramientas de tutoría o generación de ejercicios resueltos con verificación paso a paso.
- Generación de código asistida en local: produce funciones y razona sobre ellas; útil en entornos de desarrollo con requisitos de confidencialidad, aunque el presupuesto de tokens debe configurarse con margen para el bloque de pensamiento.
- Traducción y tareas multilingües ligeras: se ha validado inglés→francés; puede emplearse en pipelines de traducción de documentos cortos o preprocesamiento de texto en varios idiomas, con la cautela de que no hay lista oficial de idiomas.
- Investigación sobre cuantización y fidelidad: el repositorio incluye convert.py, verification.json y validation.json, lo que lo convierte en un caso de estudio reproducible para medir el impacto de MXFP4 frente a NVFP4/MXFP8 en un MoE con decodificador con bucles.
- Experimentación con modelos sin rechazos: para investigadores que estudian el comportamiento de modelos con refusals ablated en tareas de generación libre, siempre dentro de los límites legales y éticos aplicables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card incluye una validación de regresión con 9 prompts de texto y 2 de visión, con decodificación greedy y comparación frente al checkpoint nativo:

| Modelo | Pesos (GB) | Tareas texto | Visión | Acuerdo top-1 vs nativo | KL vs nativo (top-20) | NLL de la continuación nativa | Salidas greedy idénticas |
|---|---:|---:|---:|---:|---:|---:|---:|
| Nativo NVFP4/MXFP8 (fuente) | 19,53 | 9/9 | 2/2 | 0,988 | 0 | 0,229 | – |
| MXFP4 | 14,75 | 9/9 | 2/2 | 0,962 | 0,0288 | 0,252 | 1/9 |
| MXFP4-Mixed | 17,50 | 9/9 | 2/2 | 0,972 | 0,0186 | 0,247 | 1/9 |
| MXFP8 | 27,70 | 9/9 | 2/2 | 0,983 | 0,0046 | 0,230 | 1/9 |

La validación se ejecutó en un M5 Pro (24 GB) mediante offload de expertos a SSD de mlx-vlm (caché de 2,5 GB). La velocidad con offload fue de 4,6 tok/s en decodificación (nativo: 3,5 tok/s), limitada por el paginado de expertos desde SSD y no representativa de la velocidad con el modelo completamente residente. El alcance es una comprobación de regresión pequeña, no un benchmark: no cubre MMLU, contexto largo (>2k tokens), múltiples imágenes ni borrador especulativo.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 14,75 GB de pesos principales más 0,64 GB del draft (mtp.safetensors); en LM Studio se cargan 14,4 GiB en un Mac de 24 GB, con poco margen para otras aplicaciones o contextos largos.
- Apple Silicon: funciona íntegramente residente en un Mac de 24 GB; cómodo en 32 GB o más; en 16 GB es necesario usar offload de expertos.
- GPU dedicadas: no se proporcionan requisitos para A100, H100 o RTX 4090; el formato MLX está orientado a Apple Silicon y no es directamente compatible con CUDA.
- Despliegue: mlx-vlm (versión 0.8.1, commit 91b37cd), MLX 0.32.4, transformers 5.16.1 y LM Studio. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 4,6 tok/s en decodificación con offload de expertos a SSD en un M5 Pro de 24 GB; no se dispone de cifras para ejecución completamente residente.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Pesos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Uncensored-MXFP4 (esta ficha) | 26,4B / ~3,4B | no disponible | 14,75 GB | Apache 2.0 | Hugging Face (MLX) |
| Inkling-2-Mini-Uncensored (nativo NVFP4/MXFP8) | 26,4B / ~3,4B | no disponible | 19,53 GB | Apache 2.0 | Hugging Face |
| Inkling-2-Mini (Thinking Machines) | 26,4B / ~3,4B | no disponible | no disponible | no disponible | Hugging Face |
| MXFP8 (misma familia, cuantización alternativa) | 26,4B / ~3,4B | no disponible | 27,70 GB | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks estándar para comparar el rendimiento frente a modelos de otras familias con tamaño similar; la comparación disponible se limita a las variantes de cuantización de la misma familia.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al ser una variante sin rechazos, puede generar contenido sesgado u ofensivo sin filtros.
- Riesgo de alucinación: no cuantificado; la validación se limita a 11 prompts y no evalúa factualidad a escala.
- Limitaciones de contexto e idioma: no se especifica la longitud de contexto ni la lista de idiomas; la validación no cubre contextos superiores a 2k tokens ni pruebas multi-imagen.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base ha sido modificado para eliminar rechazos, lo que puede implicar riesgos legales y de cumplimiento según la jurisdicción y el caso de uso.
- Compatibilidad: el formato MLX y la librería mlx-vlm limitan su uso a Apple Silicon; no es desplegable directamente en CUDA, vLLM, llama.cpp o TGI.
- Memoria: en un Mac de 16 GB requiere offload de expertos a SSD, con velocidad muy reducida (4,6 tok/s medidos en 24 GB con offload); en 24 GB el margen para otras aplicaciones y contextos largos es escaso.
- Presupuesto de tokens: en modo de pensamiento, el modelo puede agotar el límite de generación antes de emitir una respuesta final (observado en 2 de 9 prompts de texto con un límite de 160 tokens).
- Validación limitada: los resultados de fidelidad proceden de una comprobación de regresión pequeña, no de un benchmark; el acuerdo top-1 de 0,962 frente al nativo indica cierta divergencia en la decodificación greedy (solo 1 de 9 salidas idénticas).

## Enlaces

- Hugging Face (esta versión): https://huggingface.co/sahilchachra/Inkling-2-Mini-Uncensored-MXFP4
- Modelo base sin cuantizar: https://huggingface.co/OpenUncensored/Inkling-2-Mini-Uncensored
- Modelo original de Thinking Machines: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Anuncio de Thinking Machines: https://thinkingmachines.ai/news/inkling-2-mini/
- Repositorio mlx-vlm (commit usado): https://github.com/Neywa-Labs/mlx-vlm/tree/91b37cd5c5d02282d1101e6d1fcfd199636a912c
