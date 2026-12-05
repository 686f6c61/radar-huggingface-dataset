# Phoonnx/vits-hf_community_russdill_kronk

## Resumen

`Phoonnx/vits-hf_community_russdill_kronk` es un modelo de síntesis de voz (text-to-speech) de arquitectura VITS, empaquetado en formato ONNX por el proyecto Phoonnx para su uso con su librería de TTS. El modelo original procede de russdill, concretamente de la variante `en/en_US/kronk/medium` de su familia Kronk, y Phoonnx lo ha adaptado para integrarse en su ecosistema de voces Piper-compatibles. Está pensado para convertir texto en inglés estadounidense en audio inteligible de forma local y ligera.

El modelo resuelve el problema de disponer de una voz TTS en inglés americano ejecutable sin infraestructura pesada: el repositorio ocupa apenas 0,1 GB y se distribuye como ONNX, lo que permite inferencia en CPU y en dispositivos de bajos recursos. Su relevancia radica en la integración con OVOS (OpenVoiceOS) y con la cadena de herramientas de Phoonnx, que incluye normalización de texto mediante `scriptconv` y fonemización con espeak-ng.

La entrada del modelo no es texto plano, sino fonemas en alfabeto IPA generados por espeak-ng. Esto condiciona tanto su uso como su calidad: la corrección de la pronunciación depende de la fidelidad del fonemizador empleado. La licencia es MIT y el idioma declarado es únicamente `en-US`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference text-to-speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica contexto de LLM) |
| Tipos de cuantizacion | no disponible (pesos ONNX; el repo no detalla variantes) |
| Idiomas soportados | en-US |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak en alfabeto IPA |
| Tamano del repositorio | 0,1 GB |
| Libreria | phoonnx |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

VITS es una arquitectura de síntesis de voz de extremo a extremo que combina un codificador de texto, un prior variacional, un decodificador generativo basado en flujos normalizadores y un discriminador adversarial entrenado de forma condicional. En lugar de depender de un vocoder externo, VITS genera la forma de onda directamente, lo que reduce la latencia y simplifica el despliegue. El modelo empaquetado aquí es la variante `medium` de la voz Kronk de russdill para inglés estadounidense.

No se dispone de información sobre el número de tokens, la composición del dataset de entrenamiento, ni sobre si se aplicaron técnicas de RLHF o ajuste fino posteriores. La model card únicamente indica la procedencia upstream y el formato de entrada fonémica. La innovación práctica de este empaquetado es la conversión a ONNX y la integración con la cadena `scriptconv` + espeak-ng, que normaliza el texto y lo transforma en fonemas IPA antes de la inferencia.

## Capacidades

- Síntesis de voz a partir de texto en inglés estadounidense (en-US).
- Generación de audio en formato WAV mediante la API `synthesize_wav` de Phoonnx.
- Entrada fonémica en alfabeto IPA, lo que permite control fino de la pronunciación si se dispone de una transcripción fonémica correcta.
- Integración con OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Ejecución local en CPU gracias al formato ONNX y al reducido tamaño del modelo.
- Soporte de normalización de texto previa mediante `scriptconv`.
- No soporta tool calling, agentes, visión, audio de entrada ni razonamiento multi-paso; es exclusivamente un modelo TTS.

## Casos de uso

- Asistentes de voz locales en OVOS: el modelo se selecciona en `mycroft.conf` mediante el plugin de Phoonnx y proporciona respuestas habladas en inglés sin depender de servicios en la nube.
- Lectura de notificaciones y alertas en aplicaciones de escritorio: al ser un modelo ONNX de 0,1 GB, puede empaquetarse dentro de una aplicación y generar audio bajo demanda sin conexión.
- Prototipado de interfaces conversacionales: los desarrolladores pueden integrar la voz en un pipeline Python con `TTSModelManager` y validar la experiencia de usuario antes de invertir en un TTS comercial.
- Generación de audiolibros o contenido narrado en inglés: la entrada fonémica permite corregir pronunciaciones problemáticas editando la transcripción IPA.
- Sistemas de accesibilidad: lectura en voz alta de texto en pantalla para usuarios con discapacidad visual, ejecutándose en hardware modesto.
- Pruebas automatizadas de pipelines de audio: la naturaleza determinista y ligera del modelo facilita generar fixtures de audio en CI sin GPU.
- Demos web: mediante `phoonnx.js` la misma voz puede ejecutarse en el navegador con entrada espeak o unicode.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo ONNX de 0,1 GB, es probable que quepa en memoria RAM de sistema sin GPU dedicada, aunque no se confirma en la documentación.
- GPU recomendadas: no disponible; el modelo está diseñado para ejecución en CPU.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño, aunque no se especifica.
- Opciones de despliegue: Phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS, y `phoonnx.js` para navegador.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Tamano | Licencia | Formato |
|---|---|---|---|---|---|
| Phoonnx/vits-hf_community_russdill_kronk | VITS | en-US | 0,1 GB | MIT | ONNX |
| Piper (voces comunitarias) | VITS | multiidioma | variable | MIT (segun voz) | ONNX |
| Coqui TTS (VITS) | VITS | multiidioma | variable | MPL 2.0 / variable | PyTorch |
| Otras voces de la coleccion Phoonnx VITS | VITS | variable | variable | variable | ONNX |

La comparación directa con Piper es la más pertinente, ya que la propia model card referencia la voz como `piper_community/russdill/en-US_kronk`. No se dispone de métricas objetivas (MOS, WER de transcripción) para comparar calidad entre estas alternativas.

## Limitaciones y advertencias

- Solo soporta inglés estadounidense; no hay soporte multilingüe declarado.
- La calidad de pronunciación depende de espeak-ng: si se usa el port espyak, algunos fonemas difieren y el modelo puede pronunciar mal ciertas palabras, según advierte la propia model card.
- Requiere instalar espeak-ng de forma externa (`apt install espeak-ng`) o el extra `phoonnx[espeak]`.
- No se han publicado métricas de calidad (MOS, inteligibilidad) ni benchmarks.
- Riesgo de artefactos o entonación incorrecta en textos con abreviaturas, siglas o dominios especializados, al depender de la normalización previa de `scriptconv`.
- La licencia MIT permite uso comercial, pero la model card remite a los términos del release upstream; conviene verificar la licencia original de russdill antes de un despliegue comercial.
- El repositorio tiene pocas descargas (113) y ningún "like", lo que sugiere escasa validación por parte de la comunidad.
- No apto para tareas de razonamiento, generación de texto ni comprensión de audio.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/Phoonnx/vits-hf_community_russdill_kronk)
- [Upstream russdill/kronk (en_US, medium)](https://huggingface.co/russdill/kronk/tree/main/en/en_US/kronk/medium)
- [Repositorio phoonnx](https://github.com/TigreGotico/phoonnx)
- [Repositorio scriptconv](https://github.com/TigreGotico/scriptconv)
- [Repositorio phoonnx.js](https://github.com/TigreGotico/phoonnx.js)
- [Demo en navegador](https://tigregotico.pt/demo)
- [Coleccion VITS de Phoonnx](https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65)
