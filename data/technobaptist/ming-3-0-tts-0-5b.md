# TechnoBaptist/Ming-3.0-tts-0.5B

## Resumen

Ming-3.0-tts-0.5B es un modelo denso de síntesis de voz (text-to-speech) multilingüe desarrollado por inclusionAI y distribuido en este repositorio por el usuario TechnoBaptist. Está construido sobre el backbone Qwen2.5-0.5B e incorpora una cabeza DiT, un tokenizador de audio, un codificador de hablante (speaker encoder) y un tokenizador de texto. El checkpoint completo ocupa 3,0 GB en el Hub y declara 1.479.454.868 parámetros en los metadatos, aunque la model card describe el modelo como "0.5B".

Su relevancia radica en combinar clonación de voz zero-shot, diseño de voz a partir de descripciones en lenguaje natural y control libre de estilo y características paralingüísticas (respiración, risa, suspiros, etc.) en un único modelo de pequeño tamaño y licencia MIT. Soporta siete idiomas (chino, inglés, alemán, español, francés, coreano y japonés) y dos dialectos chinos (sichuanés y cantonés), con una frecuencia de muestreo de 44,1 kHz.

Es importante señalar que este repositorio de Hugging Face es solo de distribución del checkpoint: la inferencia requiere clonar el repositorio GitHub del proyecto, que aporta el código, las dependencias y las APIs de Python y CLI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Densa, backbone Qwen2.5-0.5B + cabeza DiT + tokenizador de audio + speaker encoder + tokenizador de texto |
| Parametros totales | 1.479.454.868 (metadatos del Hub); la model card indica 0.5B |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repo distribuye safetensors y ONNX) |
| Idiomas soportados | Chino, inglés, alemán, español, francés, coreano y japonés; dialectos sichuanés y cantonés |
| Licencia | MIT |
| Formato de pesos | Safetensors y ONNX |
| Frecuencia de muestreo | 44,1 kHz |
| Pipeline | text-to-speech |
| Libreria | transformers (custom_code) |

## Arquitectura y entrenamiento

El modelo es un sistema de síntesis de voz denso que combina un backbone de lenguaje Qwen2.5-0.5B con una cabeza de difusión basada en transformer (DiT) para generar audio, junto con un tokenizador de audio, un codificador de hablante y un tokenizador de texto. El checkpoint distribuido en este repositorio incluye todos esos componentes. La inferencia se ejecuta a través del repositorio GitHub del proyecto, que proporciona la API `ming_tts.MingTTS` y el script CLI `infer.py`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de técnicas de alineamiento como RLHF o DPO. La normalización de números, fechas, unidades y símbolos se realiza mediante gramáticas FST (se requiere `pynini`, o bien la opción `--no_text_normalization`). El proyecto indica que ha sido probado en NVIDIA H800-80GB y H20-96G con CUDA 12.4, con `flash-attn` opcional y fallback a PyTorch SDPA.

## Capacidades

- Clonación de voz zero-shot a partir de un clip de referencia corto.
- Diseño de voz (Voice Design) a partir de una descripción del hablante en lenguaje natural.
- Control libre de la entrega y el estilo de habla mediante la tarea `FREEFORM`.
- Voces integradas en chino e inglés (por ejemplo, UK_George, US_Emma, 灵小柔 y 灵楷).
- 14 etiquetas en línea para respiración, tos, suspiro, risa, vacilación, sorpresa y sonidos de pregunta o confirmación, en chino o inglés.
- Control explícito de emoción, velocidad, tono y volumen.
- Síntesis multilingüe en siete idiomas y control de dialectos sichuanés y cantonés.
- Tareas soportadas: `TTS`, `FREEFORM`, `VOICE_DESIGN`, `MULTILINGUAL`, `BASIC`, `EMOTION`, `DIALECT` e `IP`.
- No se menciona soporte de tool calling, agentes ni visión; es un modelo específico de síntesis de voz.

## Casos de uso

