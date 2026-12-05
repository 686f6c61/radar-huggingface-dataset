# Phoonnx/vits-hf_community_drewThomasson_piper_tts_finetune_death_from_puss_and_boots

## Resumen

Este repositorio contiene un modelo de sintesis de voz (text-to-speech) basado en la arquitectura VITS, empaquetado por Phoonnx para su uso con su libreria de inferencia ONNX. El modelo original fue entrenado por drewThomasson como un fine-tuning de Piper TTS, concretamente la variante `en_US-death-high`, y Phoonnx lo ha reempaquetado para integrarlo en su ecosistema de voces, que incluye soporte para Python, OVOS y navegador mediante phoonnx.js.

El modelo resuelve la conversion de texto a voz en ingles estadounidense (`en-US`) a partir de fonemas generados por espeak-ng en alfabeto IPA. No es un modelo de lenguaje general ni un sistema de razonamiento: es un sintetizador neuronal de voz de proposito especifico, orientado a aplicaciones de asistencia por voz, lectura de texto y agentes conversacionales dentro del ecosistema OVOS/Mycroft.

La relevancia de esta ficha es limitada en terminos de investigacion, ya que se trata de un reempaquetado de un fine-tuning sobre Piper TTS con un unico locutor y un dominio tematico muy concreto (el nombre del modelo hace referencia a un personaje cultural). Su valor practico esta en demostrar el flujo de integracion de voces VITS en phoonnx y en servir como ejemplo de pipeline TTS ligero basado en ONNX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference with adversarial learning for end-to-end text-to-speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto de LLM) |
| Tipos de cuantizacion | no disponible (pesos ONNX; el modelo upstream se distribuye como ONNX) |
| Idiomas soportados | ingles estadounidense (`en-US`) |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak en alfabeto IPA |
| Autor upstream | drewThomasson |
| Empaquetador | Phoonnx |
| Tamano del repositorio | 0,1 GB |
| Libreria | phoonnx |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

VITS es una arquitectura de sintesis de voz end-to-end que combina un encoder de texto, un prior variacional, un decoder basado en normalizing flows y un discriminador adversarial entrenado con perdidas de dominio temporal y espectral. El modelo genera audio directamente a partir de fonemas, sin necesidad de un vocoder separado en tiempo de inferencia, lo que lo hace adecuado para despliegue ligero.

En cuanto al entrenamiento, la informacion disponible no detalla el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO (no aplicables a TTS). Se sabe que es un fine-tuning de Piper TTS sobre la variante `en_US-death-high`, y que la entrada de texto se procesa mediante espeak-ng (o el port espyak) para obtener fonemas IPA. No se dispone de informacion sobre la innovacion tecnica adicional mas alla de la propia arquitectura VITS y el empaquetado ONNX para inferencia.

## Capacidades

- Sintesis de voz en ingles estadounidense (`en-US`) a partir de texto plano.
- Conversion texto-a-fonemas mediante espeak-ng (o espyak) y posterior sintesis con VITS.
- Generacion de audio en formato WAV mediante la API `synthesize_wav` de phoonnx.
- Integracion con OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Ejecucion en navegador mediante phoonnx.js (con entrada espeak o unicode).
- Voz de un unico locutor (el modelo upstream `en_US-death-high`).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un LLM).
- No soporta vision, audio de entrada ni modo thinking.

## Casos de uso

- Asistencia por voz en OVOS/Mycroft: el modelo se integra como plugin TTS en `mycroft.conf` y permite que un asistente domestico lea respuestas en ingles con una voz concreta, aprovechando la inferencia ONNX ligera.
- Lectura de texto en aplicaciones Python: mediante `TTSModelManager` y `voice.synthesize_wav`, se puede convertir texto a WAV en scripts de accesibilidad o generacion de audiolibros.
- Demos web de TTS en navegador: a traves de phoonnx.js y el demo en tigregotico.pt/demo, se puede probar la voz sin backend, usando espeak o entrada unicode.
- Prototipado de pipelines TTS: sirve como voz de referencia para validar la integracion de phoonnx y scriptconv antes de sustituir por otras voces de la coleccion VITS.
- Generacion de avisos y notificaciones habladas: para sistemas que necesiten emitir mensajes cortos en ingles con baja latencia y sin dependencia de servicios en la nube.
- Investigacion sobre fine-tuning de Piper TTS: el modelo upstream y su reempaquetado sirven como ejemplo reproducible de como adaptar una voz Piper y publicarla en formato ONNX para phoonnx.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo VITS en ONNX de 0,1 GB de repositorio, se espera que quepa en CPU y en GPU de gama baja, pero no se confirma en la informacion.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; por el tamano del repositorio (0,1 GB) es plausible que funcione en CPU, pero no se aporta dato oficial.
- Opciones de despliegue: phoonnx (Python), OVOS mediante `ovos-tts-plugin-phoonnx`, phoonnx.js en navegador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Formato | Licencia | Contexto / notas |
|---|---|---|---|---|---|
| Este modelo (vits-hf_community_drewThomasson_piper_tts_finetune_death_from_puss_and_boots) | VITS | en-US | ONNX | MIT | Voz unica, entrada espeak IPA, empaquetado phoonnx |
| Otras voces de la coleccion VITS de Phoonnx | VITS | variable | ONNX | variable | Mismo pipeline phoonnx, distinto locutor/idioma |
| Piper TTS upstream (`en_US-death-high_onnx`) | VITS | en-US | ONNX | MIT | Modelo original de drewThomasson antes del reempaquetado |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de un unico locutor y un unico idioma (`en-US`); no es multilingue.
- La entrada debe ser texto en ingles y se procesa via espeak-ng; si se usa espyak, algunos fonemas difieren y la voz puede pronunciar mal ciertas palabras.
- Requiere instalar espeak-ng o el extra `phoonnx[espeak]`; sin ello el modelo no funciona correctamente.
- Riesgo de pronunciacion incorrecta en palabras fuera de dominio, nombres propios y terminos tecnicos, al depender de la fonemizacion de espeak.
- No es un modelo de lenguaje: no razona, no sigue instrucciones complejas ni soporta tool calling.
- Licencia MIT declarada por el upstream; conviene verificar la procedencia de los datos de entrenamiento originales antes de uso comercial a gran escala.
- El nombre del modelo hace referencia a un personaje cultural; puede no ser apropiado para todos los contextos de produccion.
- No se dispone de informacion sobre sesgos, calidad subjetiva (MOS) ni evaluaciones de inteligibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-hf_community_drewThomasson_piper_tts_finetune_death_from_puss_and_boots
- Modelo upstream (drewThomasson): https://huggingface.co/drewThomasson/piper_tts_finetune_death_from_puss_and_boots/tree/main/en_US-death-high_onnx
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Repositorio phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
