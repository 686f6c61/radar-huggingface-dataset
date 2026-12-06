# Phoonnx/vits-de_de-thorsten_emotional-medium

## Resumen

El modelo `vits-de_de-thorsten_emotional-medium` es un sistema de síntesis de voz (text-to-speech) en alemán empaquetado por Phoonnx para su librería ONNX de TTS. Se trata de un modelo VITS originalmente desarrollado por Rhasspy dentro del proyecto Piper, concretamente la variante `de_DE/thorsten_emotional/medium`, que Phoonnx redistribuye con su formato de integración y su front-end de texto basado en espeak-ng. El modelo sintetiza voz en alemán estándar (`de-DE`) a partir de fonemas IPA generados por espeak-ng.

La relevancia de este modelo radica en su naturaleza ligera y ejecutable en local: el repositorio ocupa aproximadamente 0,1 GB, lo que permite su despliegue en CPU y en dispositivos de bajos recursos sin necesidad de GPU. Está pensado para integrarse en asistentes de voz como OVOS (Open Voice OS) mediante el plugin `ovos-tts-plugin-phoonnx`, así como en aplicaciones Python que requieran síntesis de voz offline.

El modelo no es un LLM ni un transformer de gran escala: es una arquitectura VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) de tamaño "medium", orientada a calidad de voz con expresividad emocional. Su licencia MIT facilita el uso comercial, aunque la dependencia de espeak-ng o espyak para la fonemización introduce matices técnicos relevantes.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (end-to-end TTS) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica a TTS) |
| Tipos de cuantizacion | no disponible (pesos ONNX empaquetados) |
| Idiomas soportados | alemán (`de-DE`) |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Tamano del repositorio | ~0,1 GB |
| Entrada de texto | fonemas espeak, alfabeto IPA |
| Pipeline | text-to-speech |
| Libreria | phoonnx |

## Arquitectura y entrenamiento

VITS es una arquitectura de síntesis de voz end-to-end que combina un codificador de texto, un prior variacional, un decodificador generativo basado en flujos normalizadores y un discriminador adversarial entrenado con pérdidas de reconstrucción y adversariales. El modelo original fue entrenado por Rhasspy dentro del proyecto Piper, que produce voces ligeras optimizadas para inferencia en tiempo real en CPU. La variante `thorsten_emotional` se entrenó con un corpus de voz alemana con marcado emocional, lo que le confiere una prosodia más expresiva que las voces neutras del mismo proyecto.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO, ya que la model card de Phoonnx no los documenta. El empaquetado de Phoonnx añade una capa de integración: el texto se normaliza mediante `scriptconv` y se convierte a fonemas IPA con `EspeakPhonemizer` (del paquete `scriptconv_copyleft.phonemizers.mul`), que requiere espeak-ng instalado en el sistema o el port espyak incluido en el extra `phoonnx[espeak]`.

## Capacidades

- Síntesis de voz en alemán estándar (`de-DE`) a partir de texto plano.
- Generación de audio en formato WAV mediante `voice.synthesize_wav()`.
- Entrada basada en fonemas IPA generados por espeak-ng, lo que permite control fino de la pronunciación si se proporcionan fonemas directamente.
- Prosodia expresiva y emocional gracias al corpus `thorsten_emotional`.
- Integración con OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Ejecución en navegador mediante `phoonnx.js` con entrada espeak o unicode.
- No soporta tool calling, agentes, visión ni audio de entrada: es exclusivamente TTS.
- No es multilingüe: solo alemán.

## Casos de uso

