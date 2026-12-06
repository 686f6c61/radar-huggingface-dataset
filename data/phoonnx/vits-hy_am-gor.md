# Phoonnx/vits-hy_am-gor

## Resumen

vits-hy_am-gor es un modelo de síntesis de voz (text-to-speech) basado en la arquitectura VITS, empaquetado por Phoonnx para su librería de inferencia ONNX homónima. El modelo original fue entrenado por el autor davit312 dentro del proyecto piper-TTS-Armenian (versión v3) y aquí se redistribuye en formato ONNX listo para producción. Su propósito es generar voz sintética en armenio (hy-AM) a partir de texto, un idioma con escasa cobertura en el ecosistema TTS abierto.

El modelo no es un LLM ni un transformer de propósito general: es un sistema neuronal condicional de voz-a-forma-de-onda que combina un codificador de texto, un prior variacional y un decodificador de audio en una sola red. La entrada no es texto crudo, sino fonemas en alfabeto IPA generados mediante espeak-ng, lo que hace que la calidad dependa directamente del front-end fonemizador.

Es relevante ahora porque cubre una lengua de bajos recursos (armenio) con un pipeline reproducible y ligero (repositorio de 0,1 GB), integrable en asistentes de voz como OVOS y ejecutable tanto en Python como en navegador mediante phoonnx.js. Su licencia GPL-2.0 condiciona su uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VITS (variational inference TTS, extremo a extremo) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (TTS; entrada por frase, longitud no especificada) |
| Tipos de cuantización | ONNX (formato de despliegue); no se documentan variantes cuantizadas |
| Idiomas soportados | armenio (hy, variante hy-AM) |
| Licencia | GPL-2.0 |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak-ng en alfabeto IPA |
| Autor original | davit312 |
| Empaquetador | Phoonnx |
| Tamaño del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

VITS es una arquitectura de síntesis de voz de extremo a extremo que integra en una única red un codificador de texto, un prior variacional condicionado por alineamientos monotónicos (MAS, monotonic alignment search), un decodificador generativo de audio y un discriminador adversarial entrenado de forma conjunta. Este diseño permite generar forma de onda directamente desde fonemas sin necesidad de un vocoder externo, lo que simplifica el despliegue y reduce la latencia frente a pipelines en cascada.

El modelo procede del proyecto piper-TTS-Armenian de davit312 (versión v3) y ha sido reempaquetado por Phoonnx para su ejecución con ONNX Runtime. No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del corpus, ni si se aplicaron técnicas de RLHF o ajuste fino preferencial; estos detalles no están documentados en la model card. La innovación destacable es el empaquetado ligero y multiplataforma (Python, OVOS y navegador vía phoonnx.js) junto con la integración del front-end de fonemización espeak-ng.

## Capacidades

- Síntesis de voz en armenio (hy-AM) a partir de texto escrito en dicho idioma.
- Conversión texto-a-fonemas mediante espeak-ng (fonemizador `EspeakPhonemizer` de scriptconv), con entrada en alfabeto IPA.
- Generación de audio en formato WAV mediante la API `synthesize_wav` de phoonnx.
- Integración como plugin TTS en el ecosistema OVOS (`ovos-tts-plugin-phoonnx`), configurable en `mycroft.conf`.
- Ejecución en navegador mediante phoonnx.js con entrada espeak o unicode.
- Normalización y conversión de texto previa a la síntesis mediante la librería scriptconv.
- No soporta tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada; es exclusivamente un modelo TTS.

## Casos de uso

- Asistentes de voz en armenio: integración en OVOS como módulo TTS para respuestas habladas en hy-AM, aprovechando el plugin oficial y la configuración declarativa en `mycroft.conf`.
- Lectura de contenidos accesibles: conversión de artículos, noticias o documentación en armenio a audio para usuarios con discapacidad visual o para consumo en movilidad.
- Audiolibros y narración automatizada: generación de pistas WAV por frase mediante `synthesize_wav`, encadenables en un pipeline de post-producción para producir capítulos narrados.
- Sistemas de megafonía y avisos públicos: síntesis de anuncios dinámicos en armenio para transporte, aeropuertos o comercios, con latencia baja al ser un modelo de 0,1 GB y ejecución ONNX.
- Prototipado de interfaces conversacionales: uso en demos web con phoonnx.js para validar experiencias de voz en armenio sin infraestructura de servidor.
- Localización de productos de software: generación de locuciones y mensajes de voz en armenio para aplicaciones que hasta ahora solo cubrían lenguas mayoritarias.
- Investigación en TTS de bajos recursos: base reproducible para experimentos de fonemización, prosodia o ajuste fino sobre armenio, dado el empaquetado abierto y la trazabilidad al modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; por el tamaño del repositorio (0,1 GB) y la naturaleza VITS, se espera un consumo bajo, del orden de cientos de MB, aunque no se documenta una cifra oficial.
- GPU recomendadas: no se especifican; al ser ONNX, puede ejecutarse en CPU y en GPU de gama baja sin requisitos especiales.
- Cabe en GPU de consumo: previsiblemente sí, en cualquier GPU con soporte ONNX Runtime (incluidas integradas), aunque no hay confirmación oficial.
- Opciones de despliegue: phoonnx (Python), phoonnx.js (navegador), plugin `ovos-tts-plugin-phoonnx` para OVOS, y ONNX Runtime como backend subyacente.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vits-hy_am-gor (este) | VITS | hy-AM | ONNX | GPL-2.0 | Hugging Face (Phoonnx) |
| davit312/piper-TTS-Armenian v3 | VITS (Piper) | hy-AM | Piper/ONNX | GPL-2.0 (según upstream) | Hugging Face |
| Otros VITS de la colección Phoonnx | VITS | varios | ONNX | variable | Hugging Face (colección VITS) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Licencia GPL-2.0: su uso en productos propietarios exige cumplir las obligaciones de copyleft; revisar compatibilidad antes de integrarlo comercialmente.
- Dependencia de espeak-ng: la calidad fonética depende del fonemizador; con el port espyak algunos fonemas difieren y el modelo puede pronunciar mal ciertas palabras.
- Cobertura monolingüe: solo armenio (hy-AM); no admite otros idiomas sin reentrenamiento.
- Riesgo de alucinación acústica: como todo TTS generativo, puede producir prosodia incorrecta, artefactos o pronunciaciones erróneas en textos no vistos, especialmente con nombres propios o extranjerismos.
- Sin métricas publicadas: no hay benchmarks objetivos (MOS, WER) en la información disponible, lo que dificulta evaluar su calidad frente a alternativas.
- Sesgos: no documentados; al entrenarse presumiblemente con un corpus limitado de armenio, puede reflejar sesgos de hablantes, registro o dialecto del dataset original.
- Longitud de entrada: no se especifica el límite de caracteres o fonemas por síntesis; conviene segmentar frases largas.
- Fecha de creación futura en los metadatos (2026): verificar la vigencia y el mantenimiento del repositorio antes de adoptarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-hy_am-gor
- Modelo upstream: https://huggingface.co/davit312/piper-TTS-Armenian/tree/main/v3
- Librería phoonnx: https://github.com/TigreGotico/phoonnx
- Librería scriptconv: https://github.com/TigreGotico/scriptconv
- phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
- Colección VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
