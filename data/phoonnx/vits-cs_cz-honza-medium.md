# Phoonnx/vits-cs_cz-honza-medium

## Resumen

vits-cs_cz-honza-medium es un modelo de síntesis de voz (text-to-speech) en checo (cs-CZ) basado en la arquitectura VITS, desarrollado originalmente por Thomcles a partir de su release Piper-TTS-Czech/medium y empaquetado por Phoonnx para su librería ONNX de TTS. El modelo convierte texto en fonemas mediante espeak-ng (alfabeto IPA) y genera audio de forma extremo a extremo, sin necesidad de un pipeline acústico separado.

Su relevancia radica en que es una voz concreta (identificador `cs-CZ_honza_medium`) lista para producción en entornos ONNX, integrable tanto en Python como en el ecosistema OVOS/Mycroft mediante el plugin `ovos-tts-plugin-phoonnx`, y también en navegador a través de phoonnx.js. El repositorio ocupa unos 0,1 GB, lo que lo hace ligero y desplegable en CPU.

No se dispone de información sobre el número de parámetros, la longitud de contexto ni el volumen de datos de entrenamiento en la documentación proporcionada; la ficha refleja únicamente los datos publicados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VITS (variacional, extremo a extremo, TTS) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | checo (cs-CZ) |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak (alfabeto IPA) |
| Tamaño del repositorio | ~0,1 GB |
| Librería | phoonnx |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

VITS es una arquitectura de síntesis de voz condicional variacional que combina un codificador de texto, un prior variacional, un decodificador generativo y un discriminador adversarial entrenado de forma conjunta, lo que permite generar waveforms directamente desde fonemas sin un vocoder externo. En este caso el modelo parte del release de Thomcles (Piper-TTS-Czech, variante medium), reempaquetado en formato ONNX para su ejecución con phoonnx.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas adicionales más allá de la propia arquitectura VITS y del front-end fonemizador basado en espeak-ng.

## Capacidades

- Síntesis de voz a partir de texto en checo (cs-CZ), con salida en formato WAV.
- Conversión de texto a fonemas IPA mediante espeak-ng (a través de `scriptconv` y su `EspeakPhonemizer`).
- Ejecución en Python mediante `phoonnx.model_manager.TTSModelManager`.
- Integración en asistentes de voz OVOS/Mycroft mediante `ovos-tts-plugin-phoonnx`.
- Ejecución en navegador mediante phoonnx.js (con entrada espeak o unicode).
- No soporta tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada; es exclusivamente TTS.
- Capacidad multilingüe limitada al checo.

## Casos de uso

- Asistentes de voz domésticos: integración en OVOS/Mycroft seleccionando la voz `piper_community/Thomcles/cs-CZ_honza_medium` en `mycroft.conf` para respuestas habladas en checo.
- Lectura de contenido en checo: convertir artículos, noticias o documentación a audio WAV para accesibilidad o consumo pasivo.
- Generación de audiolibros o podcasts: sintetizar textos largos por lotes mediante la API de phoonnx en Python.
- Interfaces de voz en aplicaciones web: usar phoonnx.js para sintetizar en el navegador sin depender de un servidor, con la demo en tigregotico.pt/demo como referencia.
- Sistemas de anuncios o avisos automatizados: generar mensajes pregrabados en checo para transporte, comercio o telefonía.
- Pruebas y prototipado de pipelines TTS: al ser un modelo ONNX ligero (~0,1 GB), sirve para validar integraciones de TTS en CPU antes de escalar a voces mayores.
- Localización de contenido: doblaje o sustitución de voz en aplicaciones dirigidas al mercado checo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; al ser un modelo ONNX de ~0,1 GB, es previsible que funcione en CPU sin GPU dedicada, aunque no se confirma en la documentación.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; el tamaño reducido sugiere que cabría en cualquier GPU moderna, pero no hay datos oficiales.
- Opciones de despliegue: phoonnx (Python), `ovos-tts-plugin-phoonnx` (OVOS/Mycroft), phoonnx.js (navegador). Requiere espeak-ng instalado (o el extra `phoonnx[espeak]` con espyak).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. Como referencia cualitativa, este modelo pertenece a la familia Piper-TTS-Czech (variante medium) de Thomcles, y comparte arquitectura VITS con el resto de la colección de modelos VITS empaquetados por Phoonnx, pero no se aportan métricas comparativas.

| Modelo | Arquitectura | Idioma | Licencia | Formato | Parámetros |
|---|---|---|---|---|---|
| vits-cs_cz-honza-medium | VITS | cs-CZ | MIT | ONNX | no disponible |
| Otros VITS de la colección Phoonnx | VITS | varios | según modelo | ONNX | no disponible |

## Limitaciones y advertencias

- Solo soporta checo (cs-CZ); no es multilingüe.
- Requiere espeak-ng instalado; sin él, la alternativa espyak puede pronunciar mal algunas palabras, según advierte la model card.
- La entrada debe ser texto en checo; textos en otros idiomas o con caracteres no soportados pueden producir fonemas incorrectos.
- Riesgo de pronunciación errónea en palabras extranjeras, siglas o nombres propios por depender del fonemizador espeak.
- No se dispone de información sobre sesgos de voz, calidad subjetiva (MOS) ni robustez ante ruido o texto mal formateado.
- Licencia MIT: permite uso comercial, pero se recomienda revisar los términos del release original de Thomcles.
- Alucinación en TTS se traduce en artefactos de audio o prosodia anómala; no hay métricas publicadas al respecto.
- No es un modelo de lenguaje: no genera texto, no razona y no soporta instrucciones complejas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-cs_cz-honza-medium
- Upstream (Thomcles/Piper-TTS-Czech): https://huggingface.co/Thomcles/Piper-TTS-Czech/tree/main/medium
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Repositorio phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
- Colección VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
