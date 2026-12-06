# Phoonnx/vits-en_gb-jenny_dioco-medium-espeak

## Resumen

vits-en_gb-jenny_dioco-medium-espeak es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por Rhasspy dentro del proyecto Piper y empaquetado por Phoonnx para su libreria ONNX de TTS. El modelo toma fonemas en alfabeto IPA generados por espeak-ng como entrada y produce audio en ingles britanico (en-GB) con la voz denominada "jenny_dioco" en calidad media. Resuelve el problema de la sintesis de voz local, ligera y sin dependencia de servicios en la nube, orientada a asistentes y sistemas embebidos.

El modelo es relevante en el ecosistema de voz open source porque se integra directamente con OVOS (Open Voice OS) mediante el plugin `ovos-tts-plugin-phoonnx`, y porque su formato ONNX permite ejecucion eficiente en CPU. Su tamano de repositorio es de aproximadamente 0,1 GB, lo que lo hace adecuado para despliegues con recursos limitados.

Es importante senalar que este repositorio ha sido reemplazado por una version retrainada sobre los modelos base de Piper 1.5 (`Phoonnx/vits-en_gb-jenny_dioco-medium-espeak-v2`), por lo que se considera una version heredada. La licencia es MIT y el modelo solo soporta el idioma ingles britanico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en ONNX) |
| Idiomas soportados | en-GB (ingles britanico) |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura VITS, un sistema de sintesis de voz end-to-end que combina un encoder de texto, un prior variacional, un decoder basado en flujos normalizadores y un discriminador adversarial durante el entrenamiento. VITS genera audio de forma directa a partir de la representacion fonetica, sin necesidad de un vocoder separado en tiempo de inferencia. En este caso concreto, la entrada no es texto crudo sino fonemas en alfabeto IPA producidos por espeak-ng (o por el port espyak), lo que exige un front-end de fonemizacion antes de la sintesis.

El modelo original fue entrenado por Rhasspy como parte de Piper, y esta version ha sido empaquetada por Phoonnx para su libreria ONNX. Segun la model card, el autor original reentro la voz sobre los modelos base de Piper 1.5, dando lugar a la version v2 que sustituye a este repositorio. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, ya que estos datos no figuran en la informacion proporcionada.

## Capacidades

- Sintesis de voz a partir de texto en ingles britanico, con entrada intermedia de fonemas IPA generados por espeak-ng.
- Generacion de audio en formato WAV mediante la API de phoonnx (`synthesize_wav`).
- Integracion con OVOS a traves del plugin `ovos-tts-plugin-phoonnx`, configurable en `mycroft.conf`.
- Ejecucion en navegador mediante phoonnx.js, con entrada espeak o unicode.
- Funcionamiento local y offline, sin llamadas a servicios externos.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No dispone de vision, audio de entrada ni modo thinking.
- Capacidad multilingue limitada exclusivamente al ingles britanico.

## Casos de uso

- Asistentes de voz locales en OVOS: el modelo se integra como modulo TTS mediante `ovos-tts-plugin-phoonnx`, permitiendo respuestas habladas en ingles britanico sin conexion a internet y con baja latencia en CPU.
- Lectura de notificaciones y alertas en sistemas embebidos: su tamano reducido (0,1 GB) y formato ONNX permiten desplegarlo en dispositivos con recursos limitados para anunciar eventos del sistema.
- Sintesis en aplicaciones de escritorio en Python: mediante la libreria phoonnx, un desarrollador puede generar archivos WAV a partir de texto en en-GB dentro de un pipeline de audio, por ejemplo para narrar resultados o estados de una aplicacion.
- Prototipado de interfaces conversacionales: util para probar flujos de dialogo con voz sintetica antes de invertir en voces de mayor calidad o en servicios comerciales.
- Demos web de TTS en el navegador: a traves de phoonnx.js y la demo en tigregotico.pt/demo, se puede ofrecer sintesis de voz en el cliente sin backend.
- Accesibilidad en aplicaciones de habla inglesa: lectura en voz alta de contenido textual para usuarios con discapacidad visual, con la ventaja de funcionar de forma local y privada.
- Generacion de audiolibros o contenido narrado de bajo coste: para material en ingles britanico donde la calidad media sea suficiente y se priorice el coste cero en licencias (MIT).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo ONNX de unos 0,1 GB, es probable que quepa en memoria de CPU sin GPU dedicada, aunque no se confirman cifras oficiales.
- GPU recomendadas: no disponible; el modelo esta disenado para ejecucion en CPU mediante ONNX Runtime.
- Compatibilidad con GPU de consumo: no confirmada en la informacion proporcionada.
- Opciones de despliegue: phoonnx (Python), OVOS mediante `ovos-tts-plugin-phoonnx`, phoonnx.js en navegador.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| vits-en_gb-jenny_dioco-medium-espeak (este) | VITS | en-GB | no aplica | MIT | ONNX | Version heredada, sustituida por v2 |
| vits-en_gb-jenny_dioco-medium-espeak-v2 | VITS | en-GB | no aplica | MIT | ONNX | Reentrenada sobre Piper 1.5, reemplaza a este modelo |
| Otras voces Piper (rhasspy/piper-voices) | VITS | multiidioma | no aplica | MIT | ONNX | Coleccion upstream de voces Piper |

No se dispone de datos de rendimiento comparativo (MOS, latencia) en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo heredado: segun la model card, este repositorio queda reemplazado por `Phoonnx/vits-en_gb-jenny_dioco-medium-espeak-v2`; se recomienda usar la version v2 para nuevos despliegues.
- Solo soporta ingles britanico (en-GB); no es multilingue.
- Requiere espeak-ng instalado para la fonemizacion; si se usa el port espyak, algunos fonemas difieren y el modelo puede pronunciar mal ciertas palabras.
- La calidad es "medium", por lo que no es adecuada para produccion de audio de alta fidelidad.
- Riesgo de pronunciacion incorrecta en palabras fuera del dominio de entrenamiento, siglas o neologismos, debido a la dependencia del fonemizador.
- No es un modelo de lenguaje: no genera texto, no razona ni soporta herramientas.
- Licencia MIT permite uso comercial, pero conviene verificar la cadena de atribucion upstream (rhasspy/piper-voices) antes de redistribuir.
- No se dispone de informacion sobre sesgos de voz, datos de entrenamiento ni evaluaciones de calidad subjetiva.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/vits-en_gb-jenny_dioco-medium-espeak
- Version v2 (reemplazo): https://huggingface.co/Phoonnx/vits-en_gb-jenny_dioco-medium-espeak-v2
- Upstream Piper voices: https://huggingface.co/rhasspy/piper-voices/tree/main/en/en_GB/jenny_dioco/medium
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Repositorio phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
