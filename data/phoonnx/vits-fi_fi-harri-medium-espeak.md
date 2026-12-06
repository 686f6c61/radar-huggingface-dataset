# Phoonnx/vits-fi_fi-harri-medium-espeak

## Resumen

vits-fi_fi-harri-medium-espeak es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura VITS, empaquetado por Phoonnx para su libreria ONNX de TTS. El modelo original procede del proyecto Rhasspy, concretamente de la voz `fi/fi_FI/harri/medium` de piper-voices, y sintetiza habla en finlandes (fi-FI) a partir de fonemas generados con espeak-ng en alfabeto IPA.

El modelo resuelve el problema de la sintesis de voz offline en finlandes dentro del ecosistema Phoonnx y OVOS: es un unico artefacto ONNX de aproximadamente 0,1 GB que se ejecuta localmente sin dependencia de servicios en la nube. Su pipeline es text-to-speech y su licencia es MIT, lo que facilita su integracion en productos comerciales.

Es relevante ahora por su caracter ligero y su integracion directa con el plugin `ovos-tts-plugin-phoonnx` para asistentes de voz. Conviene senalar que el autor indica que este repositorio ha sido reemplazado por la version v2 (`Phoonnx/vits-fi_fi-harri-medium-espeak-v2`), reentrenada sobre los modelos base de Piper 1.5, por lo que para nuevos desarrollos deberia evaluarse esa variante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (text-to-speech end-to-end) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS; entrada de texto por frase) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en formato ONNX) |
| Idiomas soportados | finlandes (fi-FI) |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak en alfabeto IPA |
| Tamano del repositorio | 0,1 GB |
| Libreria | phoonnx |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura VITS, un sistema de sintesis de voz end-to-end que combina un encoder de texto, un prior variacional, un decoder generativo y un discriminador adversarial en entrenamiento, y que produce audio de forma directa sin pipeline de vocoder separado. La voz original fue entrenada por Rhasspy dentro del proyecto piper-voices; el autor del empaquetado no aporta detalles sobre el numero de tokens de audio, la composicion del corpus ni si hubo ajuste fino adicional.

La innovacion principal de este empaquetado es la conversion a ONNX y su integracion en Phoonnx, que gestiona la normalizacion de texto mediante la libreria scriptconv y la fonemizacion con `EspeakPhonemizer` (extension `scriptconv[espeak]`). La entrada debe generarse con espeak-ng; el autor advierte que la alternativa espyak produce algunos fonemas distintos y puede pronunciar mal ciertas palabras. No se dispone de informacion sobre el uso de RLHF, DPO ni sobre detalles del dataset de entrenamiento.

## Capacidades

- Sintesis de voz en finlandes (fi-FI) a partir de texto escrito.
- Generacion de audio WAV mediante la API `synthesize_wav` de Phoonnx.
- Fonemizacion con espeak-ng en alfabeto IPA como front-end de texto.
- Normalizacion y conversion de texto mediante scriptconv.
- Integracion como plugin TTS en OVOS (`ovos-tts-plugin-phoonnx`).
- Ejecucion en navegador mediante phoonnx.js con entrada espeak o unicode.
- No soporta tool calling, agentes, vision, audio de entrada ni razonamiento multi-paso: es exclusivamente un modelo de sintesis de voz.

## Casos de uso

- Asistentes de voz locales en OVOS: el modelo se selecciona en `mycroft.conf` con el plugin `ovos-tts-plugin-phoonnx` y la voz `piper/fi_FI-harri-medium`, permitiendo respuestas habladas en finlandes sin conexion a internet.
- Lectura de notificaciones y avisos en finlandes: al ser un artefacto ONNX de 0,1 GB, puede desplegarse en dispositivos de bajos recursos para convertir mensajes de texto en audio.
- Accesibilidad para personas con discapacidad visual: sintesis de contenido textual en finlandes dentro de aplicaciones de escritorio o moviles que ejecuten ONNX Runtime.
- Generacion de audiolibros o contenido narrado: el modelo sintetiza frases de forma secuencial, adecuado para narracion por lotes de documentos largos.
- Pruebas de integracion continua de pipelines TTS: su tamano reducido permite incluirlo en tests automatizados que verifiquen la generacion de audio en cada build.
- Demos web de sintesis de voz: phoonnx.js ejecuta la voz en el navegador con la demo publica en tigregotico.pt/demo, util para prototipos interactivos sin backend.
- Sistemas de megafonia o anuncios en entornos finlandeses: sintesis local de avisos predefinidos con latencia baja al no requerir llamadas a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,1 GB, por lo que el modelo cabe holgadamente en memoria de GPU consumer.
- GPU recomendadas: no se especifican; al ser un modelo VITS de tamano reducido, cualquier GPU con soporte ONNX Runtime es suficiente, incluidas RTX 3060, RTX 4090 o incluso aceleracion por CPU.
- Cabe en GPU consumer: si, practicamente en cualquier GPU consumer moderna e incluso en CPU.
- Opciones de despliegue: ONNX Runtime a traves de Phoonnx (Python), phoonnx.js en navegador y el plugin `ovos-tts-plugin-phoonnx` para OVOS. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos TTS VITS.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Tamano | Licencia | Estado |
|---|---|---|---|---|---|
| vits-fi_fi-harri-medium-espeak (este) | VITS | fi-FI | 0,1 GB | MIT | Reemplazado por v2 |
| vits-fi_fi-harri-medium-espeak-v2 | VITS | fi-FI | no disponible | MIT (heredada) | Version vigente |
| Voz original rhasspy/piper-voices fi/fi_FI/harri/medium | VITS | fi-FI | no disponible | MIT | Upstream |

La comparativa con modelos de otras familias o tamanos no esta disponible en la informacion proporcionada; la unica referencia directa es la version v2 del mismo autor, que sustituye a este repositorio.

## Limitaciones y advertencias

- Repositorio obsoleto: el autor indica explicitamente que la version v2 lo reemplaza; para nuevos desarrollos debe usarse `Phoonnx/vits-fi_fi-harri-medium-espeak-v2`.
- Dependencia de espeak-ng: sin esta herramienta instalada, la fonemizacion no funciona correctamente; la alternativa espyak puede producir pronunciaciones erroneas en algunas palabras.
- Cobertura limitada a un unico idioma (finlandes, fi-FI); no soporta otros idiomas.
- Riesgo de alucinacion en sentido estricto no aplica a TTS, pero puede haber errores de pronunciacion ante texto no normalizado, abreviaturas o simbolos.
- No se dispone de informacion sobre sesgos del corpus de entrenamiento ni sobre la calidad de la voz en dominios especializados.
- Licencia MIT declarada por el upstream en la model card de rhasspy/piper-voices; conviene verificar los terminos del proyecto original antes de un uso comercial a gran escala.
- No hay datos publicados de benchmarks, latencia ni throughput que permitan validar su rendimiento en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-fi_fi-harri-medium-espeak
- Version v2 que reemplaza a este modelo: https://huggingface.co/Phoonnx/vits-fi_fi-harri-medium-espeak-v2
- Upstream en piper-voices: https://huggingface.co/rhasspy/piper-voices/tree/main/fi/fi_FI/harri/medium
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Repositorio phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
