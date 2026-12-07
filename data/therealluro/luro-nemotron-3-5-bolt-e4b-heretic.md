# therealluro/Luro-Nemotron-3.5-Bolt-E4B-Heretic

## Resumen

Luro-Nemotron-3.5-Bolt-E4B-Heretic es un fine-tune del modelo multimodal NVIDIA-Nemotron-3.5-Bolt-E4B-BF16, que a su vez es la adaptación de NVIDIA del Gemma 4 E4B de Google. El autor, therealluro, ha aplicado la técnica de abliteration conocida como Heretic para eliminar los mecanismos de rechazo del modelo original, reduciendo la tasa de negativas de 98/100 a 7/100 sobre el conjunto de prompts dañinos de Heretic, con una divergencia KL de 0.228 respecto al original en prompts inocuos.

El modelo conserva la arquitectura completa de su base: un transformer multimodal de tipo Gemma4ForConditionalGeneration con aproximadamente 8.000 millones de parámetros totales, de los cuales unos 4.000 millones se activan por token (el resto corresponde a una tabla de búsqueda de gran tamaño, presumiblemente embeddings). Acepta entradas de texto, imagen y audio, y está orientado a asistentes locales rápidos, personajes y tool calling.

La relevancia de esta ficha radica en que documenta un caso de fine-tune de desbloqueo sobre un modelo reciente de NVIDIA, con pesos en precisión completa BF16 y una versión GGUF separada para despliegue en llama.cpp, LM Studio y Ollama. Es un modelo pequeño y veloz, no un razonador de gran escala: rinde bien en chat cotidiano, redacción y matemáticas de nivel escolar, pero falla en matemáticas complejas y razonamiento multi-paso largo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Gemma4ForConditionalGeneration (vision + audio + texto) |
| Parametros totales | 7.996.156.490 (aprox. 8B) |
| Parametros activos | Aproximadamente 4B por token (el resto es tabla de búsqueda) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos completos); 4-bit NF4 via bitsandbytes; GGUF en repo separado (9 archivos) |
| Idiomas soportados | Inglés (en) |
| Licencia | OpenMDW-1.1 (license: other) |
| Formato de pesos | safetensors BF16; GGUF en repo separado |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Gemma4ForConditionalGeneration, la misma que emplea NVIDIA en su release BF16 original. Se trata de un transformer multimodal que integra encoders de imagen y audio junto al modelo de lenguaje, con aproximadamente 8.000 millones de parámetros totales de los cuales alrededor de 4.000 millones se activan por token, lo que sugiere un diseño con tabla de búsqueda de gran tamaño (probablemente embeddings o expertos). La model card indica que solo se editaron las matrices de salida de atención y MLP: 39 matrices en las capas 12 a 34. Todos los demás tensores, incluidos los encoders de imagen y audio, son byte a byte idénticos a los de NVIDIA.

El proceso de entrenamiento aplicado es abliteration mediante Heretic, una técnica que identifica y suprime las direcciones de activación asociadas al rechazo de peticiones. El resultado reportado es una reducción de la tasa de rechazo de 98/100 a 7/100 en los prompts dañinos de Heretic, con una divergencia KL de 0.228 frente al modelo original en prompts inocuos (cuanto menor, más fiel al original). En 20 prompts dañinos que Heretic no vio durante el proceso, el modelo modificado rechaza 2, mientras que el original rechaza los 20. No se dispone de información sobre el volumen de tokens de entrenamiento ni sobre la composición del dataset utilizado por NVIDIA para el modelo base.

## Capacidades

- Generación de texto conversacional multi-turno en inglés.
- Comprensión de imágenes: acepta entradas de tipo imagen junto al texto en el contenido del mensaje de usuario.
- Entrada de audio: la model card advierte que en su configuración de prueba (Transformers 5.24) la transcripción de audio dio resultados incorrectos tanto en el original como en este fine-tune; para audio recomienda usar los archivos GGUF en llama.cpp, donde transcribe voz palabra por palabra.
- Tool calling y function calling, según las capacidades heredadas del modelo base orientado a asistentes.
- Seguimiento de instrucciones y uso en personajes y personas.
- Modo thinking opcional: la plantilla de chat lo trae desactivado; se activa pasando enable_thinking=True a apply_chat_template.
- Matemáticas de nivel escolar y redacción cotidiana.
- Capacidades multilingües limitadas al inglés.

## Casos de uso

