# Phoonnx/vits-hf_community_agentvibes_piper-custom-voices_16Speakers

## Resumen

Este repositorio contiene un modelo de síntesis de voz (text-to-speech) basado en la arquitectura VITS, empaquetado por Phoonnx para su uso con la librería ONNX del mismo nombre. El modelo original proviene del proyecto agentvibes/piper-custom-voices y ha sido adaptado para funcionar dentro del ecosistema phoonnx, que incluye integración con OVOS (Open Voice OS) y soporte para navegador mediante phoonnx.js.

El modelo está especializado en la generación de voz en inglés a partir de fonemas espeak en alfabeto IPA, con soporte para 16 hablantes distintos. Su tamaño de repositorio es de 0,1 GB, lo que lo hace extremadamente ligero y adecuado para despliegues en dispositivos con recursos limitados, asistentes de voz locales y aplicaciones de síntesis en tiempo real.

La relevancia actual de este modelo radica en su naturaleza open source (licencia Apache 2.0), su formato ONNX optimizado para inferencia eficiente y su integración con el stack de asistentes de voz OVOS. Es una opción práctica para desarrolladores que necesitan un motor TTS local, multihablante y de bajo consumo, sin depender de servicios en la nube.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS, no de lenguaje) |
| Tipos de cuantización | no disponible (formato ONNX; se desconoce si existen variantes cuantizadas) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak en alfabeto IPA |
| Número de hablantes | 16 |
| Tamaño del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

VITS es una arquitectura de síntesis de voz end-to-end que combina un encoder de texto, un prior variacional, un decoder basado en flujos normalizadores y un discriminador adversarial multiperiodo para el entrenamiento. Este enfoque permite generar audio de alta calidad directamente desde fonemas sin necesidad de un vocoder separado, lo que simplifica el pipeline de inferencia y reduce la latencia.

El modelo original fue desarrollado por agentvibe dentro del proyecto piper-custom-voices, orientado a voces personalizadas para el motor Piper. Phoonnx se ha encargado de empaquetarlo en formato ONNX y de integrar el front-end de texto mediante la librería scriptconv, que utiliza el fonemizador EspeakPhonemizer para convertir texto normalizado en fonemas IPA. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o fine-tuning específico. La model card no detalla innovaciones técnicas adicionales más allá de la propia arquitectura VITS y el pipeline de fonemización.

## Capacidades

- Síntesis de voz en inglés a partir de texto, con conversión interna a fonemas espeak (IPA).
- Soporte de 16 hablantes distintos, seleccionables mediante la carga de la voz correspondiente.
- Generación de audio en formato WAV mediante la API de phoonnx (`synthesize_wav`).
- Integración con OVOS a través del plugin `ovos-tts-plugin-phoonnx`, configurable en `mycroft.conf`.
- Ejecución en navegador mediante phoonnx.js, con demo disponible en tigregotico.pt/demo.
- Normalización y conversión de texto mediante scriptconv, incluyendo el extra `scriptconv[espeak]`.
- No soporta tool calling, function calling ni razonamiento multi-paso (no es un modelo de lenguaje).
- No dispone de modo thinking, visión ni audio de entrada.
- Capacidad multilingüe limitada exclusivamente al inglés.

## Casos de uso

- Asistentes de voz locales en OVOS: el modelo se integra directamente como plugin TTS, permitiendo respuestas habladas en inglés sin conexión a internet, gracias a su formato ONNX ligero y su compatibilidad con el stack OVOS.
- Síntesis de voz en aplicaciones de escritorio: mediante la API de phoonnx en Python, se puede generar audio WAV para lectores de pantalla, notificaciones o interfaces conversacionales, con selección entre 16 voces distintas.
- Generación de audio para contenido educativo: producción de narraciones en inglés con múltiples hablantes para cursos, audiolibros o materiales de aprendizaje de idiomas, aprovechando la variedad de voces disponibles.
- Prototipado rápido de interfaces de voz: al ser un modelo de 0,1 GB y licencia Apache 2.0, es adecuado para pruebas de concepto y desarrollo de asistentes conversacionales sin costes de infraestructura elevados.
- Síntesis en navegador: mediante phoonnx.js, se puede integrar TTS en aplicaciones web sin backend, ofreciendo respuestas habladas en tiempo real en inglés directamente en el cliente.
- Accesibilidad web: generación de audio para personas con discapacidad visual o dificultades de lectura, con la posibilidad de elegir entre 16 voces para adaptarse a preferencias del usuario.
- Sistemas embebidos y dispositivos IoT: el reducido tamaño del modelo y su formato ONNX permiten su despliegue en hardware con recursos limitados, como Raspberry Pi u otros dispositivos de borde, para asistentes de voz locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; dado el tamaño del repositorio (0,1 GB), se estima un consumo muy bajo, inferior a 1 GB en la mayoría de configuraciones.
- GPU recomendadas: no se especifican; el modelo está optimizado para CPU mediante ONNX Runtime, y puede ejecutarse en GPU convencionales (GTX 1050, RTX 2060, etc.) sin problemas.
- Cabe en cualquier GPU de consumo actual e incluso en dispositivos sin GPU dedicada, al ser un modelo de síntesis de voz ligero.
- Opciones de despliegue: phoonnx (Python), OVOS mediante `ovos-tts-plugin-phoonnx`, phoonnx.js para navegador, y ONNX Runtime directamente.
- Latencia y throughput estimados: no disponibles en la información proporcionada; dependerá del hardware y de la longitud del texto a sintetizar.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|---|
| Phoonnx vits-hf_community_agentvibes_piper-custom-voices_16Speakers | VITS | no disponible | no aplica | en | Apache 2.0 | ONNX |
| Piper (voces estándar) | VITS | no disponible | no aplica | múltiples | MIT / varias | ONNX |
| Coqui TTS (VITS) | VITS | variable | no aplica | múltiples | MPL 2.0 | PyTorch / ONNX |
| Bark | Transformer | ~1B | no aplica | múltiples | MIT | PyTorch |

La comparativa se basa en características generales de modelos TTS open source ampliamente conocidos. No se dispone de datos de rendimiento comparativo específicos para este modelo en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta inglés; no está entrenado para otros idiomas.
- La entrada debe ser texto en inglés que se fonemiza con espeak-ng; si se usa el port espyak, algunos fonemas pueden diferir y provocar pronunciaciones incorrectas.
- Requiere la instalación de espeak-ng o del extra `phoonnx[espeak]` para el correcto funcionamiento del front-end de texto.
- No es un modelo de lenguaje: no genera texto, no razona y no soporta tool calling ni agentes.
- Riesgo de alucinación no aplica en el sentido de generación de texto, pero puede producir pronunciaciones erróneas en palabras poco comunes o nombres propios.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la procedencia de las voces originales del proyecto agentvibes/piper-custom-voices por posibles restricciones adicionales.
- No se dispone de información sobre sesgos de género, acento o etnia en las 16 voces incluidas.
- El modelo está empaquetado para phoonnx; su uso fuera de este ecosistema requeriría adaptar el pipeline de inferencia ONNX y el front-end de fonemas.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/vits-hf_community_agentvibes_piper-custom-voices_16Speakers
- Repositorio upstream: https://huggingface.co/agentvibes/piper-custom-voices
- Librería phoonnx: https://github.com/TigreGotico/phoonnx
- Librería scriptconv: https://github.com/TigreGotico/scriptconv
- phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
- Colección VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
