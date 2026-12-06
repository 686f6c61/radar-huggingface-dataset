# Phoonnx/vits-de_de-ramona-low

## Resumen

vits-de_de-ramona-low es un modelo de síntesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por Rhasspy dentro del proyecto Piper y empaquetado por Phoonnx para su uso con su librería de inferencia ONNX. El modelo genera audio en alemán estándar (de-DE) a partir de texto, y está pensado para su integración en asistentes de voz y sistemas embebidos gracias a su reducido tamano y su formato ONNX.

Se trata de una variante "low" (calidad baja) de la voz Ramona, lo que implica un modelo mas ligero y rapido que sus equivalentes de calidad media o alta, a costa de una fidelidad acústica inferior. El repositorio ocupa aproximadamente 0,1 GB, lo que lo hace adecuado para dispositivos con recursos limitados.

Su relevancia actual radica en que forma parte del ecosistema OVOS (Open Voice OS) y de la coleccion de voces VITS empaquetadas por Phoonnx, que facilitan el despliegue de TTS local, offline y multilingue en Python y en el navegador mediante phoonnx.js. La licencia MIT permite uso comercial sin restricciones significativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (end-to-end TTS) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de contexto textual) |
| Tipos de cuantizacion | no disponible (pesos en ONNX) |
| Idiomas soportados | aleman (de-DE) |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

VITS es una arquitectura de síntesis de voz end-to-end que combina un codificador de texto, un prior variacional, un decodificador basado en flujo normalizador y un discriminador adversarial, entrenada de forma conjunta con perdidas de reconstruccion, adversariales y de alineamiento monotono. El modelo original fue entrenado por Rhasspy como parte del proyecto Piper, que produce voces TTS ligeras optimizadas para inferencia en tiempo real en hardware modesto.

La entrada de texto no es texto plano directo, sino fonemas en alfabeto IPA generados mediante espeak-ng (o su port espyak). Phoonnx se encarga de la normalizacion y conversion del texto a fonemas a traves de la libreria scriptconv. No se dispone de informacion sobre el numero de horas de audio de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o fine-tuning adicional.

## Capacidades

- Sintesis de voz en aleman (de-DE) a partir de texto.
- Generacion de audio en formato WAV mediante la API de phoonnx.
- Conversion de texto a fonemas IPA mediante espeak-ng o espyak.
- Integracion con OVOS a traves del plugin ovos-tts-plugin-phoonnx.
- Ejecucion en navegador mediante phoonnx.js (con entrada espeak o unicode).
- No soporta tool calling, agentes, vision, audio de entrada ni razonamiento multi-paso.
- No es un modelo multilingue: solo cubre aleman.

## Casos de uso

- Asistentes de voz locales en OVOS: el modelo se integra como plugin TTS en mycroft.conf y permite respuestas habladas en aleman sin conexion a internet, gracias a su formato ONNX y su bajo consumo.
- Lectura de notificaciones y alertas en sistemas embebidos: su tamano reducido (0,1 GB) y la variante "low" lo hacen adecuado para Raspberry Pi y dispositivos similares que necesitan sintetizar frases cortas con baja latencia.
- Accesibilidad para personas con discapacidad visual: lectura de texto en pantalla en aleman en aplicaciones de escritorio o moviles con recursos limitados.
- Prototipado rapido de interfaces conversacionales: la instalacion via pip y la API sencilla de phoonnx permiten integrar TTS en pocos minutos en un pipeline de Python.
- Sistemas de anuncios publicos o domoticos: generacion de mensajes hablados pregrabados o dinamicos en instalaciones con hardware modesto.
- Educacion y aprendizaje de idiomas: reproduccion de frases en aleman para practicar pronunciacion, aunque la calidad "low" limita su uso en contextos que requieran alta fidelidad.
- Demos web en el navegador: mediante phoonnx.js se puede ofrecer sintesis de voz en aleman directamente en el cliente, sin backend.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; por el tamano del repositorio (0,1 GB) se estima un consumo de memoria muy bajo, inferior a 1 GB en la mayoria de configuraciones.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. Cualquier GPU moderna (A100, H100, RTX 4090) lo ejecutaria con holgura, pero no es necesario.
- Cabe en GPU consumer: si, en cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: phoonnx (Python), OVOS mediante ovos-tts-plugin-phoonnx, phoonnx.js en navegador. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos TTS.
- Latencia y throughput estimados: no disponibles; la variante "low" esta disenada para baja latencia en hardware modesto.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Licencia | Formato | Tamano |
|---|---|---|---|---|---|
| vits-de_de-ramona-low (este) | VITS | de-DE | MIT | ONNX | ~0,1 GB |
| Otras voces Piper de Rhasspy (medium/high) | VITS | de-DE y otros | MIT | ONNX | mayor que low |
| Coqui TTS (voces alemanas) | VITS / Tacotron | varios | MPL-2.0 / otras | varios | variable |
| MMS-TTS (Meta) | VITS | multilingue | CC-BY-NC | PyTorch | variable |

No se dispone de datos de benchmarks comparativos en la informacion proporcionada. Las alternativas Piper de calidad media o alta ofrecen mejor fidelidad acustica a cambio de mayor tamano y latencia. Coqui TTS y MMS-TTS cubren mas idiomas pero con licencias y requisitos de hardware distintos.

## Limitaciones y advertencias

- Calidad de voz "low": la fidelidad acustica es inferior a las variantes medium o high de la misma voz, lo que puede resultar en audio menos natural.
- Dependencia de espeak-ng: si se usa el port espyak, algunos fonemas difieren y el modelo puede pronunciar mal ciertas palabras.
- Solo aleman: no soporta otros idiomas ni cambios de idioma dentro de una misma sintesis.
- Riesgo de pronunciacion incorrecta en palabras extranjeras, siglas o nombres propios no cubiertos por las reglas de espeak.
- No es un modelo de lenguaje: no genera texto, no razona ni soporta tool calling; su unica funcion es TTS.
- Licencia MIT: permite uso comercial, pero se recomienda verificar la cadena de licencias upstream (Rhasspy/Piper) en la model card original.
- Sin datos publicados sobre sesgos acusticos, calidad en distintos acentos o robustez ante texto ruidoso.
- Para produccion en contextos que requieran alta calidad de voz se recomienda evaluar variantes de mayor calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-de_de-ramona-low
- Upstream Piper: https://huggingface.co/rhasspy/piper-voices/tree/main/de/de_DE/ramona/low
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Repositorio phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
