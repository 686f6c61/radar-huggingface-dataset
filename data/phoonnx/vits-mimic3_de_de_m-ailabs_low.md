# Phoonnx/vits-mimic3_de_DE_m-ailabs_low

## Resumen

El modelo `vits-mimic3_de_DE_m-ailabs_low` es un sistema de síntesis de voz (text-to-speech) en alemán, empaquetado por Phoonnx para su librería ONNX de TTS. El modelo original fue desarrollado por Mycroft AI como parte de su colección de voces para Mimic 3, y esta versión es una conversión a formato ONNX que permite su ejecución en Python y en el asistente de voz OVOS. Se trata de una voz femenina o masculina (el nombre "m-ailabs" sugiere el corpus M-AILABS) de calidad "low", lo que implica un modelo compacto y rápido, adecuado para entornos con recursos limitados o aplicaciones en tiempo real.

La arquitectura subyacente es VITS (Variational Inference for Text-to-Speech), un modelo generativo end-to-end que combina un codificador de texto, un predictor de duración, un flujo normalizador y un decodificador basado en HiFi-GAN para generar formas de onda directamente desde fonemas. El modelo acepta como entrada fonemas en alfabeto IPA generados por el fonemizador gruut, y está entrenado específicamente para alemán estándar (de-DE). Su tamaño de repositorio es de 0,1 GB, lo que lo hace extremadamente ligero y fácil de desplegar.

La relevancia actual de este modelo radica en su licencia CC-BY-SA-4.0, que permite uso comercial y modificación siempre que se comparta igual, y en su integración con el ecosistema OVOS (Open Voice OS) y phoonnx, lo que facilita su uso en asistentes de voz de código abierto. Es una opción práctica para desarrolladores que necesitan TTS en alemán sin depender de servicios en la nube, con un modelo pequeño que puede ejecutarse en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (Variational Inference for Text-to-Speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS, entrada de texto variable) |
| Tipos de cuantizacion | no disponible (formato ONNX, posible cuantización a int8 no documentada) |
| Idiomas soportados | alemán (de-DE) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | ONNX |
| Tamano del repositorio | 0,1 GB |
| Entrada de texto | fonemas gruut, alfabeto IPA |
| Autor original | Mycroft AI |
| Empaquetador | Phoonnx |

## Arquitectura y entrenamiento

VITS es una arquitectura end-to-end para síntesis de voz que integra un codificador de texto basado en transformers, un predictor de duración estocástico, un flujo normalizador para modelar la variabilidad prosódica y un decodificador generativo basado en HiFi-GAN que produce la forma de onda directamente. A diferencia de los sistemas TTS en cascada (texto a fonemas, fonemas a mel-espectrograma, mel a audio), VITS optimiza todo el pipeline conjuntamente, lo que resulta en una síntesis más natural y con menos artefactos.

No se dispone de información sobre el número exacto de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El modelo original de Mycroft AI fue entrenado con el corpus M-AILABS (M-AILABS Speech Dataset), que contiene audiolibros y grabaciones en varios idiomas, incluyendo alemán. La variante "low" indica una configuración reducida en tamaño y capacidad, orientada a inferencia rápida en CPU. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal en la información proporcionada.

## Capacidades

- Síntesis de voz en alemán (de-DE) a partir de texto escrito, generando audio en formato WAV.
- Conversión de texto a fonemas IPA mediante el fonemizador gruut, lo que permite una pronunciación más precisa que la síntesis basada en caracteres.
- Generación de audio de calidad "low", adecuada para aplicaciones donde la inteligencia artificial de voz no requiere alta fidelidad.
- Integración con la librería phoonnx para Python y con el asistente de voz OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- No soporta tool calling, function calling ni razonamiento multi-paso (es un modelo puramente TTS).
- No tiene capacidades multilingües más allá del alemán.
- No dispone de modo "thinking", visión, audio de entrada ni otras capacidades especiales.

## Casos de uso

