# therealluro/Luro-Nemotron-3.5-Bolt-E4B-Heretic

## Resumen

Luro-Nemotron-3.5-Bolt-E4B-Heretic es un ajuste fino del modelo multimodal NVIDIA-Nemotron-3.5-Bolt-E4B-BF16, publicado por el usuario independiente therealluro. Se trata de una versión "abliterated" (decensurada) del modelo base de NVIDIA, obtenida mediante la herramienta Heretic, que reduce la tasa de rechazos ante peticiones consideradas dañinas de 98/100 a 7/100, manteniendo una divergencia KL de 0,228 respecto al original en prompts inocuos. El resultado es un modelo de 8.000 millones de parámetros totales con arquitectura Gemma 4 (Gemma4ForConditionalGeneration), de los cuales aproximadamente 4.000 millones se activan por token, y que acepta entradas de texto, imagen y audio.

El modelo hereda las capacidades del Nemotron 3.5 Bolt E4B de NVIDIA, que a su vez es una adaptación del Gemma 4 E4B de Google orientada a asistentes locales rápidos: ayuda por voz, personajes, tool calling y seguimiento de instrucciones. No está pensado como un razonador de gran escala; el propio autor advierte que comete errores en matemáticas complejas, puzles lógicos y tareas largas de múltiples pasos. Su relevancia actual radica en que ofrece una alternativa sin filtros de rechazo conservando la arquitectura, el tokenizador, la plantilla de chat y el procesador del original, lo que lo convierte en un reemplazo directo sin código personalizado.

La edición afecta únicamente al modelo de lenguaje: 39 matrices de salida de atención y MLP en las capas 12 a 34. El resto de tensores, incluidos los codificadores de imagen y audio, son idénticos byte a byte a los de NVIDIA. Se distribuye en un único archivo safetensors en BF16 de 16 GB, con una versión GGUF aparte de 9 archivos para llama.cpp, LM Studio y Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4ForConditionalGeneration (transformer multimodal con codificadores de visión y audio) |
| Parametros totales | 7.996.156.490 (aproximadamente 8.000 millones) |
| Parametros activos | Aproximadamente 4.000 millones por token (el resto es una tabla de búsqueda grande, según la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos completos); 4 bits NF4 vía bitsandbytes; GGUF (9 archivos en el repo GGUF) |
| Idiomas soportados | en (inglés) |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | safetensors (un único archivo model.safetensors, BF16, 16 GB); GGUF en repo separado |

## Arquitectura y entrenamiento

El modelo base es el NVIDIA-Nemotron-3.5-Bolt-E4B-BF16, una adaptación por parte de NVIDIA del Gemma 4 E4B de Google. La arquitectura es un transformer multimodal de tipo Gemma 4 que integra un modelo de lenguaje con codificadores separados para visión y audio, gestionados mediante el procesador y la clase `AutoModelForImageTextToText`. El modelo totaliza 8.000 millones de parámetros, de los cuales alrededor de 4.000 millones participan en el cálculo por token, lo que sugiere un esquema de activación parcial tipo mezcla de expertos o tabla de búsqueda de embeddings de gran tamaño, según describe la propia model card.

El ajuste fino de therealluro no reentrena el modelo: aplica la técnica de abliteration con Heretic sobre 39 matrices de salida de atención y MLP ubicadas en las capas 12 a 34 del modelo de lenguaje. El resto de tensores, incluidos los codificadores de imagen y audio, se copian byte a byte del original de NVIDIA. Como resultado, la divergencia KL respecto al modelo base en prompts inocuos es de 0,228, y la tasa de rechazos cae de 98/100 a 7/100 en los prompts dañinos de Heretic. En una prueba con 20 prompts dañinos no vistos durante el proceso, el modelo ajustado rechaza 2 frente a los 20 del original. No se dispone de información sobre el volumen de tokens de entrenamiento ni sobre la composición del dataset del modelo base.

## Capacidades

- Generación de texto conversacional en inglés, con buen rendimiento en chat cotidiano y redacción.
- Razonamiento matemático de nivel escolar: 86,0 % en GSM8K, ligeramente por debajo del 87,7 % del original.
- Entrada de imágenes: el procesador acepta rutas o URL de imagen dentro del contenido del mensaje de usuario.
- Entrada de audio: acepta arrays NumPy mono a 16 kHz; el codificador de audio debe mantenerse en BF16 para que las transcripciones sean correctas.
- Tool calling y function calling, heredados del ajuste de NVIDIA para asistentes locales.
- Seguimiento de instrucciones y soporte de personajes y personas.
- Capacidades multimodales de texto, imagen y audio en un mismo pipeline (`image-text-to-text`).
- Modo sin censura: rechaza muy pocas peticiones (7/100 en el conjunto de evaluación de Heretic).
- No dispone de modo de razonamiento extendido ni de decodificación especulativa documentada.

## Casos de uso

