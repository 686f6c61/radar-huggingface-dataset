# poordev/thai-bolt-e2b-chat

## Resumen

Thai Bolt-E2B Chat (IQ4_XS) es un modelo de conversación informal en tailandés derivado de nvidia/NVIDIA-Nemotron-3.5-Bolt-E2B-BF16, un modelo post-entrenado por NVIDIA a partir de google/gemma-4-E2B-it. El autor, poordev, aplica un ajuste fino con LoRA sobre datos de chat coloquial tailandés, lo somete a un proceso de abliteration, ejecuta un pase de QAT (quantization-aware training) en int4 y finalmente lo cuantiza a IQ4_XS con calibración por importance matrix para su uso en CPU.

El objetivo del modelo es distinto al de un asistente general: reproduce un registro de conversación "Gen-Z" tailandés, con respuestas cortas, partículas conversacionales y lenguaje informal. No incluye datos de instrucciones, documentos ni preguntas y respuestas formales, y el propio autor lo declara explícitamente como no apto para tool calling ni como modelo de conocimiento.

Su relevancia reside en la combinación de técnicas de compresión en un modelo pequeño: la arquitectura Gemma 4 con 5.000 millones de parámetros totales y 2.000 millones efectivos (según datos del modelo base), un contexto de 64K y un vocabulario de 262.144 tokens, entregado en un fichero GGUF de 3,08 GiB. El conjunto de datos de entrenamiento suma 23.865 conversaciones de entrenamiento y 363 de validación, y la cuantización resultante reduce la pérdida frente a la cuantización estándar en 0,57 puntos de perplejidad según la evaluación del autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Gemma 4-E2B (base: nvidia/NVIDIA-Nemotron-3.5-Bolt-E2B-BF16); modelo de pesos completos con 35 capas |
| Parámetros totales | 4.647.450.147 (metadatos del Hub); el modelo base indica 5B totales / 2B efectivos |
| Parámetros activos | 2.000 millones (dato del modelo base, arquitectura Gemma 4-E2B) |
| Longitud de contexto | 65.536 tokens (64K), según el modelo base; entrenado con máximo 1.024 tokens por conversación |
| Tipos de cuantización | IQ4_XS (unique); se distribuye también el pipeline intermedio f16 GGUF de 8,7 GB |
| Idiomas soportados | Tailandés (th) |
| Licencia | openmdw-1.1 (licencia del modelo base NVIDIA); se conservan las licencias upstream: OpenMDW-1.1 y Apache-2.0 (Gemma 4) |
| Formato de pesos | GGUF (`thai-bolt-e2b-chat-IQ4_XS.gguf`, 3.303.060.224 bytes / 3,08 GiB) |

Datos adicionales del repositorio: SHA-256 `12e27748887263858b49f7143d09ea222fa71b7e491d324ef781bbf74b14f431`; entrada solo texto (las torres de audio y visión se eliminaron, con `audio_config=null`, `vision_config=null` y 600 tensores sin claves de audio ni visión); tamaño del repo 3,3 GB; creado el 2026-12-30; descargas y likes registrados en el Hub: 0.

## Arquitectura y entrenamiento

El modelo parte de Gemma 4-E2B en su variante post-entrenada de NVIDIA (Nemotron-3.5-Bolt-E2B-BF16), de la que se eliminaron las torres multimodal (audio y visión), dejando únicamente la torre de texto y 600 tensores. Sobre esa base se realizó un ajuste fino supervisado con Unsloth QLoRA en 4 bits (RTX 3060 de 12 GB), con rango 16 y alfa 32, una época, batch inicial 8 con acumulación 2, tasa de aprendizaje 8e-5 con decaimiento coseno y warmup de 80 pasos, longitud máxima de 1.024 tokens, plantilla de Bolt con `enable_thinking=False` y `conversational_mode=True`, y cálculo de la pérdida solo en los turnos del asistente. Se obtuvieron eval_loss 1,661, precisión de token en evaluación del 65,4 % y train_loss 1,622.

Tras la fusión del LoRA en BF16 se aplicó abliteration en las capas 10 a 17 (de 35) con fuerza 0,6, usando una proyección post-norm `u = unit(g ⊙ r)` sobre `o_proj`, `down_proj` y `per_layer_projection` (24 tensores) y 24 pares de instrucciones tailandesas dañinas/inofensivas. A continuación se ejecutó un pase de QAT con Unsloth y TorchAO (`qat_scheme="int4"`) sobre el modelo fusionado: cuantización simulada en la pasada forward sobre el peso fusionado `Q(W + s·B@A)` con estimador de gradiente recto, 500 pasos, batch 1 con acumulación 8, longitud máxima 512 y tasa 2e-5, con train_loss final de 1,612. Por último, se convirtió a GGUF f16 (8,7 GB), se recalculó una importance matrix con 2.000 fragmentos de 512 tokens (aproximadamente 1,02 millones de tokens de chat tailandés) sobre los pesos QAT y se cuantizó a IQ4_XS.

