# Phoonnx/vits-tn_za-google_nwu-low-espeak

## Resumen

vits-tn_za-google_nwu-low-espeak es un modelo de síntesis de voz (text-to-speech) de arquitectura VITS desarrollado originalmente por Mycroft AI para su conjunto de voces Mimic3, y empaquetado por Phoonnx para su librería de inferencia ONNX homónima. El modelo convierte texto en castellano de España en audio para el idioma tswana (código ISO `tn`, variante `tn-ZA`), una lengua bantú hablada principalmente en Botsuana y Sudáfrica.

La relevancia del modelo es acotada pero específica: cubre una lengua de bajos recursos para la que existen pocas voces TTS de código abierto, y lo hace con un formato ONNX ligero (0,1 GB de repositorio) que puede ejecutarse en CPU sin necesidad de GPU. La entrada de texto no es texto plano directo, sino fonemas en alfabeto IPA generados por espeak-ng, lo que condiciona tanto la integración como la calidad de la pronunciación.

El modelo forma parte de la colección VITS de Phoonnx, un esfuerzo por reempaquetar voces Mimic3 y otros modelos VITS en un formato ONNX unificado y consumible desde Python (phoonnx) y desde el navegador (phoonnx.js), además de integrarse en el ecosistema de asistentes de voz OVOS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference with adversarial learning for end-to-end text-to-speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS, no generativo de texto) |
| Tipos de cuantizacion | no disponible (pesos ONNX empaquetados; no se documentan variantes de cuantizacion) |
| Idiomas soportados | tswana (`tn`, variante `tn-ZA`) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak-ng en alfabeto IPA |
| Tamano del repositorio | 0,1 GB |
| Autor original | Mycroft AI (voz `google-nwu_low`) |
| Empaquetado | Phoonnx (libreria `phoonnx`) |

## Arquitectura y entrenamiento

VITS es una arquitectura de síntesis de voz end-to-end que combina un codificador de texto, un prior variacional, un decodificador generativo basado en flujos normalizadores y un discriminador adversarial multiperiodo entrenado con pérdidas GAN, además de una alineación monotónica latente que sustituye a los tradicionales modelos acústicos y vocoders separados. El resultado es un modelo único que genera波形 de audio directamente a partir de fonemas, con una calidad natural razonable para su tamano.

No se dispone de información sobre el número de tokens, la composición del dataset de entrenamiento, ni sobre si se aplicaron técnicas de RLHF o ajuste fino adicional. La voz original `google-nwu_low` procede del repositorio `mimic3-voices` de Mycroft AI y se distribuye empaquetada por Phoonnx sin reentrenamiento documentado. La innovación técnica destacable en este empaquetado es la integración del front-end de texto: phoonnx delega la normalización y la conversión a fonemas en la librería `scriptconv`, que usa `EspeakPhonemizer` para producir la entrada IPA que espera el modelo.

## Capacidades

- Síntesis de voz (text-to-speech) para tswana (`tn-ZA`) a partir de fonemas IPA.
- Generación de audio en formato WAV mediante la API `synthesize_wav` de phoonnx.
- Integración con el ecosistema OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Ejecución en navegador a través de phoonnx.js (con entrada espeak o unicode).
- No soporta tool calling, function calling ni razonamiento multi-paso (no es un modelo de lenguaje).
- No dispone de modo thinking, visión ni audio de entrada.
- Capacidad multilingüe limitada al tswana; no se documentan otras lenguas.

## Casos de uso

