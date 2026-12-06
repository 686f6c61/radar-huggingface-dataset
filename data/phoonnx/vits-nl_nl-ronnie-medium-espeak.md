# Phoonnx/vits-nl_nl-ronnie-medium-espeak

## Resumen

vits-nl_nl-ronnie-medium-espeak es un modelo de síntesis de voz (text-to-speech) en neerlandés, empaquetado por Phoonnx para su librería de inferencia ONNX homónima. El modelo original procede de Rhasspy, concretamente de la voz `nl_NL/ronnie/medium` del repositorio piper-voices, y emplea la arquitectura VITS, un modelo generativo adversario condicionado por texto que sintetiza forma de onda de audio directamente a partir de fonemas. El autor del empaquetado es Phoonnx, que lo distribuye con licencia MIT y un tamaño de repositorio de aproximadamente 0,1 GB.

La relevancia de esta ficha es acotada: se trata de una voz TTS concreta para neerlandés de los Países Bajos, no de un modelo de lenguaje. Su interés práctico reside en que permite integrar síntesis de voz local y ligera en asistentes de voz y sistemas de domótica, en particular dentro del ecosistema OVOS, sin depender de servicios en la nube. El modelo recibe fonemas espeak en alfabeto IPA como entrada de texto, de modo que requiere un fonemizador externo (espeak-ng o su port espyak) para funcionar.

Conviene señalar que el propio autor indica que este repositorio está reemplazado por una versión posterior, `Phoonnx/vits-nl_nl-ronnie-medium-espeak-v2`, que recoge el reentrenamiento de la voz sobre los modelos base de Piper 1.5. Por tanto, esta ficha describe una versión obsoleta de la voz, útil solo por compatibilidad con despliegues existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (text-to-speech generativo) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto) |
| Tipos de cuantizacion | no disponible (pesos en formato ONNX) |
| Idiomas soportados | neerlandés de los Países Bajos (nl-NL) |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak en alfabeto IPA |
| Tamaño del repositorio | 0,1 GB |
| Libreria de inferencia | phoonnx |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

El modelo emplea VITS, una arquitectura de síntesis de voz de extremo a extremo que combina un codificador de texto, un prior variacional, un decodificador generativo y un discriminador adversarial entrenado de forma conjunta, con alineamiento monotónico aprendido de manera implícita. La salida es forma de onda de audio directamente, sin etapa vocoder separada explícita en el pipeline de uso. La variante "medium" corresponde a la clasificación de tamaño de las voces de Piper, aunque no se dispone del número de parámetros en la información proporcionada.

En cuanto al entrenamiento, la model card indica que la voz original fue desarrollada por Rhasspy y que posteriormente fue reentrenada sobre los modelos base de Piper 1.5, dando lugar a la versión v2. No se detallan en la información disponible el número de tokens, la composición del dataset, ni si se aplicaron técnicas de RLHF o ajuste por preferencias, algo por otra parte poco habitual en modelos TTS. La innovación técnica destacable en el uso práctico es la dependencia de un fonemizador externo: el texto se normaliza y convierte a fonemas espeak mediante la librería scriptconv, y la calidad de pronunciación depende de que el conjunto de fonemas coincida con el esperado por el modelo.

## Capacidades

- Síntesis de voz en neerlandés de los Países Bajos a partir de texto escrito.
- Generación de audio en formato WAV mediante la API `synthesize_wav` de phoonnx.
- Fonemización de entrada mediante espeak-ng o el port espyak, con normalización de texto delegada a scriptconv.
- Integración como plugin de TTS en OVOS (`ovos-tts-plugin-phoonnx`), configurable mediante `mycroft.conf`.
- Ejecución en navegador a través de phoonnx.js, que soporta voces VITS con entrada espeak o unicode.
- No soporta tool calling, agentes, razonamiento multi-step ni otras capacidades propias de modelos de lenguaje: es exclusivamente un modelo de síntesis de voz.
- No dispone de modo thinking, visión ni audio de entrada.

## Casos de uso

