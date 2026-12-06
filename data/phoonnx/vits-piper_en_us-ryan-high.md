# Phoonnx/vits-piper_en_US-ryan-high

## Resumen

vits-piper_en_US-ryan-high es un modelo de síntesis de voz (text-to-speech) basado en la arquitectura VITS, empaquetado en formato ONNX por el usuario Phoonnx para su uso con la librería phoonnx. El modelo original procede del proyecto Rhasspy, concretamente de la voz `en_US/ryan/high` dentro del repositorio `rhasspy/piper-voices`, y ha sido reempaquetado para integrarse en el ecosistema phoonnx y OVOS (Open Voice OS). Resuelve el problema de convertir texto en inglés estadounidense a audio de forma local, sin depender de servicios en la nube.

El modelo emplea la arquitectura VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech), un sistema neuronal extremo a extremo que genera formas de onda directamente a partir de fonemas. La entrada de texto se procesa mediante el fonemizador espeak-ng, que convierte el texto en fonemas IPA antes de pasarlos al modelo. La calidad "high" del nombre hace referencia a la configuración de mayor calidad dentro de las voces Piper para este hablante.

Su relevancia actual radica en que permite síntesis de voz offline en dispositivos de recursos limitados, con un tamaño de repositorio de solo 0,1 GB y licencia MIT, lo que facilita su integración en asistentes de voz, aplicaciones de accesibilidad y sistemas embebidos sin coste de licencia ni dependencia de infraestructura externa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (end-to-end TTS) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS, no de contexto textual) |
| Tipos de cuantizacion | no disponible (pesos en ONNX, presumiblemente float32/float16) |
| Idiomas soportados | en-US (ingles estadounidense) |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

VITS es una arquitectura de síntesis de voz neuronal extremo a extremo que combina inferencia variacional, aprendizaje adversarial y alineamiento monotónico para generar audio directamente desde fonemas, sin necesidad de un modelo acústico y un vocoder separados. El modelo original fue entrenado por Rhasspy como parte del proyecto Piper, orientado a TTS local de alta calidad y bajo coste computacional. La variante "high" indica una configuración de mayor calidad dentro de las disponibles para el hablante `ryan`.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO, ya que la model card no los detalla. El modelo recibe fonemas IPA generados por espeak-ng como entrada, lo que significa que la calidad de la síntesis depende del fonemizador externo. La innovación técnica principal es la propia arquitectura VITS, que permite generar audio de forma rápida y ligera en formato ONNX, adecuada para inferencia en CPU y dispositivos de bajos recursos.

## Capacidades

- Síntesis de voz (text-to-speech) en inglés estadounidense a partir de texto.
- Conversión de texto a fonemas IPA mediante espeak-ng antes de la síntesis.
- Generación de audio en formato WAV mediante la API de phoonnx.
- Integración con OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Ejecución en navegador mediante phoonnx.js (con entrada espeak o unicode).
- No soporta tool calling, function calling ni razonamiento multi-paso (es un modelo TTS, no un LLM).
- No soporta visión, audio de entrada ni modo thinking.
- Capacidad monolingüe: únicamente en-US.

## Casos de uso

- Asistentes de voz locales: el modelo puede sintetizar respuestas en inglés estadounidense dentro de OVOS, integrándose mediante el plugin `ovos-tts-plugin-phoonnx` y funcionando completamente offline sin depender de APIs externas.
- Aplicaciones de accesibilidad: conversión de texto a voz para lectores de pantalla o sistemas de asistencia a personas con discapacidad visual, gracias a su bajo tamaño (0,1 GB) y su capacidad de ejecutarse en CPU.
- Sistemas embebidos y dispositivos IoT: al estar en formato ONNX y ser ligero, puede desplegarse en dispositivos con recursos limitados como Raspberry Pi, donde un TTS en la nube sería inviable.
- Síntesis de voz en navegador: mediante phoonnx.js, el modelo puede ejecutarse del lado del cliente para generar audio sin enviar texto a servidores externos, útil en aplicaciones web con requisitos de privacidad.
- Generación de audiolibros o contenido narrado: para producir audio en inglés estadounidense de forma automatizada y a bajo coste, con la voz "ryan" de calidad alta.
- Pruebas y desarrollo de pipelines TTS: al tener licencia MIT y formato ONNX, es adecuado como modelo de referencia para experimentar con la librería phoonnx y comparar configuraciones de fonemización.
- Integración en sistemas de respuesta por voz (IVR): síntesis de mensajes pregrabados dinámicamente en inglés estadounidense para centralitas telefónicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; al tratarse de un modelo de 0,1 GB en ONNX, es probable que requiera menos de 1 GB de memoria, pero no se confirma en la información proporcionada.
- GPU recomendadas: no disponible; el modelo está diseñado para inferencia en CPU, por lo que no requiere GPU dedicada.
- Cabe en cualquier GPU de consumo e incluso en CPU sin GPU dedicada, dado su reducido tamaño.
- Opciones de despliegue: phoonnx (Python), OVOS mediante `ovos-tts-plugin-phoonnx`, phoonnx.js en navegador. No se mencionan vLLM, llama.cpp ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Licencia | Formato | Tamaño |
|---|---|---|---|---|---|
| vits-piper_en_US-ryan-high (este) | VITS | en-US | MIT | ONNX | 0,1 GB |
| Otras voces Piper (p. ej. en_US-lessac) | VITS | en-US | MIT | ONNX | similar |
| Modelos TTS comerciales en la nube | no disponible | multilingüe | propietaria | API | no aplica |

No se dispone de datos de rendimiento comparativo (benchmarks) entre estas alternativas en la información proporcionada. La comparativa se limita a características estructurales.

## Limitaciones y advertencias

- Modelo monolingüe: solo sintetiza inglés estadounidense; no soporta otros idiomas.
- Dependencia de espeak-ng: la calidad de la síntesis depende del fonemizador externo; si se usa espyak en lugar de espeak-ng, algunos fonemas difieren y el modelo puede pronunciar mal ciertas palabras.
- Riesgo de pronunciación incorrecta en palabras ambiguas, nombres propios o términos técnicos, al depender de la fonemización automática.
- No es un modelo de lenguaje: no genera texto, no razona ni responde preguntas.
- Licencia MIT: permite uso comercial, pero se recomienda verificar la procedencia upstream (rhasspy/piper-voices) para confirmar términos.
- Sesgos: no se documentan sesgos específicos, pero al ser una voz sintética entrenada con datos de un hablante concreto, puede no representar diversidad de acentos o géneros.
- Sin datos de benchmarks que permitan evaluar objetivamente su calidad frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/vits-piper_en_US-ryan-high
- Repositorio upstream (Rhasspy Piper voices): https://huggingface.co/rhasspy/piper-voices/tree/main/en/en_US/ryan/high
- Librería phoonnx: https://github.com/TigreGotico/phoonnx
- Librería scriptconv: https://github.com/TigreGotico/scriptconv
- phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en vivo: https://tigregotico.pt/demo
- Colección VITS para phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