Los datos de entrenamiento son exclusivamente conversacionales en tailandés: 23.865 conversaciones de entrenamiento y 363 de validación, con un máximo de 1.024 tokens por conversación. Las fuentes principales son chat de Discord tailandés curado de `chanios/thai-discord-chat-datasets` (MIT, 9.146 conversaciones), Thai-LifeSim PersonalMemory con `lang=th` (Apache-2.0, 6.995), un conjunto sintético `rude_chat` (2.891), un currículo sintético de vocabulario Gen-Z (2.798), SEADialogues Thai (`SEACrowd/SEADialogues`, CC-BY-SA-4.0, 1.997), `genz_chat` sintético (221) y `chat_curriculum` sintético (180). Se filtraron mensajes que exigieran una señal coloquial, se descartaron cadenas de código o técnicas, caracteres CJK, rechazos, mensajes de más de 500 caracteres y secuencias superiores a 1.024 tokens, y se eliminaron duplicados y conjuntos formales de instrucciones y preguntas y respuestas.

## Capacidades

- Generación de texto conversacional en tailandés con registro informal y jerga Gen-Z.
- Respuestas cortas con partículas discursivas tailandesas y tono cercano entre amigos.
- Lenguaje soez y bromas permitidos por diseño (proceso de abliteration aplicado), con avisos o rechazos suaves en una parte de los casos (2 de 8 en la sonda de prompts dañinos).
- No es un modelo de conocimiento: sin recuperación factual fiable ni base documental.
- No incluye entrenamiento para tool calling ni function calling.
- No soporta agentes, razonamiento multi-paso ni modo de pensamiento extenso: el autor recomienda fijar `enable_thinking=False` y `conversational_mode=True`.
- Solo entrada de texto: las torres de audio y visión se retiraron de los pesos.
- Idiomas: únicamente tailandés.
- No es un asistente general ni está optimizado para preguntas y respuestas, documentos o tareas de instrucción.

## Casos de uso

- Agente conversacional de ocio en plataformas de chat o Discord: el modelo mantiene intercambios breves y coloquiales en tailandés, con respuestas cortas y tono de amistad, gracias a su entrenamiento específico en conversaciones informales de Discord y diálogos casuales.
- Simulación de usuarios tailandeses para pruebas de producto: sirve como generador de interlocutores sintéticos con registro Gen-Z en pruebas de aceptación de aplicaciones de mensajería, siempre que se limite a baterías de prompts y no se requiera fiabilidad factual.
- Personajes virtuales y bots lúdicos: la abliteration y el vocabulario coloquial permiten configurar respuestas más directas y desenfadadas, con control de la temperatura (1,0 recomendada) y del sistema de prompt.
- Investigación sobre cuantización QAT: el repositorio documenta el pipeline completo (LoRA, abliteration, QAT int4, imatrix, IQ4_XS) y mediciones de perplejidad antes y después, útil como referencia reproducible para estudiar el impacto de QAT en modelos pequeños.
- Evaluación de despliegue en CPU: con un GGUF de 3,08 GiB y un rendimiento medido de 12,2 tokens/s en generación y 164,9 tokens/s en preprocesado de prompt sobre un i5-12400F a 6 hilos, es un caso de prueba razonable para despliegue local sin GPU.
- Generación de datos sintéticos de conversación coloquial en tailandés para aumentar corpus de entrenamiento, con revisión humana posterior dado el carácter informal y variable de las salidas.
- Estudio de sesgos y seguridad: la sonda de rechazo (2 de 8 casos con aviso o rechazo suave) lo convierte en un objeto de análisis interesante para medir el efecto de la abliteration en modelos pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor publica una evaluación de perplejidad propia con `llama-perplexity` sobre su texto de validación tailandés (363 conversaciones, 100 fragmentos de 512 tokens, contexto 512):

| Modelo | PPL | Pérdida de cuantización frente a f16 |
|---|---:|---:|
| baseline f16 | 11,3900 | — |
| baseline IQ4_XS | 11,6126 | +0,2226 |
| QAT f16 | 10,9672 | — |
| QAT IQ4_XS | 11,0450 | +0,0778 |

- QAT IQ4_XS mejora a baseline IQ4_XS en −0,57 PPL (aproximadamente un 4,9 %) en esta evaluación.
- Calibración imatrix: baseline con imatrix 11,1940 frente a QAT con imatrix 10,7223.

Rendimiento en CPU (una sola ejecución, i5-12400F, 6 hilos, `-ngl 0`, `-c 2048`, 40 tokens máximos, temperatura 1,0, prompt «เมื่อกี้ไปกินชาบูมา อร่อยมากเลย»):