- Asistentes de voz locales en OVOS: el modelo se instala como plugin `ovos-tts-plugin-phoonnx` y se selecciona la voz `piper/nl_NL-ronnie-medium` en `mycroft.conf`, de modo que el asistente responde en neerlandés sin enviar texto a servicios externos.
- Domótica y altavoces inteligentes autoalojados: al ocupar 0,1 GB y ejecutarse sobre ONNX, puede desplegarse en dispositivos de bajos recursos para anunciar estados, alarmas y notificaciones en nl-NL.
- Lectura de contenido en aplicaciones neerlandesas: integración en un pipeline Python que reciba texto (noticias, artículos, correo) y genere WAV mediante `synthesize_wav` para su reproducción o almacenamiento.
- Accesibilidad: conversión de texto a voz para usuarios con discapacidad visual en entornos de escritorio o web, usando phoonnx.js para síntesis en el propio navegador sin backend.
- Prototipado de interfaces conversacionales: al ser una voz "medium" de Piper, permite iterar rápidamente en demos de asistentes en neerlandés antes de pasar a una voz de mayor calidad o a la versión v2.
- Generación de avisos pregrabados: producción por lotes de mensajes de voz para transporte público, comercios o sistemas de megafonía en neerlandés, aprovechando la inferencia local y la licencia MIT.
- Pruebas de regresión de pipelines TTS: servir como referencia estable en tests automatizados de fonemización y síntesis dentro de proyectos que usen scriptconv y phoonnx.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con cifras concretas; el repositorio ocupa 0,1 GB, por lo que el modelo es muy ligero y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU con unos pocos cientos de MB de memoria libre es suficiente, incluidas GTX 1050, RTX 2060, RTX 3060, RTX 4090, A100 o H100.
- Cabe en GPU consumer: sí, en la práctica totalidad de tarjetas actuales, e incluso es viable la inferencia en CPU.
- Opciones de despliegue: phoonnx (Python), el plugin `ovos-tts-plugin-phoonnx` para OVOS y phoonnx.js en el navegador. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo TTS de este tipo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Dependencia adicional: es necesario instalar espeak-ng en el sistema (`apt install espeak-ng`) o bien la extra `phoonnx[espeak]`, que aporta el port espyak.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Phoonnx/vits-nl_nl-ronnie-medium-espeak | VITS | nl-NL | MIT | ONNX | Versión obsoleta, reemplazada por v2 |
| Phoonnx/vits-nl_nl-ronnie-medium-espeak-v2 | VITS | nl-NL | MIT (según upstream) | ONNX | Reentrenada sobre Piper 1.5; reemplaza a este modelo |
| rhasspy/piper-voices (nl_NL/ronnie/medium) | VITS | nl-NL | MIT | ONNX | Modelo upstream original de Rhasspy |

No se dispone de datos de benchmarks que permitan comparar el rendimiento objetivo frente a otras voces TTS en neerlandés. La comparación se limita a parámetros estructurales y disponibilidad.

## Limitaciones y advertencias

- Modelo obsoleto: la model card indica explícitamente que este repositorio queda reemplazado por `Phoonnx/vits-nl_nl-ronnie-medium-espeak-v2`; para nuevos despliegues conviene usar la versión v2.
- Dependencia crítica de espeak-ng: sin el binario instalado, la síntesis falla; con el port espyak algunos fonemas difieren de espeak-ng y el modelo puede pronunciar mal ciertas palabras.
- Cobertura lingüística limitada a nl-NL; no está pensado para otros idiomas ni para mezcla de lenguas.
- Al ser un modelo TTS y no un modelo de lenguaje, no razona ni verifica hechos: la calidad depende del texto de entrada y de la fonemización, y puede producir pronunciaciones incorrectas en nombres propios, siglas o extranjerismos.
- No se dispone de información sobre sesgos acústicos (por ejemplo, de género o de variedad dialectal) en la documentación proporcionada.
- Licencia MIT declarada por el upstream en la model card de rhasspy/piper-voices; conviene verificar los términos del repositorio upstream antes de un uso comercial a gran escala.
- No se documentan cifras de latencia, throughput ni calidad subjetiva (MOS), lo que dificulta la planificación de capacidad en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-nl_nl-ronnie-medium-espeak
- Versión sucesora: https://huggingface.co/Phoonnx/vits-nl_nl-ronnie-medium-espeak-v2
- Upstream (Rhasspy piper-voices, nl_NL/ronnie/medium): https://huggingface.co/rhasspy/piper-voices/tree/main/nl/nl_NL/ronnie/medium
- Colección de modelos VITS empaquetados para phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
- Librería phoonnx: https://github.com/TigreGotico/phoonnx
- Librería scriptconv: https://github.com/TigreGotico/scriptconv
- phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
