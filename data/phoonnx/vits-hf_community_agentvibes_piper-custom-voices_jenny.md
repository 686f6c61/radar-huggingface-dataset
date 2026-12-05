# Phoonnx/vits-hf_community_agentvibes_piper-custom-voices_jenny

## Resumen

vits-en_ie-jenny-espeak es un modelo de síntesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por agentvibe dentro del repositorio agentvibes/piper-custom-voices y empaquetado por Phoonnx para su librería de inferencia ONNX llamada phoonnx. El modelo genera audio a partir de texto en inglés de Irlanda (en-IE) y constituye una voz concreta dentro de un catálogo más amplio de voces Piper adaptadas al ecosistema phoonnx.

El modelo no es un LLM ni un sistema multimodal general: es un sintetizador neuronal de voz de tamaño reducido (el repositorio ocupa 0,1 GB, lo que sugiere pesos del orden de decenas de millones de parámetros, típico de VITS). Su relevancia radica en que permite integrar una voz en-IE en asistentes de voz open source como OVOS mediante el plugin ovos-tts-plugin-phoonnx, con licencia Apache 2.0 y ejecución en CPU mediante ONNX Runtime.

La entrada del modelo no es texto plano directo, sino fonemas en alfabeto IPA generados por espeak-ng a través de la librería scriptconv. Esto condiciona tanto su uso como sus limitaciones: la calidad depende de la correcta fonemización previa y de la coincidencia entre los fonemas de espeak-ng y los del port espyak.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference text-to-speech), exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS, no procesa contexto de texto) |
| Tipos de cuantizacion | no disponible (pesos ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | en-IE (ingles de Irlanda) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

VITS es una arquitectura de síntesis de voz de extremo a extremo que combina un codificador de texto, un prior variacional, un decodificador basado en flujos normalizadores y un discriminador adversarial durante el entrenamiento, con alineamiento monotónico aprendido (MAS) para evitar necesidad de alineamientos explícitos. El modelo recibe fonemas IPA y produce formas de onda directamente, sin vocoder externo separado.

No se dispone de información sobre el número de horas de audio de entrenamiento, la composición del dataset, el idioma exacto de los datos (más allá de en-IE) ni si se aplicaron técnicas de ajuste fino o destilación. El autor original es agentvibe, dentro de la colección piper-custom-voices, y Phoonnx realiza únicamente el empaquetado y la conversión a ONNX para su librería. La innovación destacable en este caso no es arquitectónica sino de integración: el pipeline phoonnx + scriptconv + espeak-ng permite ejecutar la voz en Python y en el asistente OVOS, y phoonnx.js posibilita inferencia en navegador.

## Capacidades

- Síntesis de voz a partir de texto en inglés de Irlanda (en-IE), con salida en formato WAV.
- Entrada basada en fonemas IPA generados por espeak-ng mediante scriptconv (EspeakPhonemizer).
- Ejecución en CPU mediante ONNX Runtime, sin necesidad de GPU.
- Integración con el asistente de voz OVOS a través de ovos-tts-plugin-phoonnx.
- Uso en navegador mediante phoonnx.js.
- No soporta tool calling, function calling, agentes ni razonamiento multi-step (no es un LLM).
- No dispone de modo thinking, visión, audio de entrada ni otras capacidades multimodales.
- Capacidad multilingüe limitada a en-IE; no se documentan otras lenguas.

## Casos de uso

- Asistentes de voz domésticos con OVOS: la voz se selecciona en mycroft.conf mediante el plugin ovos-tts-plugin-phoonnx y se usa para respuestas habladas en inglés irlandés, aprovechando la ejecución en CPU y el tamaño reducido del modelo.
- Lectura de textos en aplicaciones de accesibilidad: integración en lectores de pantalla o herramientas de lectura para usuarios que prefieren una voz en-IE, con síntesis local sin dependencia de servicios en la nube.
- Generación de audiolibros o pódcasts en inglés irlandés: el modelo sintetiza frases de forma local y permite procesar lotes de texto con coste computacional bajo.
- Sistemas de megafonía o anuncios automatizados en entornos irlandeses: la voz en-IE resulta adecuada para avisos en transporte, aeropuertos o comercios, con inferencia en tiempo real en hardware modesto.
- Pruebas de integración de pipelines TTS en CI: al ser un modelo ONNX pequeño, se puede incluir en tests automatizados de sistemas de voz sin requerir GPU ni credenciales de API.
- Demos web de síntesis de voz: mediante phoonnx.js la voz puede ejecutarse en el navegador, útil para prototipos de interfaces habladas o para demostraciones de la colección VITS de Phoonnx.
- Investigación en fonética del inglés irlandés: el modelo permite generar muestras controladas a partir de fonemas IPA, útil para experimentos de percepción o de comparación de voces.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en la mayoría de despliegues; el modelo está pensado para CPU mediante ONNX Runtime. El repositorio ocupa 0,1 GB, por lo que la memoria necesaria en RAM es del orden de cientos de megabytes.
- GPU recomendadas: no se documentan; cualquier GPU compatible con ONNX Runtime serviría, pero no es necesaria.
- Cabe en cualquier GPU de consumo e incluso en sistemas sin GPU (Raspberry Pi, mini-PC, portátiles).
- Opciones de despliegue: phoonnx (Python), ovos-tts-plugin-phoonnx (OVOS), phoonnx.js (navegador).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| vits-en_ie-jenny-espeak (este modelo) | VITS | en-IE | Apache 2.0 | ONNX | Hugging Face, phoonnx |
| Otras voces de agentvibes/piper-custom-voices | VITS | varios | Apache 2.0 (según model card upstream) | ONNX | Hugging Face |
| Voces Piper estándar (rhasspy/piper-voices) | VITS | múltiples | MIT (mayoría) | ONNX | Hugging Face, piper |

No se dispone de datos de rendimiento comparativo (MOS, latencia) entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al ser una voz sintética concreta, puede reflejar características del hablante o del corpus de entrenamiento original, no especificadas.
- Riesgo de alucinación: no aplica en el sentido de LLM, pero puede producir pronunciaciones incorrectas si la fonemización espeak-ng no coincide con la esperada, especialmente al usar el port espyak en lugar de espeak-ng nativo.
- Limitaciones de idioma: solo en-IE; el texto en otras variedades del inglés o en otros idiomas puede pronunciarse de forma incorrecta.
- Dependencia externa: requiere espeak-ng instalado o el extra phoonnx[espeak]; sin él, la síntesis no funciona o usa fonemas distintos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la licencia se hereda de la model card upstream (agentvibes/piper-custom-voices); conviene verificar los términos originales antes de producción.
- Caveat para producción: el modelo tiene 117 descargas y 0 likes, sin benchmarks publicados; su madurez y calidad no están validadas por la comunidad.
- La fecha de creación indicada (2026-11-14) es futura respecto a la información habitual, lo que puede indicar un error de metadatos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-hf_community_agentvibes_piper-custom-voices_jenny
- Upstream (voces originales): https://huggingface.co/agentvibes/piper-custom-voices
- Librería phoonnx: https://github.com/TigreGotico/phoonnx
- Librería scriptconv: https://github.com/TigreGotico/scriptconv
- phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
- Colección VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