- Audiolibros y narración multilingüe: el modelo sintetiza texto en siete idiomas a 44,1 kHz con control de velocidad, tono y emoción, lo que permite producir narraciones con voces consistentes mediante clonación zero-shot a partir de una referencia.
- Asistentes de voz y atención al cliente: con las tareas `TTS` y `EMOTION` se pueden generar respuestas habladas con entonación controlada y sonidos paralingüísticos (vacilación, confirmación) que hacen la interacción más natural.
- Doblaje y localización de contenido: la tarea `MULTILINGUAL` permite generar la misma locución en alemán, español, francés, coreano o japonés especificando `language_id`, y `DIALECT` cubre variantes de chino.
- Diseño de voces para personajes: la tarea `VOICE_DESIGN` genera una voz a partir de una descripción en lenguaje natural sin necesidad de un clip de referencia, útil en videojuegos, animación o prototipado.
- Accesibilidad y lectura de texto: integrado en pipelines que convierten documentos o notificaciones en audio, con normalización FST de números, fechas y unidades para una lectura correcta.
- Producción de contenido con control de estilo: la tarea `FREEFORM` permite ajustar entrega y estilo en una sola instrucción, adecuada para podcasts, anuncios o piezas donde se requiere una interpretación concreta.
- Clonación de voz para preservación de identidad: a partir de un clip corto se puede reproducir la voz de un hablante para proyectos internos, siempre bajo la licencia MIT y con las advertencias éticas correspondientes.

## Benchmarks y rendimiento

La model card incluye una tabla de comparación en el conjunto de evaluación Seed-TTS (seed-tts-eval-zh y seed-tts-eval-en) con métricas WER, pero el contenido proporcionado está truncado y no permite recuperar los valores numéricos completos. No se han podido extraer cifras verificables de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint ocupa 3,0 GB en disco y el backbone es de 0.5B, por lo que la inferencia en precisión completa o media precisión debería caber en GPUs de consumo con suficiente memoria, aunque no se aportan cifras oficiales.
- GPU recomendadas según el proyecto: NVIDIA H800-80GB y H20-96G con CUDA 12.4 (entornos probados).
- Compatibilidad con GPU de consumo: no confirmada en la documentación; el tamaño del backbone sugiere que podría ejecutarse en tarjetas como RTX 4090, pero no hay datos oficiales.
- Opciones de despliegue: el repositorio GitHub del proyecto con `infer.py` y la API `ming_tts.MingTTS`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos suficientes en la información proporcionada para construir una comparativa con alternativas concretas (parámetros, contexto, rendimiento y licencia de otros modelos TTS). La model card menciona comparaciones en Seed-TTS frente a modelos open-source, pero los valores están truncados.

## Limitaciones y advertencias

- El repositorio de Hugging Face no es autónomo: la inferencia exige clonar el repositorio GitHub de inclusionAI y seguir sus instrucciones de dependencias.
- La tarea `FREEFORM` no puede combinarse con diseño de voz, voces integradas, emoción, dialecto ni controles de atributos.
- `MULTILINGUAL` requiere especificar `language_id` para alemán, español, francés, coreano y japonés; `DIALECT` no acepta identificador de idioma.
- La normalización de texto necesita `pynini`; sin ella hay que usar `--no_text_normalization`, lo que puede degradar la lectura de números, fechas y unidades.
- La clonación de voz plantea riesgos de suplantación y uso indebido; aunque la licencia es MIT, conviene aplicar controles de consentimiento y políticas de uso en producción.
- No se documentan sesgos conocidos ni tasas de alucinación, pero al tratarse de un modelo generativo de audio existe riesgo de artefactos y pronunciaciones incorrectas.
- El número de parámetros declarado en los metadatos del Hub (1.479.454.868) no coincide con la denominación "0.5B" de la model card; conviene verificar el tamaño real antes de planificar recursos.
- No hay información sobre longitud máxima de texto de entrada ni sobre latencia en producción.

## Enlaces

- Hugging Face: https://huggingface.co/TechnoBaptist/Ming-3.0-tts-0.5B
- Repositorio GitHub: https://github.com/inclusionAI/Ming-3.0-tts
- Blog y demos: https://nomorecoding.github.io/Ming-3.0-tts/
- ModelScope: https://modelscope.cn/models/inclusionAI/Ming-3.0-tts-0.5b
- Catálogo de voces: https://github.com/inclusionAI/Ming-3.0-tts/blob/main/cookbooks/instruction_en.md#built-in-premium-voices
- Cookbook de tareas: https://github.com/inclusionAI/Ming-3.0-tts/blob/main/cookbooks/instructions.md
- Rendimiento del proyecto: https://github.com/inclusionAI/Ming-3.0-tts#performance