- Asistentes de voz para tswana en OVOS: el modelo se selecciona en `mycroft.conf` mediante el plugin `ovos-tts-plugin-phoonnx` y permite dotar de salida de voz en tswana a un asistente doméstico sin depender de servicios en la nube.
- Accesibilidad para hablantes de tswana: lectura de textos en voz alta en aplicaciones de lectores de pantalla o de contenido, aprovechando el formato ONNX ligero para ejecución local en CPU.
- Señalización y anuncios automatizados en transporte o espacios públicos de Botsuana y Sudáfrica, donde el tswana es lengua vehicular, con generación de audio pregrabado o dinámico.
- Prototipado de aplicaciones de aprendizaje de lenguas: el modelo permite generar pronunciaciones de referencia en tswana para materiales didácticos, aunque la calidad depende del front-end espeak-ng.
- Investigación en TTS para lenguas de bajos recursos: sirve como línea base VITS reproducible y empaquetada en ONNX para comparar con modelos entrenados desde cero en tswana.
- Integración en pipelines de generación de audiolibros o pódcasts en tswana: la síntesis por frases con `synthesize_wav` permite procesar textos largos por segmentos y concatenar los WAV resultantes.
- Demos web de TTS multilingüe: mediante phoonnx.js y la demo en tigregotico.pt/demo se puede probar la voz en el navegador sin backend.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en la mayoría de despliegues; el modelo ONNX de 0,1 GB está pensado para ejecución en CPU.
- GPU recomendadas: no se documentan; el modelo no requiere GPU.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, etc.) e incluso en CPU modesta; el cuello de botella es el front-end espeak-ng, no la red neuronal.
- Opciones de despliegue: `phoonnx` (Python), `ovos-tts-plugin-phoonnx` (OVOS), `phoonnx.js` (navegador). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo TTS VITS.
- Latencia y throughput estimados: no disponibles; dependen del hardware y de la longitud del texto, pero al tratarse de un modelo VITS de baja capacidad y ejecución en CPU se espera una latencia de orden de segundos por frase.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vits-tn_za-google_nwu-low-espeak (este) | VITS | tswana (`tn-ZA`) | ONNX | CC-BY-SA-4.0 | Hugging Face, phoonnx, OVOS |
| Otras voces de la colección VITS de Phoonnx | VITS | multiples (segun voz) | ONNX | variable (segun upstream) | Hugging Face, phoonnx |
| Voces Mimic3 originales (Mycroft AI) | VITS | multiples | varios | variable | GitHub MycroftAI/mimic3-voices |
| Modelos TTS multilingües comerciales (p. ej. APIs cloud) | no disponible | amplio | API | propietaria | servicios cloud |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- La entrada debe ser fonemas IPA generados por espeak-ng; sin espeak-ng instalado, el fallback `espyak` puede producir fonemas distintos y provocar pronunciaciones incorrectas.
- Cobertura limitada a tswana (`tn-ZA`); no es un modelo multilingüe.
- No se documentan sesgos específicos, pero al ser una voz derivada de datos de Google y Mycroft AI puede reflejar sesgos de pronunciación o de registro del corpus original.
- Riesgo de alucinación no aplica en el sentido de generación de texto, pero sí de pronunciación errónea de palabras fuera del vocabulario fonético cubierto.
- Licencia CC-BY-SA-4.0: permite uso comercial con atribución y obliga a compartir bajo la misma licencia las obras derivadas; es necesario revisar las condiciones de compartición si se integra en productos propietarios.
- El modelo está empaquetado para phoonnx; su uso fuera de esa librería requiere manejar manualmente la entrada de fonemas y el formato ONNX.
- No hay información sobre calidad subjetiva (MOS) ni sobre el tamano exacto de parámetros, lo que dificulta evaluar su rendimiento frente a alternativas.
- La fecha de creación del repositorio (2026) y la ausencia de likes y descargas bajas (119) sugieren un modelo poco validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-tn_za-google_nwu-low-espeak
- Repositorio upstream (MycroftAI/mimic3-voices, voz `tn_ZA/google-nwu_low`): https://github.com/MycroftAI/mimic3-voices/tree/master/voices/tn_ZA/google-nwu_low
- Librería phoonnx: https://github.com/TigreGotico/phoonnx
- Librería scriptconv: https://github.com/TigreGotico/scriptconv
- phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
- Colección VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
