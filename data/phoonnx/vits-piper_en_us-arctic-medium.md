# Phoonnx/vits-piper_en_US-arctic-medium

## Resumen

vits-piper_en_US-arctic-medium es un modelo de síntesis de voz (text-to-speech) basado en la arquitectura VITS, empaquetado por Phoonnx para su librería ONNX homónima. El modelo original procede de Rhasspy, concretamente de la colección piper-voices, en la variante de voz en_US-arctic de calidad media. Phoonnx se limita a reempaquetar los pesos originales en formato ONNX para que puedan ejecutarse con su propia librería de inferencia, tanto en Python como en el ecosistema OVOS.

El modelo resuelve el problema de convertir texto en inglés estadounidense a audio inteligible con una huella de almacenamiento reducida (el repositorio ocupa aproximadamente 0,1 GB) y sin dependencia de GPUs, lo que lo hace adecuado para asistentes de voz locales, sistemas embebidos y aplicaciones de domótica. La entrada de texto no es texto plano directo, sino fonemas en alfabeto IPA generados por espeak-ng, lo que condiciona tanto la integración como la calidad de pronunciación.

Es relevante ahora por su licencia MIT, su formato ONNX listo para producción y su integración con el stack de asistentes de voz de código abierto OVOS. No obstante, la información pública disponible es escasa: no se documentan parámetros, contexto ni benchmarks, y el número de descargas (118) y likes (0) indica una adopción todavía muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference text-to-speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica a TTS; la entrada es una frase) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en-US (ingles estadounidense) |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Entrada de texto | Fonemas espeak-ng en alfabeto IPA |
| Calidad de voz | medium (segun la ruta upstream en_US/arctic/medium) |
| Tamano del repositorio | ~0,1 GB |
| Libreria de inferencia | phoonnx (Python) / phoonnx.js (navegador) |
| Plugin OVOS | ovos-tts-plugin-phoonnx |

## Arquitectura y entrenamiento

VITS es una arquitectura de síntesis de voz de extremo a extremo que combina un codificador de texto, un prior variacional, un decodificador basado en flujos normalizadores y un discriminador adversarial, entrenada de forma conjunta con pérdidas de reconstrucción, adversariales y de alineamiento monotónico. El modelo recibe fonemas IPA y produce formas de onda directamente, sin necesidad de un vocoder separado.

Los detalles de entrenamiento del modelo original (número de tokens, composición del dataset, horas de audio, uso de RLHF o ajuste fino) no están documentados en la información proporcionada. La model card de Phoonnx solo indica que el modelo proviene de rhasspy/piper-voices/en/en_US/arctic/medium y que fue reempaquetado para phoonnx; no se describe ninguna innovación técnica adicional ni proceso de entrenamiento propio. El pipeline de inferencia utiliza espeak-ng para la fonemización y scriptconv para la normalización del texto.

## Capacidades

- Síntesis de voz a partir de texto en inglés estadounidense, con salida en formato WAV.
- Generación de fonemas IPA mediante espeak-ng (o el port espyak incluido en el extra `phoonnx[espeak]`).
- Normalización de texto y conversión de script mediante la librería scriptconv.
- Integración como plugin de TTS en OVOS mediante `ovos-tts-plugin-phoonnx`.
- Ejecución en navegador mediante phoonnx.js.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No soporta visión, audio de entrada ni modo thinking.
- Capacidad multilingüe limitada a en-US; no se documentan otros idiomas.

## Casos de uso

- Asistentes de voz locales en OVOS: el modelo se selecciona como módulo TTS en `mycroft.conf` y sintetiza las respuestas del asistente sin enviar texto a servicios en la nube, lo que preserva la privacidad.
- Domótica y sistemas empotrados: al ocupar ~0,1 GB y ejecutarse en ONNX, puede desplegarse en dispositivos con recursos limitados (Raspberry Pi, mini-PC) para anuncios de estado o confirmaciones de comandos.
- Lectura de notificaciones y alertas: integrado en pipelines de monitorización, convierte mensajes de texto en audio para alertas por voz en entornos de escritorio o servidores.
- Síntesis en el navegador: mediante phoonnx.js, permite generar audio en cliente para aplicaciones web accesibles sin backend de TTS.
- Prototipado de interfaces conversacionales: sirve como voz de referencia para probar flujos de diálogo multi-turno en inglés antes de invertir en voces comerciales.
- Generación de audiolibros o contenido narrado de baja latencia: adecuado para textos largos divididos en frases, con calidad media suficiente para consumo informal.
- Pruebas de regresión en pipelines de voz: al ser determinista y ligero, permite validar la cadena texto-fonema-audio en CI sin depender de APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; al ser un modelo VITS de calidad media en ONNX, la inferencia es viable en CPU sin GPU dedicada.
- GPU recomendadas: no se especifican; el modelo está pensado para ejecución en CPU.
- GPU de consumo: no requiere GPU; puede ejecutarse en cualquier CPU moderna.
- Opciones de despliegue: phoonnx (Python), phoonnx.js (navegador), plugin ovos-tts-plugin-phoonnx para OVOS.
- Latencia y throughput: no disponibles en la información proporcionada.
- Dependencia externa: espeak-ng debe estar instalado en el sistema (por ejemplo, `apt install espeak-ng`) o usar el extra `phoonnx[espeak]` con el port espyak.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| vits-piper_en_US-arctic-medium (este) | VITS | en-US | MIT | ONNX | Empaquetado por Phoonnx; ~0,1 GB; calidad media |
| rhasspy/piper-voices en_US-arctic-medium | VITS | en-US | MIT | ONNX (original) | Modelo upstream sin reempaquetar; misma voz |
| Otras voces de la colección VITS de Phoonnx | VITS | variable | MIT (segun upstream) | ONNX | Misma librería de inferencia; idiomas y calidades distintas |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés estadounidense; no se documentan otros idiomas.
- La entrada debe ser texto en inglés que se fonemice correctamente; texto con números, siglas o símbolos depende de la normalización de scriptconv y puede pronunciarse mal.
- El uso del port espyak en lugar de espeak-ng puede producir pronunciaciones incorrectas en algunas palabras, según advierte la propia model card.
- Calidad de voz media: no apta para doblaje profesional o aplicaciones que requieran naturalidad alta.
- Riesgo de alucinación acústica: como todo modelo generativo de audio, puede producir artefactos o prosodia anómala en frases largas o mal fonemizadas.
- No se documentan sesgos demográficos o acústicos del dataset de entrenamiento original.
- Licencia MIT declarada por el upstream; se recomienda verificar la model card de rhasspy/piper-voices antes de uso comercial.
- Adopción muy baja (118 descargas, 0 likes) y ausencia de benchmarks: no hay evidencia pública de robustez en producción.
- Dependencia de espeak-ng como componente externo, lo que añade complejidad al despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/vits-piper_en_US-arctic-medium
- Modelo upstream: https://huggingface.co/rhasspy/piper-voices/tree/main/en/en_US/arctic/medium
- Colección VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Repositorio phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
