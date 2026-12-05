# Phoonnx/vits-hf_community_SadeghK_persian-text-to-speech_epoch_6363-step_2694608-ganji-adabi

## Resumen

Este repositorio contiene un modelo de sintesis de voz (text-to-speech) de arquitectura VITS, empaquetado en formato ONNX para su uso con la libreria phoonnx. El modelo original fue entrenado por SadeghK dentro de su proyecto persian-text-to-speech, concretamente la variante de voz ganji-adabi, y Phoonnx lo ha reempaquetado para integrarlo en su ecosistema de voces TTS ejecutables en Python y en OVOS. El resultado es un modelo de sintesis en persa (fa-IR) listo para produccion local, sin dependencia de servicios en la nube.

La relevancia de este modelo es practica: cubre una lengua con poca cobertura en el ecosistema TTS open source (persa) y lo hace con una licencia permisiva (Apache 2.0), un tamano de repositorio de solo 0,1 GB y una integracion directa con espeak-ng como front-end fonemico. Esto lo hace adecuado para asistentes de voz embebidos, sistemas de lectura de pantalla o automatizaciones de voz en entornos OVOS/Mycroft.

No se dispone de informacion sobre el numero de parametros, la longitud de contexto (concepto que no aplica estrictamente a TTS) ni los datos de entrenamiento en la informacion proporcionada. La ficha se completa con los datos disponibles y marca explicitamente los no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference with adversarial learning for end-to-end text-to-speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, entrada por frase) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | persa (fa-IR) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |
| Tamano del repositorio | 0,1 GB |
| Entrada de texto | fonemas espeak-ng en alfabeto IPA |
| Libreria de ejecucion | phoonnx (Python y OVOS) |
| Voz | piper_community/SadeghK/ganji-adabi |

## Arquitectura y entrenamiento

VITS es una arquitectura end-to-end de sintesis de voz que combina un encoder de texto, un predictor de duracion, un prior variacional y un decoder generativo entrenado con aprendizaje adversarial (GAN) junto con una perdida de reconstruccion espectral. Este diseno permite generar audio de forma directa a partir de fonemas sin necesidad de un vocoder separado, lo que reduce la latencia y simplifica el despliegue.

El modelo original fue entrenado por SadeghK como parte de su proyecto persian-text-to-speech, en la variante de voz ganji-adabi. El empaquetado de Phoonnx convierte los pesos a ONNX para su ejecucion con phoonnx y define el front-end de texto mediante scriptconv, que normaliza el texto y lo convierte a fonemas espeak-ng en alfabeto IPA. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO (habitualmente no aplicables a TTS de este tipo). No se han documentado innovaciones tecnicas adicionales mas alla de las propias de VITS.

## Capacidades

- Sintesis de voz en persa (fa-IR) a partir de texto plano.
- Generacion de audio WAV mediante la API de phoonnx (`voice.synthesize_wav`).
- Integracion con OVOS a traves del plugin `ovos-tts-plugin-phoonnx`.
- Front-end fonemico basado en espeak-ng (con alternativa espyak via extra `phoonnx[espeak]`).
- Ejecucion local en Python y en navegador mediante phoonnx.js (con entrada espeak o unicode).
- No soporta tool calling, agentes, vision, audio de entrada ni razonamiento multi-paso (es un modelo TTS puro).
- Capacidad multilingue limitada al persa; no se documentan otras lenguas.

## Casos de uso

- Asistentes de voz embebidos en OVOS/Mycroft: el modelo se selecciona como voz en `mycroft.conf` y sintetiza respuestas del asistente en persa de forma local, sin enviar texto a servicios externos.
- Lectura de pantalla y accesibilidad: integracion en aplicaciones de escritorio o moviles que necesiten convertir texto persa en audio para usuarios con discapacidad visual, gracias al reducido tamano (0,1 GB) y a la ejecucion ONNX.
- Automatizacion de locuciones y avisos: generacion de mensajes de voz para sistemas de megafonia, domotica o notificaciones telefonicas en persa, con sintesis por frase y baja latencia.
- Prototipado de productos de voz para el mercado irani: equipos que necesiten validar una experiencia conversacional en persa sin contratar un servicio TTS comercial, usando una licencia Apache 2.0.
- Investigacion en TTS de bajos recursos: el modelo sirve como linea base reproducible para comparar tecnicas de sintesis en persa, al estar empaquetado en ONNX y disponible publicamente.
- Generacion de audiolibros o contenido educativo en persa: sintesis por lotes de textos largos divididos en frases, con salida WAV almacenable y procesable posteriormente.
- Integracion en navegador: mediante phoonnx.js se puede ofrecer sintesis en persa en una aplicacion web sin backend, usando la demo publica como referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; por el tamano del repositorio (0,1 GB) es previsible que quepa en GPU de gama baja, pero no se confirma en la documentacion.
- GPU recomendadas: no disponibles; al ejecutarse en ONNX puede correr en CPU, y presumiblemente en GPUs consumer, aunque no se especifica.
- Cabe en GPU consumer: no confirmado, pero el tamano del modelo sugiere que si; verificar en el entorno objetivo.
- Opciones de despliegue: phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS, y phoonnx.js para navegador. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a TTS VITS).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Formato | Licencia | Tamano repo | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo (Phoonnx / SadeghK ganji-adabi) | VITS | Persa (fa-IR) | ONNX | Apache 2.0 | 0,1 GB | Hugging Face |
| Otras voces de la coleccion VITS de Phoonnx | VITS | Multiples | ONNX | Segun cada modelo | Variable | Hugging Face |
| Modelos TTS persa comerciales | no disponible | Persa | no disponible | Propietaria | no disponible | Servicios en la nube |

No se dispone de datos de rendimiento comparativo (MOS, WER, latencia) entre este modelo y alternativas, por lo que la comparativa se limita a parametros estructurales y disponibilidad.

## Limitaciones y advertencias

- Solo soporta persa (fa-IR); no se documentan otras lenguas.
- La calidad depende del front-end espeak-ng: con espyak algunos fonemas difieren y el modelo puede pronunciar mal ciertas palabras.
- Requiere instalar espeak-ng en el sistema o el extra `phoonnx[espeak]`; sin ello el modelo no funciona correctamente.
- No se dispone de informacion sobre sesgos, alucinacion (en TTS se traduce en prosodia o pronunciacion incorrecta) ni evaluaciones de calidad subjetiva (MOS).
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la cadena de atribucion al modelo original de SadeghK.
- Modelo con pocas descargas (113) y sin likes, lo que sugiere poca validacion por parte de la comunidad; probar en produccion antes de adoptarlo.
- No apto para tareas de razonamiento, codigo, vision ni agentes; es exclusivamente un modelo de sintesis de voz.
- El repositorio se actualizo por ultima vez en noviembre de 2026 segun los metadatos; verificar compatibilidad con versiones recientes de phoonnx.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-hf_community_SadeghK_persian-text-to-speech_epoch_6363-step_2694608-ganji-adabi
- Modelo original: https://huggingface.co/SadeghK/persian-text-to-speech/tree/main/farsi/ganji-adabi
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Repositorio phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