- Asistentes de voz locales en OVOS: el modelo se selecciona en `mycroft.conf` con el módulo `ovos-tts-plugin-phoonnx` y la voz `piper/de_DE-thorsten_emotional-medium`, permitiendo respuestas habladas en alemán sin conexión a internet.
- Síntesis offline en aplicaciones de escritorio: al ocupar ~0,1 GB y ejecutarse en CPU, puede embeberse en aplicaciones Python que necesiten leer texto en voz alta sin depender de servicios cloud.
- Lectura de notificaciones y alertas en alemán: integrable en sistemas de monitorización o domótica que anuncien eventos por voz con prosodia natural.
- Generación de audiolibros o contenido narrado: la variante emocional aporta entonación más rica que las voces neutras, adecuada para narración de textos largos divididos en frases.
- Pruebas de accesibilidad: conversión de texto a voz para usuarios con discapacidad visual en entornos de habla alemana, con despliegue local que evita enviar datos a terceros.
- Prototipado de interfaces conversacionales: al ser ligero y de licencia MIT, sirve para validar flujos de voz en alemán antes de invertir en modelos TTS comerciales de mayor calidad.
- Síntesis en navegador: mediante `phoonnx.js` y la demo de TigreGotico, se puede generar voz en alemán directamente en el cliente sin backend.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo es de ~0,1 GB y está pensado para inferencia en CPU.
- GPU recomendadas: no aplica; cualquier GPU es innecesaria para este tamaño.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, etc.) e incluso en Raspberry Pi y dispositivos embebidos.
- Opciones de despliegue: `phoonnx` (Python), `ovos-tts-plugin-phoonnx` (OVOS), `phoonnx.js` (navegador). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un LLM.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo y la arquitectura VITS, se espera inferencia en tiempo real o superior en CPU, pero no hay cifras oficiales.
- Requiere espeak-ng instalado (`apt install espeak-ng`) o el extra `phoonnx[espeak]` para la fonemización.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Tamano | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| vits-de_de-thorsten_emotional-medium (este) | VITS | de-DE | ~0,1 GB | MIT | ONNX | Empaquetado Phoonnx, prosodia emocional |
| Otras voces Piper `de_DE` (p. ej. thorsten neutro) | VITS | de-DE | similar | MIT | ONNX | Misma familia, sin marcado emocional |
| Coqui TTS (modelos alemanes) | VITS / Tacotron | de-DE | variable | MPL-2.0 / otras | varios | Mayor ecosistema, pesos mayores |
| Modelos TTS comerciales cloud (p. ej. Azure, Google) | propietaria | de-DE | no aplica | propietaria | API | Mayor calidad potencial, dependencia de red y coste |

No se dispone de datos de benchmarks que permitan comparar rendimiento objetivo entre estas alternativas.

## Limitaciones y advertencias

- Solo soporta alemán (`de-DE`); no es multilingüe.
- Depende de espeak-ng para la fonemización; si se usa espyak, algunos fonemas difieren y el modelo puede pronunciar mal ciertas palabras, según advierte la model card.
- Es un modelo TTS, no un LLM: no razona, no genera código ni mantiene conversaciones.
- Riesgo de prosodia incorrecta en textos con abreviaturas, números o nombres propios no normalizados correctamente por `scriptconv`.
- No se documentan sesgos específicos del corpus de entrenamiento (voces, acentos o géneros representados), lo que puede limitar la diversidad de voces generadas.
- La licencia MIT del upstream permite uso comercial, pero conviene verificar las condiciones del corpus original `thorsten_emotional` y de espeak-ng (GPL) si se redistribuye el binario.
- El modelo está empaquetado con la librería `phoonnx` en versión pre-release (`pip install --pre phoonnx`), lo que implica posible inestabilidad de API.
- No hay benchmarks publicados que permitan estimar calidad objetiva (MOS, WER) frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-de_de-thorsten_emotional-medium
- Repositorio upstream (Piper voices): https://huggingface.co/rhasspy/piper-voices/tree/main/de/de_DE/thorsten_emotional/medium
- Librería phoonnx: https://github.com/TigreGotico/phoonnx
- Librería scriptconv: https://github.com/TigreGotico/scriptconv
- phoonnx.js (navegador): https://github.com/TigreGotico/phoonnx.js
- Demo en vivo: https://tigregotico.pt/demo
- Colección VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
