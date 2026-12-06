# Phoonnx/vits-piper_en_US-lessac-low

## Resumen

`Phoonnx/vits-piper_en_US-lessac-low` es un modelo de síntesis de voz (text-to-speech) basado en la arquitectura VITS, empaquetado en formato ONNX para su uso con la librería phoonnx. El modelo original procede de Rhasspy, concretamente de la variante `en_US/lessac/low` del repositorio `rhasspy/piper-voices`, y ha sido reempaquetado por Phoonnx para integrarse en su ecosistema de TTS en Python y en el asistente OVOS. Resuelve el problema de la síntesis de voz local y ligera para inglés estadounidense, sin dependencia de servicios en la nube.

Se trata de una variante de baja calidad (low) del modelo Lessac, lo que implica un tamaño reducido (el repositorio completo ocupa 0,1 GB) y una huella de cómputo mínima, a costa de una fidelidad acústica inferior a las variantes medium o high. La entrada de texto no es texto plano directo, sino fonemas en alfabeto IPA generados mediante espeak-ng, lo que condiciona el pipeline de uso.

Es relevante para desarrolladores que necesitan un motor TTS embebible, offline y con licencia MIT, especialmente en el contexto de asistentes de voz locales como OVOS o Mycroft. No es un modelo de propósito general ni compite con sistemas TTS neuronales de gran escala, sino que cubre el nicho de síntesis rápida y de bajo consumo en dispositivos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (end-to-end TTS, variacional con decoder adversarial) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos ONNX; variante "low" del modelo original) |
| Idiomas soportados | en-US (ingles estadounidense) |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura VITS, un sistema de síntesis de voz end-to-end que combina un encoder de texto condicionado por fonemas, un prior variacional, un decoder generativo y un discriminador adversarial entrenado de forma conjunta. La variante concreta es la "low" del voice Lessac de Piper, lo que indica una configuración de menor capacidad y tamaño frente a las variantes medium y high del mismo hablante. El modelo original fue entrenado por Rhasspy como parte del proyecto Piper.

La entrada del modelo no es texto en crudo: phoonnx delega la normalización y la conversión a fonemas en la librería scriptconv, que utiliza `EspeakPhonemizer` de `scriptconv_copyleft.phonemizers.mul` para generar fonemas en alfabeto IPA mediante espeak-ng. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO (no aplicables habitualmente a TTS). La innovación principal es el empaquetado ONNX para inferencia ligera y su integración con el ecosistema phoonnx/OVOS.

## Capacidades

- Síntesis de voz a partir de fonemas IPA en inglés estadounidense (en-US).
- Generación de audio WAV mediante `voice.synthesize_wav(text, wav_file)`.
- Integración como plugin TTS en OVOS (`ovos-tts-plugin-phoonnx`) configurable desde `mycroft.conf`.
- Ejecución en navegador mediante phoonnx.js con entrada espeak o unicode.
- Normalización de texto y conversión a fonemas vía scriptconv.
- No soporta tool calling, function calling, agentes ni razonamiento multi-step (no es un modelo de lenguaje).
- No soporta visión, audio de entrada ni modo thinking.
- Capacidad multilingüe limitada exclusivamente al inglés estadounidense.

## Casos de uso

- Asistentes de voz locales en OVOS/Mycroft: el modelo se integra como plugin TTS y permite respuestas habladas offline en inglés sin enviar texto a servicios externos, gracias a su licencia MIT y su reducido tamaño.
- Síntesis en dispositivos embebidos y Raspberry Pi: la variante "low" y el formato ONNX permiten ejecución con recursos mínimos, adecuada para hardware sin GPU dedicada.
- Generación de avisos y notificaciones por voz: útil para convertir mensajes cortos en audio WAV en aplicaciones de domótica o sistemas de alerta.
- Prototipado rápido de interfaces de voz: desarrolladores que necesitan un TTS funcional en Python con pocas líneas de código (`TTSModelManager`) para validar un producto antes de invertir en un modelo de mayor calidad.
- Síntesis en el navegador: mediante phoonnx.js se puede generar voz en cliente con entrada espeak o unicode, útil para demos web y aplicaciones accesibles.
- Pipelines de accesibilidad: lectura de texto en inglés para usuarios con discapacidad visual en entornos donde no hay conectividad o se requiere privacidad.
- Pruebas automatizadas de sistemas de diálogo: generación de audio sintético controlado para validar pipelines de ASR/TTS en CI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con cifras exactas; el repositorio completo ocupa 0,1 GB, por lo que la huella en memoria es muy reducida y cabe en CPU.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. Cualquier GPU consumer (por ejemplo, RTX 3060 o superior) aceleraría la inferencia, pero no es necesaria.
- Cabe en GPU consumer: sí, en cualquier GPU con suficiente memoria para cargar el modelo ONNX (muy por debajo de 1 GB).
- Opciones de despliegue: phoonnx (Python), `ovos-tts-plugin-phoonnx` (OVOS), phoonnx.js (navegador). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo TTS.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Tamano | Licencia | Formato |
|---|---|---|---|---|---|
| Phoonnx/vits-piper_en_US-lessac-low | VITS | en-US | 0,1 GB (repo) | MIT | ONNX |
| rhasspy/piper-voices en_US/lessac (medium/high) | VITS | en-US | mayor que low | MIT | ONNX |
| Otras variantes VITS de la colección Phoonnx | VITS | varios | variable | MIT | ONNX |

No se dispone de datos de rendimiento comparativo (MOS, latencia) en la información proporcionada. La comparación se limita a parámetros estructurales y licencia.

## Limitaciones y advertencias

- Modelo exclusivamente en inglés estadounidense; no soporta otros idiomas.
- La variante "low" prioriza tamaño reducido sobre calidad acústica; la fidelidad será inferior a las variantes medium y high del mismo hablante.
- Requiere espeak-ng instalado para la fonemización; sin él, el uso de espyak puede producir errores de pronunciación en algunas palabras.
- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes.
- Riesgo de pronunciación incorrecta en palabras fuera del vocabulario o con grafías ambiguas, derivado del front-end de fonemas.
- Licencia MIT: permite uso comercial, pero conviene verificar la cadena de atribución al proyecto original Rhasspy/Piper.
- No se han publicado benchmarks objetivos de calidad (MOS) en la información disponible; la evaluación subjetiva queda a cargo del integrador.
- El modelo fue creado y actualizado en fechas futuras según los metadatos (2026), lo que puede indicar inconsistencias en el registro de Hugging Face.

## Enlaces

- [Hugging Face: Phoonnx/vits-piper_en_US-lessac-low](https://huggingface.co/Phoonnx/vits-piper_en_US-lessac-low)
- [Repositorio original: rhasspy/piper-voices/en/en_US/lessac/low](https://huggingface.co/rhasspy/piper-voices/tree/main/en/en_US/lessac/low)
- [Colección VITS de Phoonnx](https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65)
- [phoonnx (GitHub)](https://github.com/TigreGotico/phoonnx)
- [scriptconv (GitHub)](https://github.com/TigreGotico/scriptconv)
- [phoonnx.js (GitHub)](https://github.com/TigreGotico/phoonnx.js)
- [Demo en navegador](https://tigregotico.pt/demo)
