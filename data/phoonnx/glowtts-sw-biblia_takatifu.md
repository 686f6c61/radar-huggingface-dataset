# Phoonnx/glowtts-sw-biblia_takatifu

## Resumen

Glow-TTS sw-biblia_takatifu es un modelo de síntesis de voz (text-to-speech) en suajili, empaquetado en formato ONNX para la librería phoonnx. El modelo original procede de Larynx v1.0 de Rhasspy, un proyecto de TTS de código abierto orientado a voces de baja latencia y despliegue local. Phoonnx se limita a reempaquetar los pesos originales para su ejecución con ONNX Runtime, añadiendo un front-end de texto basado en gruut que convierte el texto en fonemas IPA antes de la síntesis.

La arquitectura es Glow-TTS, un modelo de síntesis no autorregresivo basado en normalizing flows que genera espectrogramas mel a partir de fonemas, combinado con el vocoder HiFi-GAN multi-VCTK small para convertir el espectrograma en audio. El repositorio ocupa 0,1 GB y está pensado para síntesis de frases cortas en suajili, con un único hablante y sin capacidades de clonación de voz ni control de estilo.

Su relevancia es acotada: cubre un idioma de bajos recursos (suajili) con un modelo ligero que puede ejecutarse en CPU, integrable en asistentes de voz OVOS/Mycroft mediante el plugin ovos-tts-plugin-phoonnx. No es un modelo de propósito general ni un LLM; es un componente de un pipeline de voz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Glow-TTS (normalizing flow, no autorregresivo) + vocoder HiFi-GAN multi-VCTK small |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (TTS por fonemas, sin ventana de contexto) |
| Tipos de cuantizacion | no disponible (pesos ONNX; el repo no documenta variantes cuantizadas) |
| Idiomas soportados | suajili (sw) |
| Licencia | other (sin licencia registrada; verificar upstream en Rhasspy Larynx v1.0) |
| Formato de pesos | ONNX (modelo y vocoder empaquetados para phoonnx) |

## Arquitectura y entrenamiento

Glow-TTS es un modelo de síntesis de voz no autorregresivo que emplea normalizing flows para mapear fonemas a espectrogramas mel de forma paralela, evitando la decodificación secuencial de los modelos autoregresivos tipo Tacotron. Incluye un mecanismo de alineamiento monotónico (MAS) que aprende la alineación texto-audio sin supervisión explícita. El front-end de texto usa gruut (GruutPhonemizer de scriptconv) para normalizar el texto y convertirlo en fonemas IPA, que son la entrada del modelo. La salida es un espectrograma que el vocoder HiFi-GAN multi-VCTK small transforma en forma de onda.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF/DPO (no aplicables a un modelo TTS). El nombre del modelo ("biblia_takatifu") sugiere que el corpus de entrenamiento procede de la Biblia en suajili, aunque esto no se confirma en la model card. El modelo original fue entrenado por Rhasspy y publicado en Larynx v1.0; phoonnx solo lo reempaqueta en ONNX.

## Capacidades

- Síntesis de voz en suajili a partir de texto escrito, con salida en formato WAV.
- Conversión de texto a fonemas IPA mediante gruut, con normalización previa del texto.
- Generación de espectrogramas mel y conversión a audio mediante HiFi-GAN.
- Integración con asistentes de voz OVOS/Mycroft a través del plugin ovos-tts-plugin-phoonnx.
- Ejecución en CPU mediante ONNX Runtime, sin necesidad de GPU.
- Voz de un único hablante; no soporta clonación ni control de estilo.
- No soporta tool calling, agentes, visión ni razonamiento multi-paso (no es un LLM).

## Casos de uso

