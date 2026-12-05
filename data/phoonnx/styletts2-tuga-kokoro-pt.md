# Phoonnx/styletts2-tuga-kokoro-pt

## Resumen

styletts2-tuga-kokoro-pt es un modelo de síntesis de voz (text-to-speech) basado en la arquitectura StyleTTS2, empaquetado por Phoonnx en formato ONNX para su uso con la librería de inferencia phoonnx. El modelo deriva del checkpoint original logus2k/kokoro_tts_eu_pt y está especializado en portugués europeo con acento de Lisboa (pt-PT-x-lisbon), utilizando fonemas IPA generados por el fonemizador tugaphone.

El modelo no es un desarrollo original de pesos, sino una conversión y empaquetado de un modelo upstream para el ecosistema phoonnx, que incluye integración con OVOS (Open Voice OS) mediante el plugin ovos-tts-plugin-phoonnx. Su relevancia radica en ofrecer una vía de despliegue en producción de TTS neuronal en portugués sobre ONNX Runtime, sin dependencias de PyTorch en inferencia, lo que facilita su integración en asistentes de voz y sistemas embebidos.

El repositorio ocupa 0,3 GB y la licencia declarada es Apache 2.0. La información pública disponible sobre arquitectura interna, número de parámetros y datos de entrenamiento es limitada, ya que la model card se centra en el uso y el front-end de texto más que en los detalles del entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StyleTTS2 (TTS neuronal, empaquetado en ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no autoregresivo de contexto largo) |
| Tipos de cuantizacion | no disponible (pesos ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | Portugués europeo, variante pt-PT-x-lisbon |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |
| Entrada de texto | Fonemas IPA (tugaphone) |
| Tamano del repositorio | 0,3 GB |
| Libreria de inferencia | phoonnx |

## Arquitectura y entrenamiento

StyleTTS2 es una arquitectura de síntesis de voz que combina un codificador de estilo y un decodificador basado en difusión para generar audio de alta calidad, con un enfoque en la naturalidad prosódica y la transferencia de estilo. El modelo empaquetado en este repositorio es una conversión a ONNX del checkpoint upstream logus2k/kokoro_tts_eu_pt, orientada a inferencia eficiente sin PyTorch.

No se dispone de información sobre el número de horas de audio de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o ajuste fino específico para el acento de Lisboa. La model card no documenta innovaciones técnicas adicionales más allá del empaquetado ONNX y la integración con el front-end de texto de scriptconv.

## Capacidades

- Síntesis de voz (text-to-speech) en portugués europeo con acento de Lisboa.
- Conversión de texto a fonemas IPA mediante el fonemizador tugaphone, que cubre variantes lusófonas (pt-PT, pt-BR, pt-AO, pt-MZ, pt-TL).
- Normalización y conversión de texto de entrada a través de scriptconv.
- Generación de audio en formato WAV mediante la API de phoonnx.
- Integración con OVOS como plugin de TTS (ovos-tts-plugin-phoonnx).
- Selección de voces múltiples dentro del ecosistema phoonnx (logus2k/tts_eu_pt y variantes con voces concretas).
- No se documentan capacidades de clonación de voz, control de emoción explícito ni multilingüismo más allá del portugués.

## Casos de uso

- Asistentes de voz en portugués europeo: integración en OVOS mediante el plugin ovos-tts-plugin-phoonnx para respuestas habladas en asistentes domésticos, aprovechando la inferencia ONNX sin dependencia de PyTorch.
- Lectura de contenido accesible: conversión de artículos, noticias o documentos a audio en pt-PT para lectores de pantalla y aplicaciones de accesibilidad, usando la API synthesize_wav de phoonnx.
- Sistemas de anuncios y avisos automatizados: generación de mensajes de voz para transporte público, aeropuertos o comercios en portugués de Portugal, con despliegue ligero en dispositivos de borde.
- Integración en pipelines de atención al cliente: respuestas de voz pregrabadas dinámicamente para IVR en portugués europeo, donde el tamaño reducido del modelo (0,3 GB) facilita el despliegue en contenedores.
- Prototipado de interfaces conversacionales: uso en entornos de desarrollo con Python para validar flujos de voz antes de pasar a producción, gracias a la instalación sencilla vía pip.
- Aplicaciones educativas de aprendizaje de portugués: generación de pronunciaciones con acento de Lisboa para herramientas de idiomas, apoyándose en la fonemización IPA de tugaphone.
- Automatización de contenido multimedia: doblaje o narración de vídeos y pódcast en pt-PT dentro de pipelines de producción con ONNX Runtime.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,3 GB, por lo que el modelo cabe holgadamente en GPUs de consumo y probablemente en CPU.
- GPU recomendadas: cualquier GPU con soporte ONNX Runtime; no se documentan requisitos mínimos.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos 1-2 GB de memoria libre, aunque no se confirma en la documentación.
- Opciones de despliegue: phoonnx (Python), ONNX Runtime, plugin ovos-tts-plugin-phoonnx para OVOS.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| styletts2-tuga-kokoro-pt | StyleTTS2 (ONNX) | pt-PT-x-lisbon | Apache 2.0 | ONNX | Hugging Face |
| logus2k/kokoro_tts_eu_pt (upstream) | StyleTTS2 | pt (lusófono) | Apache 2.0 | no disponible | Hugging Face |
| Otros modelos StyleTTS2 de la colección Phoonnx | StyleTTS2 (ONNX) | variables | Apache 2.0 | ONNX | Hugging Face |

No se dispone de datos de rendimiento comparativo (MOS, WER, latencia) entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado únicamente en portugués europeo con acento de Lisboa; no se documenta soporte para otras lenguas ni variantes más allá de la fonemización de tugaphone.
- No se dispone de información sobre sesgos de género, edad o prosodia en los datos de entrenamiento.
- Riesgo de alucinación no aplica en el sentido de texto generado, pero sí puede producir pronunciaciones incorrectas en palabras fuera del dominio o nombres propios.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del checkpoint upstream (logus2k/kokoro_tts_eu_pt), ya que la model card indica que la licencia se declara en el repositorio original.
- El modelo depende del ecosistema phoonnx y scriptconv para el front-end de texto; su uso fuera de ese stack requiere replicar la fonemización IPA.
- No se documentan límites de longitud de texto de entrada ni comportamiento en textos muy largos.
- La información sobre parámetros, cuantización y rendimiento es escasa, lo que limita la evaluación rigurosa antes de un despliegue en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/styletts2-tuga-kokoro-pt
- Modelo upstream: https://huggingface.co/logus2k/kokoro_tts_eu_pt
- Librería phoonnx: https://github.com/TigreGotico/phoonnx
- Librería scriptconv: https://github.com/TigreGotico/scriptconv
- Fonemizador tugaphone: https://github.com/TigreGotico/tugaphone
- Colección StyleTTS2 de Phoonnx: https://huggingface.co/collections/Phoonnx/styletts2-6af8ea97037f3d7eaf4b89c7