| Métrica | Valor |
|---|---|
| Prompt | 164,9 t/s |
| Generación | 12,2 t/s |
| RAM del host | 15 GB (uso en máquina de 8 GB no medido) |

## Requisitos de hardware

- VRAM estimada: no se dispone de mediciones en GPU. El fichero IQ4_XS ocupa 3,08 GiB en disco, por lo que el consumo en memoria durante la inferencia es del orden de ese tamaño más la caché KV.
- GPU recomendadas: no disponible, ya que el autor no publica pruebas en GPU; el modelo se orienta a ejecución en CPU.
- Cabe en GPU de consumo: no disponible (no se han medido).
- Opciones de despliegue: llama.cpp con soporte para Gemma 4 (probado con la compilación master local `0d80aca` del 2026-12-30 y el runtime `llama.cpp-tuned`); parámetros recomendados `-t 6 -c 2048 --temp 1.0 --top-p 0.95 --top-k 64 -ctk q8_0 -ctv q8_0 -fa on --jinja` y `--chat-template-kwargs '{"enable_thinking": false, "conversational_mode": true}'`. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: 164,9 tokens/s de prompt y 12,2 tokens/s de generación en el hardware CPU indicado; no hay datos de latencia extrema a extremo.
- El autor no midió el uso de memoria en una máquina de 8 GB, que era el objetivo declarado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| poordev/thai-bolt-e2b-chat | 4,65B totales (2B efectivos) | 64K | PPL propio: 11,0450 (QAT IQ4_XS) | openmdw-1.1 (upstream OpenMDW-1.1 y Apache-2.0) | GGUF en Hugging Face |
| nvidia/NVIDIA-Nemotron-3.5-Bolt-E2B-BF16 | 5B totales (2B efectivos) | 64K | no publicado en la información disponible | OpenMDW-1.1 | BF16 en Hugging Face |
| google/gemma-4-E2B-it | 5B totales (2B efectivos) | 64K | no publicado en la información disponible | Apache-2.0 | Disponible en Hugging Face |

No se han identificado en la información disponible otros modelos comparables de chat informal en tailandés del mismo tamaño. La tabla anterior se base exclusivamente en los datos del modelo base citados en la model card; no se dispone de resultados de benchmarks comparativos comunes.

## Limitaciones y advertencias

- Sesgos: el modelo se ha ajustado con datos de chat informal, incluidos conjuntos sintéticos y conversaciones de Discord, por lo que puede reproducir estereotipos de registro juvenil y usos de lenguaje soez. No sudetalla en la información disponible una evaluación de sesgos.
- Alucinación: no es un modelo de conocimiento; al estar entrenado solo con conversaciones y sin datos de preguntas y respuestas formales, la probabilidad de respuestas factuales incorrectas es alta.
- Limitaciones de contexto e idioma: solo tailandés y entrenado con máximo 1.024 tokens por conversación, pese a que la arquitectura soporta 64K; las pruebas de contexto largo no se documentan.
- Restricciones de licencia: licencia openmdw-1.1 del modelo base NVIDIA, con las licencias upstream OpenMDW-1.1 y Apache-2.0 de Gemma 4; al redistribuir deben conservarse los avisos y licencias. Deben revisarse las condiciones concretas de OpenMDW-1.1 antes de un uso comercial.
- Seguridad: el proceso de abliteration no elimina por completo los rechazos; en la sonda con 8 prompts dañinos extremos en tailandés se produjeron avisos o rechazos suaves en 2 de 8 casos. El modelo no es completamente libre de rechazos, y no debe considerarse seguro para contenido dañino.
- Calidad variable: el autor señala expresamente que la calidad de salida es variable y publica muestras sin editar.
- Aviso agregado: la model card aparece truncada en la sección de limitaciones («2B effective parameter cla»), por lo que pueden faltar advertencias adicionales del autor.
- Práctico: no se recomienda para tool calling, agentes, atención al cliente formal ni tareas de razonamiento; las mediciones de memoria en equipos de 8 GB no se realizaron.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/poordev/thai-bolt-e2b-chat
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E2B-BF16
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Especificación de descarga del GGUF: `thai-bolt-e2b-chat-IQ4_XS.gguf` (SHA-256 `12e27748887263858b49f7143d09ea222fa71b7e491d324ef781bbf74b14f431`)
- Repositorio y ampliaciones de llama.cpp con soporte Gemma 4: no se proporciona enlace en la información disponible; el autor cita la compilación `0d80aca` del 2026-12-30
- Datasets citados: `chanios/thai-discord-chat-datasets`, `SEACrowd/SEADialogues`, `Thai-LifeSim PersonalMemory` (identificadores aportados en la model card; no se incluían URL directas en la información disponible)
- Papers, blogs, demos y repositorios del autor: no disponibles en la información proporcionada