- Asistentes de voz de código abierto: el modelo se integra en OVOS mediante el plugin de phoonnx, permitiendo respuestas habladas en alemán en un asistente doméstico sin depender de la nube. Su tamaño reducido (0,1 GB) facilita su ejecución en dispositivos como Raspberry Pi.
- Lectura de textos en aplicaciones de accesibilidad: se puede utilizar para convertir artículos, correos o notificaciones en audio para usuarios con discapacidad visual, gracias a su bajo consumo de recursos y su licencia permisiva.
- Generación de avisos y anuncios automatizados: en sistemas de megafonía o aplicaciones de domótica, el modelo puede sintetizar mensajes dinámicos en alemán (por ejemplo, "La puerta principal está abierta") con latencia baja al ejecutarse en CPU.
- Prototipado rápido de interfaces de voz: desarrolladores que necesitan un TTS en alemán para pruebas de concepto pueden usar este modelo sin entrenamiento adicional, simplemente instalando phoonnx y scriptconv.
- Integración en pipelines de CI/CD para pruebas de audio: el modelo puede generar muestras de audio de referencia en pruebas automatizadas de sistemas de reconocimiento de voz o de calidad de audio.
- Educación y aprendizaje de idiomas: el modelo puede leer frases en alemán para aplicaciones de práctica de pronunciación, aunque su calidad "low" lo hace más adecuado para ejercicios básicos que para enseñanza avanzada.
- Sistemas de respuesta interactiva de voz (IVR) en alemán: para menús telefónicos simples, el modelo puede sintetizar mensajes pregrabados dinámicamente, reduciendo la necesidad de grabaciones humanas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al ser un modelo ONNX de 0,1 GB, puede ejecutarse en CPU sin GPU dedicada. En GPU, la VRAM necesaria es inferior a 1 GB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM (por ejemplo, NVIDIA GTX 1050, RTX 2060, RTX 4090) o incluso integradas. Para CPU, cualquier procesador moderno es suficiente.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo actual e incluso en placas como Raspberry Pi 4/5.
- Opciones de despliegue: phoonnx (Python), OVOS mediante `ovos-tts-plugin-phoonnx`, y potencialmente ONNX Runtime para integración en otras aplicaciones.
- Latencia y throughput estimados: no disponibles en la información proporcionada, pero al ser un modelo "low" y ONNX, se espera latencia baja (del orden de decenas de milisegundos por frase corta en CPU moderna).

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Licencia | Formato | Tamaño | Disponibilidad |
|---|---|---|---|---|---|---|
| vits-mimic3_de_DE_m-ailabs_low (este) | VITS | Alemán (de-DE) | CC-BY-SA-4.0 | ONNX | 0,1 GB | Hugging Face, phoonnx |
| mimic3-voices de_DE m-ailabs (original) | VITS | Alemán (de-DE) | CC-BY-SA-4.0 | TensorFlow Lite / otros | similar | GitHub MycroftAI |
| Coqui TTS VITS de | VITS | Alemán | MPL-2.0 (según modelo) | PyTorch | variable | Coqui TTS |
| Piper TTS de_DE | VITS (variante) | Alemán | MIT (código), modelos varios | ONNX | variable | GitHub rhasspy/piper |

No se dispone de datos de rendimiento comparativo (MOS, latencia) en la información proporcionada. La comparativa se basa en características técnicas y disponibilidad.

## Limitaciones y advertencias

- Calidad de audio "low": el modelo está diseñado para ser ligero y rápido, por lo que la naturalidad y fidelidad del audio son inferiores a modelos TTS de mayor tamaño. Puede presentar artefactos o prosodia monótona.
- Sesgos conocidos: al estar entrenado con el corpus M-AILABS, que contiene audiolibros y grabaciones de dominio público, puede reflejar sesgos de género, edad o estilo de los hablantes originales. No se documentan medidas de mitigación.
- Riesgo de alucinación: en TTS, el riesgo se traduce en pronunciaciones incorrectas o ininteligibles para palabras fuera del vocabulario o nombres propios, especialmente si el fonemizador gruut no las maneja bien.
- Limitaciones de contexto o idioma: solo soporta alemán estándar (de-DE). No maneja otros idiomas ni variantes dialectales. La entrada debe ser texto en alemán; caracteres especiales o abreviaturas pueden requerir normalización previa por scriptconv.
- Restricciones de licencia: CC-BY-SA-4.0 permite uso comercial, pero obliga a compartir las obras derivadas bajo la misma licencia y a dar atribución. Esto puede ser problemático para productos propietarios que no quieran liberar su código.
- Caveat para producción: el modelo está empaquetado para phoonnx, una librería en estado "pre" (pip install --pre). La estabilidad de la API no está garantizada. Además, el repositorio tiene pocas descargas (100) y nula interacción (0 likes), lo que sugiere poca validación comunitaria.
- No se dispone de información sobre el rendimiento en términos de MOS (Mean Opinion Score) ni comparativas objetivas con otros modelos.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/vits-mimic3_de_DE_m-ailabs_low
- Repositorio original de Mycroft AI: https://github.com/MycroftAI/mimic3-voices/tree/master/voices/de_DE/m-ailabs_low
- Librería phoonnx: https://github.com/TigreGotico/phoonnx
- Librería scriptconv: https://github.com/TigreGotico/scriptconv
- Colección VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
- Proyecto OVOS: https://github.com/OpenVoiceOS (no enlazado directamente en la model card, pero mencionado)
