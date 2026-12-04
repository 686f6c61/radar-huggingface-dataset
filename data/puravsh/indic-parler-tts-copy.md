# puravsh/indic-parler-tts-copy

## Resumen

Indic Parler-TTS es un modelo de sintesis de voz (text-to-speech) multilingue desarrollado por AI4Bharat (IIT Madras) en colaboracion con el equipo de audio de Hugging Face. Se trata de un ajuste fino de Indic Parler-TTS Pretrained, que a su vez deriva de Parler-TTS Mini v1.1, y esta entrenado sobre un corpus de 1.806 horas de audio multilingue en lenguas indicas e ingles. El modelo resuelve el problema de la sintesis de voz natural y controlable en un conjunto amplio de lenguas del subcontinente indio, un ambito historicamente desatendido por los sistemas TTS comerciales.

La arquitectura es un transformer autoregresivo de tipo Parler-TTS con 937.803.241 parametros totales, que combina un tokenizador de texto (con vocabulario ampliado y soporte de byte fallback) y un tokenizador de descripcion independiente. Esta separacion permite controlar caracteristicas acusticas como tono, velocidad, ruido de fondo, reverberacion y emocion mediante un prompt textual en lenguaje natural, sin necesidad de reentrenamiento.

Su relevancia actual radica en que cubre 21 lenguas (20 indicas mas ingles) con 69 voces distintas y renderizado de emociones en 10 idiomas, todo bajo licencia Apache 2.0, lo que facilita su adopcion en productos comerciales de accesibilidad, atencion al cliente y generacion de contenido para mercados regionales. El autor de esta copia del repositorio es el usuario puravsh, si bien el modelo original procede de ai4bharat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo Parler-TTS (text-to-speech) |
| Parametros totales | 937.803.241 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors) |
| Idiomas soportados | en, as, bn, gu, hi, kn, ks, or, ml, mr, ne, pa, sa, sd, ta, te, ur, om (21 lenguas oficiales segun model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Indic Parler-TTS sigue la arquitectura de Parler-TTS Mini v1.1: un modelo autoregresivo que genera tokens de audio a partir de dos entradas textuales independientes, la transcripcion (texto a sintetizar) y la descripcion o caption (instrucciones sobre estilo, tono, velocidad y calidad de la voz). La innovacion principal respecto a versiones anteriores es el uso de dos tokenizadores separados, uno para el prompt y otro para la descripcion, con un vocabulario ampliado que incorpora byte fallback, lo que simplifica el entrenamiento multilingue y permite extender el modelo a nuevas lenguas con relativa facilidad.

El entrenamiento se realizo mediante ajuste fino sobre Indic Parler-TTS Pretrained, utilizando un dataset de 1.806 horas de audio multilingue en lenguas indicas e ingles. La model card no detalla el numero exacto de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. El dataset de referencia citado es ai4b-hf/GLOBE-annotated. No se han publicado detalles sobre decodificacion especulativa ni sobre optimizaciones de atencion lineal en la informacion disponible.

## Capacidades

- Sintesis de voz multilingue en 21 lenguas: assames, bengali, bodo, dogri, ingles, gujarati, hindi, kannada, konkani, maithili, malayalam, manipuri, marathi, nepali, odia, sanscrito, santali, sindhi, tamil, telugu y urdu.
- Soporte no oficial para chhattisgarhi, cachemiro y punyabi.
- Control de caracteristicas acusticas mediante caption: ruido de fondo, reverberacion, expresividad, tono, velocidad de habla y calidad de voz.
- Renderizado de emociones en 10 lenguas (assames, bengali, bodo, dogri, kannada, malayalam, marathi, sanscrito, nepali y tamil): comando, enfado, narracion, conversacion, disgusto, miedo, felicidad, neutro, nombre propio, noticias, tristeza y sorpresa.
- 69 voces unicas distribuidas entre las lenguas soportadas, con conjuntos de voces recomendadas por idioma para maximizar naturalidad e inteligibilidad.
- Soporte de acentos: acento indio-ingles oficial; otros acentos (britanico, americano) personalizables mediante descripcion y transferencia de estilo.
- No se menciona soporte de tool calling, function calling, agentes ni razonamiento multi-paso, dado que es un modelo TTS y no un LLM generativo de texto.

## Casos de uso

- Accesibilidad para personas con discapacidad visual: el modelo puede convertir articulos, libros o interfaces en audio natural en lenguas regionales indias, con control de velocidad y tono para adaptarse a preferencias del usuario.
- Atencion al cliente automatizada: integracion en sistemas IVR y asistentes telefonicos para mercados indios, generando respuestas habladas en hindi, tamil o bengali con voces naturales y emocion neutra o conversacional.
- Generacion de audiolibros y contenido editorial: sintesis de largas transcripciones con voces consistentes y control de estilo narrativo, aprovechando el modo de narracion y la calidad de voz refinada.
- Doblaje y localizacion de video: produccion de pistas de audio en multiples lenguas indicas para contenido educativo o de entretenimiento, con ajuste de acento y emocion por escena.
- Asistentes de voz embebidos: despliegue en dispositivos de bajo consumo o en el borde para dar soporte a lenguas como kannada o malayalam en aplicaciones de movilidad o hogar.
- Educacion y aprendizaje de idiomas: generacion de pronunciaciones controladas en sanscrito, nepalí o urdu con velocidad lenta y tono neutro para ejercicios de escucha.
- Sistemas de anuncios publicos y senalizacion: sintesis de mensajes en lenguas regionales con emocion de comando o noticias para aeropuertos, estaciones o servicios publicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de aproximadamente 938 millones de parametros, en precision fp32 requiere unos 3,8 GB de VRAM; en fp16 unos 1,9 GB; en int8 unos 1 GB. Estas estimaciones son orientativas y no proceden de la model card.
- GPU recomendadas: NVIDIA A100, H100 o L4 para despliegue en produccion con alta concurrencia; RTX 4090 o RTX 3090 para desarrollo y pruebas.
- Cabe en GPU de consumo: si, en tarjetas con al menos 4 GB de VRAM (por ejemplo, RTX 3060, RTX 4060) usando fp16 o cuantizacion.
- Opciones de despliegue: la libreria oficial es `parler-tts` sobre transformers; tambien puede desplegarse con Text Generation Inference (TGI) si se adapta el pipeline, o mediante scripts propios en PyTorch. No se menciona soporte nativo en llama.cpp, Ollama o vLLM en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Indic Parler-TTS (este) | 937,8 M | no disponible | 21 lenguas indicas + ingles | Apache 2.0 | Hugging Face |
| Parler-TTS Mini v1.1 | no disponible | no disponible | Ingles principalmente | Apache 2.0 | Hugging Face |
| Indic-Speak (bodhan-ai) | no disponible | no disponible | 22 lenguas indias | no disponible | Hugging Face |

La model card recomienda explicitamente Indic-Speak por encima de Indic Parler-TTS, indicando que soporta 22 lenguas indias y tiene mejores capacidades de sintesis. No se dispone de datos de benchmarks comparativos en la informacion proporcionada para cuantificar la diferencia.

## Limitaciones y advertencias

- La propia model card desaconseja su uso frente a Indic-Speak, que segun el autor ofrece mejores capacidades TTS; conviene evaluar ambos antes de desplegar en produccion.
- El soporte de emociones solo esta validado oficialmente en 10 lenguas; en el resto existe pero no ha sido extensamente probado, por lo que puede degradarse la naturalidad.
- Las lenguas no oficiales (chhattisgarhi, cachemiro, punyabi) pueden presentar errores de pronunciacion o inteligibilidad reducida.
- Riesgo de alucinacion acustica: como todo modelo generativo de audio, puede producir artefactos, ruidos o prosodia incorrecta en transcripciones largas o con caracteres poco frecuentes.
- No se detallan sesgos conocidos en la informacion disponible; al estar entrenado sobre un corpus de 1.806 horas, la representacion de voces y acentos puede estar sesgada hacia determinadas variedades regionales.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda verificar los terminos del dataset GLOBE-annotated y de las voces subyacentes.
- El repositorio es una copia subida por el usuario puravsh, no el repositorio oficial de AI4Bharat; para produccion conviene referenciar el modelo original ai4bharat/indic-parler-tts.
- No se especifica la longitud maxima de contexto ni de transcripcion, lo que limita la planificacion de inferencia con textos muy largos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/puravsh/indic-parler-tts-copy
- Modelo original: https://huggingface.co/ai4bharat/indic-parler-tts
- Modelo preentrenado base: https://huggingface.co/ai4bharat/indic-parler-tts-pretrained
- Parler-TTS Mini v1.1: https://huggingface.co/parler-tts/parler-tts-mini-v1.1
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/ai4bharat/indic-parler-tts
- Repositorio GitHub de Parler-TTS: https://github.com/huggingface/parler-tts
- Guia de optimizacion de inferencia: https://github.com/huggingface/parler-tts/blob/main/INFERENCE.md
- AI4Bharat: https://ai4bharat.iitm.ac.in/
- Dataset GLOBE-annotated: https://huggingface.co/datasets/ai4b-hf/GLOBE-annotated
- Modelo Indic-Speak: https://huggingface.co/bodhan-ai/indic-speak
- Paper de referencia (arxiv:2402.01912): https://arxiv.org/abs/2402.01912
