# TechnoBaptist/Ming-3.0-tts-tiny

## Resumen

Ming-3.0-tts-tiny es un modelo de síntesis de voz (text-to-speech) multilingüe con arquitectura Mixture of Experts (MoE) construido sobre el backbone Ling V3, desarrollado dentro del proyecto Ming-3.0-tts de inclusionAI. El checkpoint declara 7.9B parámetros totales con aproximadamente 1.3B activos por token, y está distribuido en el Hub bajo el identificador TechnoBaptist/Ming-3.0-tts-tiny con licencia MIT.

El modelo resuelve síntesis de voz expresiva y controlable: clonación de voz zero-shot a partir de un clip corto de referencia, diseño de voz mediante descripción en lenguaje natural, control libre de estilo, control explícito de emoción, velocidad, tono y volumen, etiquetas paralingüísticas en línea para respiraciones, toses, suspiros, risas o vacilaciones, y diálogo multi-hablante a partir de un guion. Cubre siete idiomas (chino, inglés, alemán, español, francés, coreano y japonés) y dos dialectos chinos (sichuanés y cantonés).

Es relevante porque combina un backbone MoE de escala media con un conjunto amplio de controles de entrega y estilo, algo poco habitual en modelos TTS abiertos de este tamaño. La inferencia no es autónoma desde el repositorio de Hugging Face: requiere clonar el repositorio de GitHub del proyecto y usar su CLI (`infer_tiny.py`) o su API de Python (`ming_tiny.MingTinyTTS`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts sobre backbone Ling V3 |
| Parametros totales | 7.9B (metadatos del Hub: 8.981.004.468) |
| Parametros activos | Aproximadamente 1.3B por token |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (runtime de referencia en bf16) |
| Idiomas soportados | Chino, ingles, aleman, espanol, frances, coreano, japones; dialectos sichuanes y cantones |
| Licencia | MIT |
| Formato de pesos | Safetensors (pesos sharded) y ONNX; incluye codigo de modelo, tokenizer de audio, speaker encoder y tokenizer de texto |
| Tamano del repositorio | 18.0 GB |
| Pipeline | text-to-speech |
| Libreria | transformers |
| Protocolo de prompt | `thinking_v1` |
| API Python | `ming_tiny.MingTinyTTS` |
| CLI | `infer_tiny.py` |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture of Experts con backbone Ling V3: 7.9B parámetros totales de los que se activan aproximadamente 1.3B por token. El repositorio incluye pesos sharded, código de modelo, un tokenizer de audio, un speaker encoder y un tokenizer de texto. El runtime de referencia configura bf16, un bucle MoE portable y estado recurrente en fp32.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni sobre si se aplicaron técnicas de alineamiento como RLHF o DPO. Tampoco se documentan innovaciones de decodificación específicas más allá de los parámetros de generación expuestos en la API: `cfg_scale=2.0`, `temperature=0`, `flow_steps=10` y `sigma=0.25` como valores por defecto de `generate()`. El protocolo de prompt es `thinking_v1`.

## Capacidades

- Clonación de voz zero-shot a partir de un clip de referencia corto.
- Diseño de voz (voice design) a partir de una descripción del hablante en lenguaje natural.
- Control libre de la entrega y el estilo de habla mediante instrucciones.
- Voces integradas en chino e inglés (recomendadas: UK_George, US_Emma, 灵小柔 y 灵楷).
- Síntesis multilingüe en chino, inglés, alemán, español, francés, coreano y japonés.
- Control de dialectos chinos: sichuanés (川渝话) y cantonés (广粤话).
- 14 etiquetas en línea para respiración, tos, suspiro, risa, vacilación, sorpresa y sonidos de pregunta o confirmación, en chino o inglés.
- Control explícito de emoción, velocidad, tono y volumen.
- Diálogo multi-hablante a partir de un guion y referencias de hablante (tarea `podcast`).
- Tareas soportadas por llamada: `seed`, `multilingual`, `paralinguistic`, `podcast`, `basic`, `emotion`, `dialect`, `freeform`, `voice_design` e `ip`.

## Casos de uso

- Audiolibros y narración: el modelo puede generar narración en siete idiomas con control de velocidad, tono y volumen (tarea `basic`) y aplicar emoción por segmento, lo que permite adaptar la entrega a cada capítulo sin reentrenar.
- Doblaje y localización: con la tarea `multilingual` y un clip de referencia del hablante original, se puede producir una versión en alemán, español, francés, coreano o japonés manteniendo el timbre de la voz de referencia.
- Asistentes de voz personalizados: la tarea `voice_design` permite definir una voz a partir de una descripción en lenguaje natural sin necesidad de audio de referencia, útil para prototipar personajes o interfaces de voz.
- Producción de pódcast y diálogos: la tarea `podcast` acepta una referencia y un texto por hablante, con marcadores `speaker_N:` al inicio de cada línea, lo que permite generar conversaciones multi-voz desde un guion.
- Contenido expresivo para redes y publicidad: las 14 etiquetas paralingüísticas (risas, suspiros, vacilaciones, sonidos de pregunta) permiten insertar marcas expresivas en el texto para obtener una entrega más natural que la síntesis plana.
- Atención al cliente y avisos automatizados: la tarea `basic` con control de velocidad y volumen, junto con las voces integradas en chino e inglés, cubre la generación de mensajes pregrabados y respuestas de IVR sin dependencia de un clip de referencia.
- Accesibilidad y lectura de contenido: la síntesis en siete idiomas con control de dialectos chinos permite generar lecturas de documentos y contenidos web para usuarios con discapacidad visual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 7.9B parámetros totales y runtime en bf16, el peso de los pesos ronda los 16 GB, a lo que hay que sumar el estado recurrente en fp32 y el resto de componentes (tokenizer de audio, speaker encoder).
- GPU recomendadas: el autor recomienda NVIDIA H800 para inferencia.
- Encaje en GPU de consumo: no confirmado en la documentación disponible; el tamaño del checkpoint (18 GB de repositorio) y el runtime bf16 hacen improbable una ejecución cómoda en GPUs de consumo de gama media sin cuantización adicional, que no está documentada.
- Opciones de despliegue: el repositorio de Hugging Face no ofrece un setup de inferencia autónomo; la inferencia se realiza clonando https://github.com/inclusionAI/Ming-3.0-tts y usando `infer_tiny.py` o la API `ming_tiny.MingTinyTTS`. Entorno de referencia: Python 3.10.15, PyTorch y torchaudio 2.7.1+cu118 (CUDA 11.8) y `transformers==4.46.3`, instalados desde `requirements-tiny.txt`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada, por lo que la comparativa cuantitativa no está disponible. Como referencia estructural, este checkpoint se posiciona como un TTS MoE de 7.9B totales / 1.3B activos con licencia MIT, siete idiomas y control paralingüístico; cualquier comparación con otros sistemas TTS abiertos requeriría datos de rendimiento que no se han publicado aquí.

## Limitaciones y advertencias

- No hay resultados de benchmarks publicados que permitan validar la calidad de síntesis frente a alternativas.
- La inferencia requiere el repositorio de GitHub del proyecto; el repositorio de Hugging Face es solo de distribución de checkpoint y no funciona de forma autónoma.
- El entorno de dependencias está fijado (Python 3.10.15, PyTorch 2.7.1+cu118, transformers 4.46.3) y difiere del usado por la variante 0.5B, lo que complica la integración en stacks existentes.
- La tarea `freeform` siempre requiere un clip de referencia; no puede usarse sin audio de referencia.
- Las etiquetas paralingüísticas en línea están limitadas a chino e inglés.
- El control de dialectos se limita a sichuanés y cantonés.
- No se documentan sesgos conocidos, tasas de alucinación ni comportamiento del modelo ante textos fuera de dominio.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones de las voces integradas y de los clips de referencia empleados para clonación.
- El modelo se distribuye bajo el identificador TechnoBaptist/Ming-3.0-tts-tiny, mientras que la documentación y los comandos de descarga apuntan a inclusionAI/Ming-3.0-tts-tiny; hay que confirmar qué repositorio contiene los pesos definitivos antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/TechnoBaptist/Ming-3.0-tts-tiny
- Repositorio GitHub: https://github.com/inclusionAI/Ming-3.0-tts
- Blog y demos: https://nomorecoding.github.io/Ming-3.0-tts/
- ModelScope: https://modelscope.cn/models/inclusionAI/Ming-3.0-tts-tiny
- Requisitos de inferencia: https://github.com/inclusionAI/Ming-3.0-tts/blob/main/requirements-tiny.txt
- Catálogo de voces: https://github.com/inclusionAI/Ming-3.0-tts/blob/main/cookbooks/instruction_en.md#built-in-premium-voices
