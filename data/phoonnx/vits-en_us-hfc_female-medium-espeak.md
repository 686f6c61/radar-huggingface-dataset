# Phoonnx/vits-en_us-hfc_female-medium-espeak

## Resumen

vits-en_us-hfc_female-medium-espeak es un modelo de sintesis de voz (text-to-speech) de arquitectura VITS, empaquetado por Phoonnx para su libreria ONNX de TTS. El modelo original procede de Rhasspy, concretamente de la voz `en_US/hfc_female/medium` del repositorio piper-voices. Phoonnx se limita a reempaquetar los pesos en formato ONNX y a adaptar la interfaz de entrada para que acepte fonemas espeak en alfabeto IPA.

El modelo resuelve el problema de la sintesis de voz local y ligera: convierte texto en ingles estadounidense en audio WAV sin necesidad de GPU ni de servicios en la nube, con un peso de repositorio de aproximadamente 0,1 GB. Es relevante para proyectos de asistentes de voz embebidos, especialmente en el ecosistema OVOS (Open Voice OS), donde se integra mediante el plugin `ovos-tts-plugin-phoonnx`.

Es importante senalar que este repositorio esta reemplazado por una version posterior: el autor indica que la voz original fue reentrenada sobre los modelos base de Piper 1.5 y que la version vigente es `Phoonnx/vits-en_us-hfc_female-medium-espeak-v2`. Esta ficha describe el repositorio original tal y como aparece en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference with adversarial learning for end-to-end TTS) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS; entrada por frase, sin ventana de contexto definida) |
| Tipos de cuantizacion | no disponible (pesos ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | en-US (ingles estadounidense) |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak en alfabeto IPA |
| Tamano del repositorio | 0,1 GB |
| Libreria | phoonnx |

## Arquitectura y entrenamiento

VITS es una arquitectura de sintesis de voz end-to-end que combina un codificador de texto, un prior variacional, un decodificador basado en normalizing flows y un discriminador adversarial para el entrenamiento. El modelo genera directamente la forma de onda a partir de la secuencia de fonemas, sin necesidad de un vocoder externo separado. La voz concreta es de tipo "medium", lo que en la nomenclatura de Piper indica un compromiso entre calidad y velocidad de inferencia.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO (no aplicables habitualmente a modelos TTS). El autor indica que la voz original fue reentrenada sobre los modelos base de Piper 1.5, dando lugar a la version v2 que reemplaza a este repositorio. La unica innovacion documentada en el empaquetado es el uso de `scriptconv` como front-end de texto: normaliza la entrada y la convierte a fonemas espeak mediante `EspeakPhonemizer` del modulo `scriptconv_copyleft.phonemizers.mul`.

## Capacidades

- Sintesis de voz a partir de texto en ingles estadounidense, con salida en fichero WAV.
- Entrada basada en fonemas espeak-ng en alfabeto IPA, lo que permite un control fino de la pronunciacion si se generan los fonemas manualmente.
- Ejecucion local sobre ONNX Runtime, sin dependencia de GPU.
- Integracion con OVOS mediante el plugin `ovos-tts-plugin-phoonnx`, configurable desde `mycroft.conf`.
- Ejecucion en navegador mediante phoonnx.js, con entrada espeak o unicode.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No dispone de modo thinking, vision ni audio de entrada.
- Capacidad multilingue limitada: solo en-US.

## Casos de uso

- Asistentes de voz embebidos en OVOS: el modelo se instala como plugin TTS y se selecciona la voz `piper/en_US-hfc_female-medium` en `mycroft.conf`, permitiendo respuestas habladas locales sin conexion a internet.
- Lectura de notificaciones y alertas en dispositivos de bajo consumo: al ejecutarse sobre ONNX Runtime y ocupar 0,1 GB, cabe en Raspberry Pi y dispositivos similares para sintetizar mensajes cortos.
- Generacion de audiolibros o podcasts automatizados en ingles: la entrada por fonemas IPA permite corregir pronunciaciones problematicas de nombres propios o terminos tecnicos antes de sintetizar.
- Pruebas de regresion de pipelines TTS: al ser un modelo pequeno y determinista en su interfaz, sirve como referencia para validar el front-end de fonemizacion de `scriptconv` en entornos de CI.
- Prototipado de interfaces conversacionales: permite generar rapidamente muestras de voz para validar el diseno de dialogos antes de invertir en un modelo TTS de mayor calidad.
- Síntesis en el navegador con phoonnx.js: para demos web o aplicaciones que necesitan generar voz en el cliente sin enviar texto a un servidor, reduciendo latencia y preservando la privacidad.
- Accesibilidad: conversion de texto a voz para lectores de pantalla o interfaces de accesibilidad en ingles estadounidense.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No se dispone de metricas MOS (mean opinion score), ni de comparativas objetivas de calidad, latencia o throughput para este modelo.

## Requisitos de hardware

- VRAM estimada: no disponible. Al ser un modelo ONNX de aproximadamente 0,1 GB, es probable que la inferencia se ejecute en CPU sin necesidad de GPU, aunque no se documentan cifras oficiales.
- GPU recomendadas: no disponibles; no se requiere GPU segun la documentacion del empaquetado.
- Compatibilidad con GPU de consumo: no documentada. El modelo esta pensado para ejecucion en CPU.
- Opciones de despliegue: libreria `phoonnx` (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS y `phoonnx.js` para navegador. Requiere `espeak-ng` instalado en el sistema (por ejemplo, `apt install espeak-ng`) o la extra `phoonnx[espeak]` que incluye el port espyak.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| vits-en_us-hfc_female-medium-espeak (este) | no disponible | no aplica | en-US | MIT | ONNX | Hugging Face, reemplazado por v2 |
| vits-en_us-hfc_female-medium-espeak-v2 | no disponible | no aplica | en-US | MIT (heredada) | ONNX | Hugging Face |
| Voz original rhasspy/piper-voices en_US/hfc_female/medium | no disponible | no aplica | en-US | MIT | Piper (ONNX) | Hugging Face |

La comparativa se limita a las variantes del mismo modelo porque la informacion proporcionada no incluye otros modelos TTS con datos verificables. No se dispone de datos de rendimiento para comparar objetivamente con alternativas como otros modelos Piper o voces VITS de otros autores.

## Limitaciones y advertencias

- Repositorio obsoleto: el autor indica explicitamente que la version v2 reemplaza a este repositorio; para nuevos proyectos deberia evaluarse la v2.
- Solo soporta ingles estadounidense; no es multilingue.
- Dependencia de espeak-ng: si se usa el port espyak en lugar de espeak-ng, algunos fonemas difieren y el modelo puede pronunciar mal ciertas palabras. La documentacion advierte de este riesgo.
- La calidad de sintesis corresponde a la categoria "medium" de Piper, inferior a la de modelos TTS neuronales de mayor tamano; no se han publicado metricas MOS que la cuantifiquen.
- Riesgo de pronuncacion incorrecta en palabras fuera del vocabulario o con grafias ambiguas, mitigable mediante entrada directa de fonemas IPA.
- No es un modelo de lenguaje: no genera texto, no razona y no soporta herramientas ni agentes.
- Licencia MIT declarada por el upstream en la model card de rhasspy/piper-voices; se recomienda verificar los terminos del repositorio original antes de un uso comercial a gran escala.
- No se documentan sesgos especificos de la voz, pero al ser una voz sintetica de un unico hablante, no representa diversidad de acentos o generos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-en_us-hfc_female-medium-espeak
- Version que reemplaza a este repositorio: https://huggingface.co/Phoonnx/vits-en_us-hfc_female-medium-espeak-v2
- Voz original (Rhasspy piper-voices): https://huggingface.co/rhasspy/piper-voices/tree/main/en/en_US/hfc_female/medium
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- phoonnx.js (navegador): https://github.com/TigreGotico/phoonnx.js
- Demo en vivo: https://tigregotico.pt/demo
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
