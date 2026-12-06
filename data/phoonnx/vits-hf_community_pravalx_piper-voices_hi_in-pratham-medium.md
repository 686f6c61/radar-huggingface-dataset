# Phoonnx/vits-hf_community_PravalX_piper-voices_hi_IN-pratham-medium

## Resumen

Este repositorio no contiene un modelo de lenguaje, sino un modelo de síntesis de voz (text-to-speech) de arquitectura VITS, empaquetado por Phoonnx para su uso con su librería ONNX de TTS. El modelo original procede del proyecto Piper, concretamente de la voz `hi_IN/pratham/medium` del repositorio `PravalX/piper-voices`, y está orientado a la síntesis de voz en hindi (hi-IN). Phoonnx se limita a reempaquetar los pesos en formato ONNX y a integrarlos en su ecosistema de voces, que incluye el plugin `ovos-tts-plugin-phoonnx` para asistentes OVOS.

La relevancia de este artefacto es práctica: ofrece una voz en hindi lista para desplegar en pipelines de TTS basados en ONNX, con un tamaño de repositorio de aproximadamente 0,1 GB, lo que facilita su ejecución en entornos con recursos limitados. No es un modelo generativo de texto ni un LLM, por lo que no dispone de ventana de contexto, parámetros en el sentido habitual de transformers ni capacidades de razonamiento.

La ficha se ha elaborado exclusivamente a partir de la model card y los metadatos del repositorio. Cualquier dato no documentado se marca como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (text-to-speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS, no LLM) |
| Tipos de cuantizacion | no disponible (pesos ONNX; el repo indica formato ONNX) |
| Idiomas soportados | hindi (hi-IN) |
| Licencia | other (la model card upstream declara "cc") |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak, alfabeto IPA |
| Autor original | PravalX |
| Empaquetador | Phoonnx |
| Libreria | phoonnx |
| Tamano del repositorio | 0,1 GB |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura VITS, un sistema de síntesis de voz de extremo a extremo que combina un codificador de texto, un prior variacional, un decodificador generativo y un discriminador adversarial durante el entrenamiento. VITS produce audio de forma directa a partir de fonemas, sin necesidad de un vocoder separado en la inferencia. En este repositorio, los pesos se distribuyen en formato ONNX para su ejecución con la librería phoonnx.

No se dispone de información sobre el corpus de entrenamiento, el número de horas de audio, la composición del dataset ni si se aplicaron técnicas de ajuste como RLHF o DPO (no aplicables habitualmente en TTS). La model card indica que la entrada de texto se convierte a fonemas mediante espeak-ng y que la normalización y conversión de texto la realiza la librería scriptconv a través del fonemizador `EspeakPhonemizer`. No se documentan innovaciones técnicas adicionales más allá del empaquetado para phoonnx y su integración con OVOS.

## Capacidades

- Síntesis de voz en hindi (hi-IN) a partir de texto escrito.
- Conversión de texto a fonemas IPA mediante espeak-ng (o el port espyak incluido en el extra `phoonnx[espeak]`).
- Generación de audio WAV mediante la API `synthesize_wav` de phoonnx.
- Integración con el ecosistema OVOS a través del plugin `ovos-tts-plugin-phoonnx`.
- Ejecución en navegador mediante phoonnx.js (según la documentación del proyecto).
- No soporta tool calling, function calling, agentes ni razonamiento multi-step (no es un LLM).
- No dispone de modo thinking, visión ni audio de entrada.
- Capacidades multilingües: únicamente hindi; no se documentan otros idiomas.

## Casos de uso

- Asistentes de voz en hindi: el modelo puede integrarse en OVOS configurando el plugin `ovos-tts-plugin-phoonnx` con la voz `piper_community/PravalX/hi-IN_pratham`, lo que permite respuestas habladas en hindi en asistentes domésticos o de escritorio.
- Lectura de contenido en hindi: conversión de artículos, noticias o documentación a audio mediante la API `synthesize_wav`, adecuada por el tamaño reducido del modelo (0,1 GB) y su formato ONNX.
- Accesibilidad: generación de audio para personas con discapacidad visual que consuman contenido en hindi, ejecutando el modelo en local sin dependencia de servicios en la nube.
- Sistemas de anuncios o avisos automatizados: síntesis de mensajes cortos en hindi en aplicaciones de transporte, comercio o atención al público, donde la latencia de un modelo VITS es baja.
- Integración en aplicaciones web: mediante phoonnx.js, el modelo puede ejecutarse en el navegador para interfaces de lectura en voz alta en hindi, con la demo disponible en tigregotico.pt/demo.
- Prototipado de pipelines TTS: al estar empaquetado para phoonnx y scriptconv, sirve como base para experimentar con normalización de texto y fonemización en hindi antes de escalar a otras voces o idiomas.
- Generación de audiolibros o pódcasts en hindi a pequeña escala: el modelo permite sintetizar texto por lotes con la API de Python, aunque la calidad y naturalidad dependerán de la voz original de Piper.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación; por el tamaño del repositorio (0,1 GB) es previsible que quepa en GPUs de gama baja, pero no se confirma.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; el formato ONNX y el tamaño reducido sugieren que podría ejecutarse en CPU y en GPUs de consumo, pero no se documenta.
- Opciones de despliegue: phoonnx (Python), phoonnx.js (navegador), plugin `ovos-tts-plugin-phoonnx` para OVOS. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vits-hf_community_PravalX_piper-voices_hi_IN-pratham-medium (este) | VITS | hi-IN | ONNX (phoonnx) | other (upstream "cc") | Hugging Face, 91 descargas |
| Otras voces Piper hi_IN | VITS | hi-IN | ONNX | variable según voz | Repositorio Piper / PravalX |
| Otras voces empaquetadas por Phoonnx | VITS | varios | ONNX | other | Colección VITS de Phoonnx |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Modelo exclusivamente de texto a voz en hindi; no procesa otros idiomas ni tareas de lenguaje natural.
- La calidad de la síntesis depende de la fonemización con espeak-ng; la model card advierte que el port espyak puede pronunciar mal algunas palabras por diferencias en los fonemas.
- Requiere instalar espeak-ng en el sistema o el extra `phoonnx[espeak]`; sin ello, el modelo no funciona correctamente.
- Licencia declarada como "other" en este repositorio y "cc" en la model card upstream; es necesario verificar los términos exactos antes de un uso comercial, ya que no se especifica la variante concreta de Creative Commons.
- No se documentan sesgos, riesgos de alucinación (no aplica a TTS) ni limitaciones de contexto.
- El repositorio tiene un número muy bajo de descargas (91) y ningún "like", lo que sugiere poca validación por parte de la comunidad.
- No se especifican requisitos de hardware ni latencias, lo que dificulta planificar un despliegue en producción sin pruebas previas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Phoonnx/vits-hf_community_PravalX_piper-voices_hi_IN-pratham-medium
- Modelo upstream: https://huggingface.co/PravalX/piper-voices/tree/main/hi/hi_IN/pratham/medium
- Colección VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
- Librería phoonnx: https://github.com/TigreGotico/phoonnx
- Librería scriptconv: https://github.com/TigreGotico/scriptconv
- phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
