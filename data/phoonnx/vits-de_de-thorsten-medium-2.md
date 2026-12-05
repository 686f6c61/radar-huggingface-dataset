# Phoonnx/vits-de_de-thorsten-medium

## Resumen

`vits-de_de-thorsten-medium` es un modelo de síntesis de voz (text-to-speech) en alemán empaquetado por Phoonnx para su librería ONNX `phoonnx`. El modelo original es de Rhasspy y procede del repositorio `rhasspy/piper-voices`, en la ruta `de/de_DE/thorsten/medium`, por lo que se trata de una voz Piper de tamaño medio para alemán estándar (de-DE). Phoonnx se limita a reempaquetar los pesos en formato ONNX y a integrarlos en su ecosistema de inferencia TTS en Python y OVOS.

La arquitectura es VITS, un modelo generativo de extremo a extremo que combina un codificador de texto, un prior variacional, un decodificador y un discriminador adversarial entrenado con pérdidas GAN, y que produce audio directamente a partir de fonemas. La entrada de texto no es texto crudo, sino fonemas en alfabeto IPA generados con espeak-ng, lo que condiciona tanto la calidad como las dependencias de despliegue.

Es relevante en el contexto de asistentes de voz autoalojados y sistemas OVOS/Mycroft: ofrece una voz alemana de tamaño contenido (repo de 0,1 GB) con licencia MIT, que puede ejecutarse en CPU mediante ONNX Runtime. Conviene señalar que el propio autor indica que este repositorio queda sustituido por `Phoonnx/vits-de_de-thorsten-medium-espeak-v2`, reentrenado sobre los modelos base de Piper 1.5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (text-to-speech extremo a extremo, ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS, no autoregresivo de texto) |
| Tipos de cuantizacion | no disponible (pesos ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | aleman (de-DE) |
| Licencia | MIT |
| Formato de pesos | ONNX (empaquetado para la libreria phoonnx) |

## Arquitectura y entrenamiento

VITS es un modelo condicional variacional de extremo a extremo que aprende a mapear secuencias de fonemas a formas de onda mediante entrenamiento adversarial (GAN) combinado con modelado variacional y alineamiento monotónico latente. La entrada se compone de fonemas en alfabeto IPA obtenidos con espeak-ng, y la salida es audio directamente sintetizado, sin etapa vocoder separada explícita en la interfaz de usuario.

Según la model card, el modelo procede de Rhasspy y fue reentrenado por el upstream sobre los modelos base de Piper 1.5. No se proporcionan en la información disponible datos sobre número de tokens de entrenamiento, composición del dataset, horas de audio, ni sobre el uso de RLHF/DPO (no aplicable en TTS de este tipo). Tampoco se detalla el proceso de destilación ni la configuración exacta de entrenamiento del checkpoint "medium".

## Capacidades

- Síntesis de voz en alemán estándar (de-DE) a partir de texto, con salida en WAV.
- Fonemización mediante espeak-ng (o el port espyak incluido en el extra `phoonnx[espeak]`).
- Entrada basada en fonemas IPA, no en texto crudo: la normalización y conversión de texto la realiza la librería `scriptconv`.
- Integración con OVOS mediante el plugin `ovos-tts-plugin-phoonnx`, seleccionable en `mycroft.conf`.
- Ejecución en Python a través de `phoonnx.model_manager.TTSModelManager` y `voice.synthesize_wav`.
- Ejecución en navegador mediante `phoonnx.js` (proyecto relacionado, con demo en tigregotico.pt/demo).
- No soporta tool calling, agentes, visión, audio de entrada ni modo de razonamiento: es exclusivamente un modelo TTS.
- Capacidad multilingüe: limitada al alemán; no se documentan otras lenguas en este checkpoint.

## Casos de uso

- Asistentes de voz autoalojados en OVOS/Mycroft: el plugin `ovos-tts-plugin-phoonnx` permite seleccionar la voz `piper/de_DE-thorsten-medium` en `mycroft.conf`, de modo que un asistente doméstico en alemán puede responder con voz sintética sin depender de servicios en la nube.
- Lectura de notificaciones y alertas en aplicaciones de escritorio o domótica: al ejecutarse sobre ONNX Runtime en CPU, encaja en dispositivos de bajos recursos que necesitan locución en alemán con latencia aceptable.
- Generación de audiolibros o contenido narrado en alemán por lotes: la API `synthesize_wav` permite procesar textos largos fragmentados en frases y volcar cada una a un fichero WAV.
- Accesibilidad: conversión de texto a voz para lectores de pantalla o interfaces de usuario en alemán, con un modelo de 0,1 GB que se distribuye junto a la aplicación.
- Pruebas de integración continua en pipelines TTS: al ser determinista y ligero, sirve para validar la cadena texto → fonemas → audio en tests automatizados de aplicaciones de voz.
- Síntesis en el navegador: mediante `phoonnx.js` y la demo asociada, se puede ofrecer pronunciación alemana en aplicaciones web de aprendizaje de idiomas sin backend dedicado.
- Prototipado de interfaces conversacionales en alemán: útil para validar flujos de diálogo antes de invertir en voces comerciales o modelos de mayor calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,1 GB, por lo que el modelo es apto para ejecución en CPU.
- GPU recomendadas: no se especifican; al ser un modelo VITS pequeño empaquetado en ONNX, no requiere GPU dedicada.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con unos pocos GB de memoria; no se documentan requisitos mínimos.
- Opciones de despliegue: `phoonnx` (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS/Mycroft, y `phoonnx.js` en navegador. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo TTS VITS).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Phoonnx/vits-de_de-thorsten-medium (este) | VITS (ONNX) | de-DE | repo 0,1 GB | MIT | Hugging Face, phoonnx, OVOS |
| Phoonnx/vits-de_de-thorsten-medium-espeak-v2 | VITS (ONNX) | de-DE | no disponible | MIT (upstream) | Hugging Face; sustituye a este repositorio |
| rhasspy/piper-voices (de_DE/thorsten/medium) | VITS (Piper) | de-DE | no disponible | MIT | Hugging Face (upstream) |
| Modelos TTS comerciales en aleman | no disponible | de-DE | no disponible | propietaria | APIs comerciales |

No se dispone de datos de rendimiento comparativo (MOS, RTF, WER) en la información proporcionada.

## Limitaciones y advertencias

- Repositorio sustituido: el autor indica que `Phoonnx/vits-de_de-thorsten-medium-espeak-v2` reemplaza a este modelo; para nuevos despliegues conviene evaluar la versión v2.
- Dependencia de espeak-ng: sin espeak-ng instalado, la fonemización se realiza con espyak, cuyos fonemas difieren parcialmente y pueden provocar pronunciaciones incorrectas de algunas palabras.
- Entrada restringida a fonemas IPA: no acepta texto crudo directamente; requiere la cadena de normalización de `scriptconv`, lo que añade dependencias y puntos de fallo.
- Idioma único: solo alemán (de-DE); no hay soporte multilingüe documentado.
- Calidad "medium": al ser una voz de tamaño medio, la naturalidad y prosodia son inferiores a las de modelos TTS neuronales de mayor tamaño; no se aportan métricas objetivas.
- Riesgo de alucinación en el sentido TTS: pueden aparecer artefactos, pronunciaciones erróneas o entonación incorrecta en textos con abreviaturas, números o nombres propios no normalizados correctamente.
- Sesgos: no se documentan sesgos específicos; al derivar de un corpus de voz concreto (thorsten), la voz refleja las características del hablante original.
- Licencia MIT declarada por el upstream en la model card de `rhasspy/piper-voices`; conviene verificar los términos del corpus de origen antes de uso comercial a gran escala.
- Sin datos publicados de benchmarks, latencia ni throughput: la idoneidad para producción debe validarse empíricamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-de_de-thorsten-medium
- Version v2 que sustituye a este repositorio: https://huggingface.co/Phoonnx/vits-de_de-thorsten-medium-espeak-v2
- Upstream Piper voices (de_DE/thorsten/medium): https://huggingface.co/rhasspy/piper-voices/tree/main/de/de_DE/thorsten/medium
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
