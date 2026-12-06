# Phoonnx/vits-ne_np-seto_bagh

## Resumen

`vits-ne_np-seto_bagh` es un modelo de síntesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por Wiseyak a partir de su proyecto `piper_tts` y empaquetado por Phoonnx para su librería de inferencia ONNX homónima. El modelo está especializado en nepalí (`ne-NP`) y convierte fonemas generados por espeak-ng (en alfabeto IPA) en audio de voz sintética. Con un tamaño de repositorio de aproximadamente 0,1 GB, es un modelo compacto orientado a despliegue ligero, incluso en entornos de bajos recursos.

El modelo resuelve el problema de la síntesis de voz en nepalí dentro del ecosistema OVOS (Open Voice OS), permitiendo integrar una voz nepalí en asistentes de voz y aplicaciones de lectura en ese idioma. Su empaquetado en formato ONNX y su integración con la librería `phoonnx` (y su plugin `ovos-tts-plugin-phoonnx`) lo hacen directamente utilizable en Python y en el asistente OVOS sin necesidad de infraestructura GPU dedicada.

Es relevante ahora porque amplía la cobertura lingüística de las voces VITS disponibles en el ecosistema open source, ofreciendo una opción para nepalí con licencia openrail y un pipeline de texto (normalización y fonemización vía `scriptconv` y espeak-ng) claramente documentado. No se dispone de información sobre el número de parámetros, la longitud de contexto ni el volumen de datos de entrenamiento en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (text-to-speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS; la entrada es texto/fonemas, no contexto de tokens de LLM) |
| Tipos de cuantizacion | no disponible (pesos en formato ONNX) |
| Idiomas soportados | nepalí (`ne-NP`) |
| Licencia | openrail |
| Formato de pesos | ONNX |
| Libreria de inferencia | `phoonnx` (Python), `phoonnx.js` (navegador) |
| Entrada de texto | fonemas espeak-ng en alfabeto IPA |
| Tamano del repositorio | ~0,1 GB |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech), un modelo generativo end-to-end que combina un codificador de texto, un prior variacional, un decodificador basado en flujo normalizador y un discriminador adversarial para generar waveforms directamente a partir de fonemas. Es la misma familia arquitectónica utilizada por Piper, lo que explica su reducido tamaño y su idoneidad para inferencia en tiempo real en CPU.

El modelo se distribuye empaquetado en formato ONNX para su ejecución con `phoonnx`. La entrada no es texto crudo, sino fonemas generados por espeak-ng en alfabeto IPA; la normalización y conversión del texto la realiza la librería `scriptconv` mediante `EspeakPhonemizer`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o fine-tuning adicionales. El modelo procede del proyecto `Wiseyak/piper_tts`, del que se hereda el trabajo de entrenamiento original.

## Capacidades

- Síntesis de voz (text-to-speech) en nepalí (`ne-NP`) a partir de fonemas espeak-ng en alfabeto IPA.
- Generación de audio WAV mediante `voice.synthesize_wav(text, wav_file)` en Python.
- Integración con el asistente OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Ejecución en navegador mediante `phoonnx.js` (con entrada espeak o unicode) y demo en vivo.
- Conversión y normalización de texto a fonemas mediante `scriptconv` y `EspeakPhonemizer`.
- No dispone de tool calling, razonamiento multi-paso, visión, audio de entrada ni modo thinking; es exclusivamente un modelo TTS.

## Casos de uso

- Asistente de voz en nepalí con OVOS: el modelo se selecciona en `mycroft.conf` mediante el plugin `ovos-tts-plugin-phoonnx` y proporciona respuestas habladas en nepalí a consultas del usuario, gracias a su reducido tamaño y su inferencia ONNX en CPU.
- Lectura de textos en nepalí: integración en aplicaciones de accesibilidad o de lectura de documentos que conviertan texto nepalí a fonemas con espeak-ng y sinteticen el audio con `phoonnx`.
- Síntesis de voz en el navegador: mediante `phoonnx.js` se puede ofrecer lectura en voz alta de contenido web en nepalí sin backend, usando la demo de TigreGotico como referencia.
- Generación de audiolibros o contenido educativo en nepalí: el modelo permite sintetizar pasajes largos por fragmentos, dado que la entrada es texto fonemizado y no requiere ventanas de contexto extensas.
- Prototipado de interfaces de voz para mercados nepalíes: al ser un modelo de 0,1 GB y licencia openrail, se puede desplegar en servidores modestos o dispositivos edge para validar productos de voz antes de invertir en modelos mayores.
- Investigación en TTS de bajos recursos: sirve como punto de partida para comparar la calidad de VITS frente a otras arquitecturas en nepalí, y para estudiar el impacto del front-end de espeak-ng frente a espyak en la pronunciación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo ONNX de ~0,1 GB, es previsible que funcione en CPU sin GPU dedicada, aunque no se confirman cifras oficiales.
- GPU recomendadas: no disponible; no se documentan requisitos de GPU.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del repositorio, aunque no se confirma en la documentación.
- Opciones de despliegue: `phoonnx` (Python) con `TTSModelManager`, plugin `ovos-tts-plugin-phoonnx` para OVOS, y `phoonnx.js` en el navegador. Requiere espeak-ng instalado (`apt install espeak-ng`) o el extra `phoonnx[espeak]` (espyak).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Tamano | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| `Phoonnx/vits-ne_np-seto_bagh` | VITS | nepalí (`ne-NP`) | ~0,1 GB | openrail | ONNX | Hugging Face, vía phoonnx |
| `Wiseyak/piper_tts` (upstream) | VITS / Piper | múltiples (incluye nepalí) | no disponible | openrail | no disponible | Hugging Face |
| Otras voces de la colección VITS de Phoonnx | VITS | varios idiomas | variable | openrail | ONNX | Hugging Face, vía phoonnx |

No se dispone de datos de rendimiento comparativo (MOS, latencia) entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- La calidad de pronunciación depende del front-end de fonemización: con espeak-ng puede diferir de espyak, y el propio autor advierte que algunas palabras pueden pronunciarse mal con espyak.
- Requiere instalar espeak-ng de forma explícita; sin él, la síntesis no funciona correctamente.
- El modelo solo soporta nepalí (`ne-NP`); no es multilingüe.
- No se documentan sesgos específicos, pero al ser un modelo entrenado con un corpus concreto, puede presentar sesgos de pronunciación o prosodia no evaluados.
- Riesgo de alucinación en el sentido de prosodia o pronunciación incorrecta de palabras fuera del dominio de entrenamiento; no se han publicado evaluaciones de calidad.
- La licencia openrail puede imponer restricciones de uso comercial; conviene revisar los términos exactos de la licencia openrail antes de un despliegue en producción.
- No se dispone de información sobre parámetros, datos de entrenamiento ni benchmarks, lo que limita la evaluación rigurosa previa a producción.
- El modelo está pensado para inferencia vía `phoonnx`; no se documenta compatibilidad directa con otros runners TTS como Piper o Coqui.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-ne_np-seto_bagh
- Upstream `Wiseyak/piper_tts`: https://huggingface.co/Wiseyak/piper_tts
- Librería phoonnx: https://github.com/TigreGotico/phoonnx
- Librería scriptconv: https://github.com/TigreGotico/scriptconv
- phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en vivo: https://tigregotico.pt/demo
- Colección VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