- Asistentes de voz locales en suajili: el modelo se integra en OVOS/Mycroft mediante el plugin ovos-tts-plugin-phoonnx y permite respuestas habladas en suajili sin depender de servicios en la nube, gracias a su ejecución en CPU con ONNX Runtime.
- Lectura de textos en suajili: dado que el corpus de entrenamiento parece basado en la Biblia en suajili, el modelo es adecuado para lectura de pasajes bíblicos y textos religiosos con pronunciación consistente.
- Accesibilidad para hablantes de suajili: conversión de contenido escrito (noticias, avisos, documentación) a audio para personas con discapacidad visual, en entornos sin conectividad.
- Sistemas de anuncios y avisos automatizados: generación de mensajes de voz pregrabados para servicios de atención telefónica o megafonía en regiones de habla suajili.
- Prototipado de pipelines TTS: al ser un modelo ligero (0,1 GB) y ejecutable en CPU, sirve para validar arquitecturas de voz antes de invertir en modelos comerciales o de mayor tamaño.
- Investigación en TTS de bajos recursos: como ejemplo de modelo Glow-TTS entrenado para un idioma africano, útil para estudiar transferencia de voz y fonemización en suajili.
- Educación y aprendizaje de idiomas: generación de audio de pronunciación para materiales didácticos de suajili.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo está pensado para inferencia en CPU con ONNX Runtime. El repositorio completo ocupa 0,1 GB, por lo que la huella en memoria es reducida.
- GPU recomendadas: no necesarias; cualquier GPU con soporte ONNX Runtime podría acelerar la inferencia, pero no se documentan requisitos.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna, aunque el caso de uso previsto es CPU.
- Opciones de despliegue: phoonnx (Python), plugin ovos-tts-plugin-phoonnx para OVOS/Mycroft. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo TTS).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Tamano | Licencia | Formato |
|---|---|---|---|---|---|
| glowtts-sw-biblia_takatifu (este) | Glow-TTS + HiFi-GAN | suajili | 0,1 GB | other | ONNX |
| Larynx v1.0 (upstream) | Glow-TTS + HiFi-GAN | múltiples | no disponible | no disponible | tar.gz (original) |
| Piper (rhasspy) | VITS | múltiples | variable | MIT (mayoría) | ONNX |
| Coqui TTS | Tacotron2/Glow-TTS/VITS | múltiples | variable | MPL 2.0 | varios |

La comparativa se limita a alternativas de la misma categoría (TTS ligero para despliegue local). No se dispone de datos de rendimiento comparativo (MOS, latencia) en la información proporcionada.

## Limitaciones y advertencias

- Licencia sin registrar: la model card indica "other" y recomienda verificar la licencia upstream en Rhasspy Larynx v1.0 antes de cualquier uso, especialmente comercial.
- Idioma único: solo suajili; no soporta otros idiomas ni code-switching.
- Voz única: no permite clonación, control de estilo ni selección de hablante.
- Corpus probablemente bíblico: el dominio de entrenamiento puede limitar la naturalidad en textos técnicos, coloquiales o con terminología moderna.
- Riesgo de pronunciación incorrecta en palabras fuera del vocabulario de entrenamiento o en siglas y números.
- Modelo de síntesis, no de razonamiento: no genera texto, no responde preguntas ni ejecuta herramientas.
- Sin datos de benchmarks ni evaluación de calidad (MOS) publicados.
- Dependencia de gruut y scriptconv para el front-end; cambios en estas librerías pueden afectar la fonemización.
- Fecha de creación futura en los metadatos (2026): verificar la integridad y procedencia del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/glowtts-sw-biblia_takatifu
- Upstream (Rhasspy Larynx v1.0): https://github.com/rhasspy/larynx/releases/download/v1.0/sw_biblia_takatifu-glow_tts.tar.gz
- Librería phoonnx: https://github.com/TigreGotico/phoonnx
- Librería scriptconv: https://github.com/TigreGotico/scriptconv
- Colección Glow-TTS de phoonnx: https://huggingface.co/collections/Phoonnx/glow-tts-6af8ea830386ac5f126ba7e3
- Vocoder HiFi-GAN multi-VCTK small: https://huggingface.co/Phoonnx/hifigan-multi-vctk-small