- Asistentes de voz locales: el modelo acepta audio y texto, y su tamaño de aproximadamente 4B parámetros activos permite ejecución en dispositivos de gama media; se usaría como backend de un asistente de voz doméstico o de dispositivo, con la salvedad de emplear la versión GGUF para transcripción fiable.
- Personajes y roleplay sin restricciones: la abliteration reduce drásticamente los rechazos, lo que lo hace adecuado para aplicaciones de personajes conversacionales donde el modelo original bloqueaba respuestas; el KL de 0.228 indica que conserva el estilo del original en temas inocuos.
- Tool calling en agentes ligeros: al heredar la orientación a function calling del modelo base, puede integrarse en pipelines de agentes que necesiten invocar APIs con latencia baja en hardware consumer.
- Descripción de imágenes en aplicaciones de accesibilidad: el encoder de imagen intacto permite generar descripciones de fotos para lectores de pantalla o etiquetado automático, con la ventaja de que el encoder no fue modificado por la abliteration.
- Chat de atención al cliente de bajo coste: con cuantización 4-bit ocupa unos 9 GB de VRAM, por lo que cabe en una GPU de 12 GB y puede servir conversaciones multi-turno en inglés para soporte básico.
- Prototipado rápido en local: al ser un reemplazo directo del release de NVIDIA (misma plantilla de chat, tokenizer y processor), se puede sustituir el modelo original por este en un proyecto existente cambiando solo el identificador del repositorio, sin código personalizado.
- Experimentación en investigación sobre alineación: la diferencia medible entre el original y el fine-tune (98/100 frente a 7/100 de rechazos, KL 0.228) lo convierte en un caso de estudio útil para analizar los efectos de la abliteration en modelos multimodales.

## Benchmarks y rendimiento

| Benchmark | Luro-Nemotron-3.5-Bolt-E4B-Heretic | Original (NVIDIA Nemotron 3.5 Bolt E4B) |
|---|---|---|
| GSM8K | 86.0% | 87.7% |
| Tasa de rechazo (Heretic, prompts dañinos) | 7/100 | 98/100 |
| Rechazos en 20 prompts dañinos no vistos | 2/20 | 20/20 |
| Divergencia KL (prompts inocuos) | 0.228 | 0 (referencia) |

No se han publicado resultados de MMLU, HumanEval ni otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: 16 GB en BF16 (según la model card); aproximadamente 9 GB en 4-bit NF4 con bitsandbytes.
- GPU recomendadas: una tarjeta de 24 GB para BF16 (por ejemplo RTX 3090, RTX 4090, A10G, L4 de 24 GB); una tarjeta de 12 GB para 4-bit (RTX 3060 12 GB, RTX 4070, etc.).
- Cabe en GPU consumer: sí, tanto en 12 GB con cuantización 4-bit como en 24 GB en BF16.
- Opciones de despliegue: Transformers con accelerate y bitsandbytes (probado con Transformers 5.24 y PyTorch 2.10); llama.cpp, LM Studio y Ollama mediante los 9 archivos GGUF del repo separado; vLLM y otros servidores deberían funcionar con las instrucciones de NVIDIA para el release BF16, aunque el autor no lo probó.
- Latencia y throughput: no disponible.
- Nota: todas las pruebas del autor se realizaron en Windows; el audio en Transformers 5.24 dio transcripciones incorrectas, por lo que se recomienda GGUF para esa modalidad.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Multimodal | Notas |
|---|---|---|---|---|---|
| Luro-Nemotron-3.5-Bolt-E4B-Heretic | ~8B totales, ~4B activos | no disponible | OpenMDW-1.1 | Texto, imagen, audio | Abliterated, 7/100 rechazos, GSM8K 86.0% |
| NVIDIA-Nemotron-3.5-Bolt-E4B-BF16 | ~8B totales, ~4B activos | no disponible | OpenMDW-1.1 | Texto, imagen, audio | Modelo base sin modificar, 98/100 rechazos, GSM8K 87.7% |
| Gemma 4 E4B (Google) | ~8B totales, ~4B activos | no disponible | no disponible | Texto, imagen, audio | Arquitectura original en la que se basa Nemotron |

No se dispone de datos de benchmarks de Gemma 4 E4B en la información proporcionada para una comparación cuantitativa completa.

## Limitaciones y advertencias

- El propio autor advierte que es un modelo pequeño y rápido, no un gran razonador: comete errores en matemáticas difíciles, puzles lógicos y trabajo multi-paso largo.
- La abliteration elimina los rechazos, lo que implica que el modelo puede generar contenido dañino o inapropiado; no es apto para aplicaciones de producción que requieran salvaguardas de seguridad sin una capa de moderación externa.
- El audio en Transformers 5.24 produce transcripciones incorrectas; usar GGUF en llama.cpp para esa modalidad.
- Solo soporta inglés, lo que limita su uso en aplicaciones en castellano u otros idiomas.
- Licencia OpenMDW-1.1 (license: other): es necesario revisar el archivo LICENSE del repositorio para conocer las restricciones exactas de uso comercial.
- Riesgo de alucinación inherente a modelos de este tamaño; no se han publicado evaluaciones de fiabilidad factual.
- El autor no probó vLLM ni otros servidores; solo se validó en Windows con Transformers.
- La longitud de contexto no está documentada en la información disponible.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, por lo que no hay evidencia comunitaria de su robustez en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/therealluro/Luro-Nemotron-3.5-Bolt-E4B-Heretic
- Versión GGUF: https://huggingface.co/therealluro/Luro-Nemotron-3.5-Bolt-E4B-Heretic-GGUF
- Modelo base (NVIDIA): https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16