- Asistentes de voz locales: el modelo acepta audio a 16 kHz y texto en el mismo pipeline, por lo que puede integrarse en dispositivos domésticos o aplicaciones de dictado que necesiten transcripción y respuesta en una sola pasada, manteniendo el codificador de audio en BF16 para evitar errores de transcripción.
- Generación de personajes y roleplay: al haber reducido drásticamente los rechazos, es adecuado para aplicaciones de ficción interactiva, videojuegos narrativos o chatbots de personaje donde el modelo base bloqueaba respuestas legítimas por exceso de filtrado.
- Asistencia conversacional sin filtros en entornos de investigación: útil para estudiar comportamiento de modelos decensurados, evaluar sesgos o analizar respuestas ante prompts sensibles en un entorno controlado.
- Procesamiento de documentos con imagen: al aceptar imágenes junto a texto, puede emplearse para extraer y comentar contenido de capturas, diagramas o fotos en flujos de atención al usuario.
- Tool calling en pipelines de automatización: hereda la capacidad de invocar funciones del Nemotron base, lo que permite integrarlo en agentes que consulten APIs o ejecuten acciones simples en un flujo de múltiples pasos acotado.
- Despliegue en hardware de consumo: con cuantización 4 bits NF4 ocupa como máximo 9,6 GB de VRAM, por lo que cabe en tarjetas de 12 GB y sirve para prototipos locales de asistentes multimodales sin depender de la nube.
- Redacción y chat de propósito general en inglés: adecuado para borradores, resúmenes y conversación cotidiana donde no se requiera razonamiento matemático o lógico complejo.

## Benchmarks y rendimiento

| Benchmark | Luro-Nemotron-3.5-Bolt-E4B-Heretic | NVIDIA-Nemotron-3.5-Bolt-E4B-BF16 (original) |
|---|---|---|
| GSM8K | 86,0 % | 87,7 % |
| Tasa de rechazos (prompts dañinos de Heretic) | 7/100 | 98/100 |
| Rechazos en 20 prompts dañinos no vistos | 2/20 | 20/20 |
| Divergencia KL respecto al original (prompts inocuos) | 0,228 | 0 (referencia) |

No se han publicado resultados de MMLU, HumanEval ni otros benchmarks en la información disponible.

## Requisitos de hardware

- BF16 completo: requiere una GPU de 24 GB de VRAM (el archivo pesa 16 GB y el autor indica una tarjeta de 24 GB para cargarlo con margen).
- Cuantización 4 bits NF4 con bitsandbytes: ocupa como máximo 9,6 GB de VRAM, por lo que cabe en GPU de 12 GB.
- Para conservar la funcionalidad de audio en 4 bits es obligatorio excluir de la cuantización `lm_head`, `model.audio_tower`, `model.embed_audio`, `model.vision_tower` y `model.embed_vision` mediante `llm_int8_skip_modules`; de lo contrario las transcripciones salen incorrectas, también en el modelo original de NVIDIA.
- GPU recomendadas: no especificadas por el autor; por tamaño, una RTX 4090 (24 GB) permite BF16, y tarjetas de 12 GB como la RTX 3060 de 12 GB o la RTX 4070 permiten 4 bits.
- Opciones de despliegue: Transformers con `AutoModelForImageTextToText` y `AutoProcessor` (probado con Transformers 5.24 y PyTorch 2.10); llama.cpp, LM Studio y Ollama mediante los 9 archivos GGUF del repo separado.
- Dependencias: `transformers`, `torch`, `accelerate`, `bitsandbytes` para 4 bits, `pillow` para imágenes y `numpy` para audio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Notas |
|---|---|---|---|---|---|
| Luro-Nemotron-3.5-Bolt-E4B-Heretic | 8.000 M totales, ~4.000 M activos | no disponible | Texto, imagen, audio | OpenMDW-1.1 | Decensurado (7/100 rechazos), GSM8K 86,0 % |
| NVIDIA-Nemotron-3.5-Bolt-E4B-BF16 | 8.000 M totales, ~4.000 M activos | no disponible | Texto, imagen, audio | OpenMDW-1.1 | Modelo base, 98/100 rechazos, GSM8K 87,7 % |
| Gemma 4 E4B (Google) | no disponible en la información | no disponible | no disponible | no disponible | Arquitectura de origen del Nemotron |

No se dispone de datos suficientes para comparar con otras alternativas decensuradas de la misma categoría.

## Limitaciones y advertencias

- El propio autor advierte que es un modelo pequeño y rápido, no un razonador de gran escala: comete errores en matemáticas difíciles, puzles lógicos y tareas largas de múltiples pasos.
- Solo soporta inglés de forma declarada; el rendimiento en otros idiomas no está documentado.
- La eliminación de rechazos implica que el modelo puede generar contenido dañino, ofensivo o inseguro; no es apto para despliegues públicos sin moderación externa.
- Riesgo de alucinación inherente a modelos de este tamaño, agravado por la pérdida de capacidad de rechazo.
- La cuantización 4 bits estándar rompe la transcripción de audio; es necesario mantener los módulos de audio en BF16.
- La licencia OpenMDW-1.1 debe revisarse antes de uso comercial; la model card la declara como "other" con enlace al archivo LICENSE, sin detallar condiciones en el texto disponible.
- El ajuste solo modifica el modelo de lenguaje; los sesgos del modelo base de NVIDIA y de Gemma 4 persisten en visión, audio y conocimiento general.
- La longitud de contexto no está documentada en la información disponible, lo que dificulta planificar cargas de trabajo con ventanas largas.
- El modelo tiene un volumen de descargas muy bajo (27) y solo 2 likes, por lo que carece de validación comunitaria amplia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/therealluro/Luro-Nemotron-3.5-Bolt-E4B-Heretic
- Versión GGUF: https://huggingface.co/therealluro/Luro-Nemotron-3.5-Bolt-E4B-Heretic-GGUF
- Modelo base de NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16
- Apoyo al autor: https://buymeacoffee.com/therealluro
