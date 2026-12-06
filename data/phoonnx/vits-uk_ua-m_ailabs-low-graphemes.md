# Phoonnx/vits-uk_ua-m_ailabs-low-graphemes

## Resumen

El modelo `vits-uk_ua-m_ailabs-low-graphemes` es un sistema de síntesis de voz (text-to-speech) en ucraniano (variante `uk-UA`) basado en la arquitectura VITS, desarrollado originalmente por Mycroft AI para su proyecto Mimic3 y empaquetado por Phoonnx para su librería de inferencia ONNX. El modelo toma como entrada directamente los caracteres del texto (front-end de grafemas, sin fonemización explícita) y genera audio en formato WAV. Es la variante "low" del voice set de AILabs para ucraniano, lo que implica un modelo de menor tamaño y calidad de audio reducida respecto a la variante "high".

El modelo resuelve el problema de la síntesis de voz offline en ucraniano dentro del ecosistema OVOS/Mycroft, permitiendo integrar TTS local en asistentes de voz sin depender de servicios en la nube. Su relevancia actual radica en que es una de las pocas opciones de TTS en ucraniano empaquetadas en ONNX para inferencia ligera, con un tamaño de repositorio de solo 0,1 GB, lo que facilita su despliegue en dispositivos de recursos limitados.

No se dispone de información sobre el número de parámetros, la longitud de contexto (no aplica a TTS) ni los datos de entrenamiento en la información proporcionada. La licencia es CC-BY-SA-4.0, heredada del repositorio upstream de Mycroft AI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (end-to-end text-to-speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS) |
| Tipos de cuantizacion | no disponible (pesos en ONNX) |
| Idiomas soportados | ucraniano (uk-UA) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | ONNX |
| Entrada de texto | caracteres (front-end de grafemas) |
| Tamano del repositorio | 0,1 GB |
| Pipeline | text-to-speech |
| Libreria | phoonnx |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech), un modelo generativo condicional que combina un encoder de texto, un prior variacional, un decoder basado en flujos normalizadores y un discriminador adversarial para el entrenamiento. VITS permite síntesis end-to-end sin necesidad de un vocoder separado, produciendo audio directamente a partir de la representación del texto.

El front-end de texto es de tipo grafemas: phoonnx delega en `scriptconv` (concretamente en `GraphemePhonemizer`) la normalización y conversión del texto a la secuencia de entrada del modelo, sin fonemización lingüística explícita. El modelo es la variante "low" del voice set `m-ailabs_low` de Mycroft AI, lo que sugiere un compromiso entre calidad y tamaño. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO (no aplicables habitualmente a TTS). Tampoco se detallan innovaciones técnicas adicionales más allá de las propias de VITS.

## Capacidades

- Síntesis de voz (text-to-speech) en ucraniano a partir de texto escrito.
- Entrada directa de caracteres (front-end de grafemas), sin necesidad de transcripción fonética manual.
- Generación de audio en formato WAV mediante la API `synthesize_wav`.
- Integración con el ecosistema OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Inferencia local en ONNX, sin dependencia de servicios en la nube.
- No soporta tool calling, function calling ni razonamiento multi-paso (no es un modelo de lenguaje).
- No soporta visión, audio de entrada ni modo thinking.
- Capacidad multilingüe limitada exclusivamente al ucraniano.

## Casos de uso

- Asistentes de voz offline en ucraniano: el modelo se integra en OVOS mediante `ovos-tts-plugin-phoonnx` y permite que un asistente local responda en ucraniano sin conexión a internet, gracias a su inferencia ONNX ligera.
- Lectura de notificaciones y alertas en sistemas embebidos: con un repositorio de 0,1 GB, puede desplegarse en dispositivos de recursos limitados (Raspberry Pi, routers, etc.) para leer mensajes del sistema en ucraniano.
- Accesibilidad para personas con discapacidad visual: conversión de texto a voz en ucraniano para lectores de pantalla y aplicaciones de accesibilidad que requieran síntesis local.
- Automatización de anuncios en transporte público o comercios: generación de avisos pregrabados o dinámicos en ucraniano para sistemas de megafonía, usando la API de síntesis a WAV.
- Prototipado de interfaces conversacionales en ucraniano: desarrolladores que necesiten un TTS rápido para pruebas de concepto de chatbots o IVR sin incurrir en costes de API en la nube.
- Generación de audiolibros o contenido educativo en ucraniano: síntesis por lotes de texto a WAV para materiales de aprendizaje, aprovechando la licencia CC-BY-SA-4.0 para uso no comercial o con atribución.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio (0,1 GB) sugiere un modelo muy ligero que probablemente cabe en CPU sin GPU.
- GPU recomendadas: no disponible; por el tamaño, no requiere GPU dedicada.
- Cabe en consumer GPU: sí, previsiblemente en cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: phoonnx (Python), OVOS mediante `ovos-tts-plugin-phoonnx`, inferencia ONNX Runtime.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Tamano | Licencia | Formato |
|---|---|---|---|---|---|
| vits-uk_ua-m_ailabs-low-graphemes (este) | VITS | uk-UA | 0,1 GB | CC-BY-SA-4.0 | ONNX |
| Otras variantes VITS de Phoonnx | VITS | varios | no disponible | según upstream | ONNX |
| Modelos TTS de Mycroft Mimic3 (upstream) | VITS | varios | no disponible | CC-BY-SA-4.0 | varios |

No se dispone de datos de rendimiento comparativo (MOS, latencia) en la información proporcionada para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Modelo exclusivamente en ucraniano (uk-UA); no soporta otros idiomas.
- Variante "low": calidad de audio inferior a la variante "high" del mismo voice set, con posible menor naturalidad y mayor artefactos.
- Front-end de grafemas: al no usar fonemización lingüística, puede producir pronunciaciones incorrectas en palabras con ortografía irregular o extranjerismos.
- Riesgo de alucinación acústica: como todo modelo generativo de voz, puede producir artefactos o pronunciaciones erróneas en entradas atípicas (números, siglas, símbolos).
- Licencia CC-BY-SA-4.0: permite uso comercial pero exige atribución y compartir bajo la misma licencia las obras derivadas; revisar compatibilidad con el producto.
- No es un modelo de lenguaje: no soporta razonamiento, tool calling ni agentes.
- No se dispone de información sobre sesgos de género, acento o prosodia en la documentación proporcionada.
- El modelo fue creado en 2026-11-16 y actualizado en 2026-11-17; con solo 87 descargas, la validación comunitaria es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/vits-uk_ua-m_ailabs-low-graphemes
- Upstream (Mycroft AI): https://github.com/MycroftAI/mimic3-voices/tree/master/voices/uk_UK/m-ailabs_low
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Colección VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
