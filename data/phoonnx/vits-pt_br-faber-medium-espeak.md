# Phoonnx/vits-pt_br-faber-medium-espeak

## Resumen

vits-pt_br-faber-medium-espeak es un modelo de sintesis de voz (text-to-speech) de la familia VITS, empaquetado por Phoonnx para su biblioteca ONNX de TTS. El modelo original procede de Rhasspy, concretamente de la voz `pt_BR/faber/medium` del repositorio Piper Voices, y ha sido reempaquetado para su uso con la libreria phoonnx, que permite ejecutar la inferencia en Python y en el ecosistema OVOS (Open Voice OS).

El modelo convierte texto en portugues de Brasil a audio, tomando como entrada fonemas espeak en alfabeto IPA. Se distribuye en formato ONNX, lo que facilita su despliegue en entornos de produccion sin necesidad de frameworks de deep learning completos. El tamano del repositorio es de aproximadamente 0,1 GB, lo que lo situa en la categoria de modelos ligeros aptos para ejecucion en CPU.

Es relevante para desarrolladores que necesitan un motor TTS local, sin dependencias de servicios en la nube, para aplicaciones de asistencia por voz, lectores de pantalla o interfaces conversacionales en portugues brasileno. Cabe senalar que el autor indica que este repositorio ha sido sustituido por una version retrenada (`Phoonnx/vits-pt_br-faber-medium-espeak-v2`), por lo que se recomienda evaluar esa variante para nuevos proyectos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no procesa contexto de texto largo) |
| Tipos de cuantizacion | no disponible (pesos ONNX; el autor no detalla variantes cuantizadas) |
| Idiomas soportados | portugues de Brasil (pt-BR) |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

VITS es una arquitectura end-to-end de sintesis de voz que combina un encoder de texto, un prior variacional, un decoder basado en flujos normalizadores y un discriminador adversarial entrenado con perdidas de reconstruccion y adversariales. El modelo genera waveforms directamente a partir de fonemas, sin necesidad de un vocoder separado en tiempo de inferencia.

El modelo original fue entrenado por Rhasspy como parte del proyecto Piper, sobre la voz `faber` en su variante `medium` para portugues de Brasil. La model card indica que el autor upstream retreno esta voz sobre los modelos base de Piper 1.5, dando lugar a la version v2 que sustituye a este repositorio. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, ya que la model card no lo detalla. La entrada de texto se procesa mediante el fonemizador `EspeakPhonemizer` de la libreria scriptconv, que convierte el texto normalizado a fonemas IPA de espeak-ng.

## Capacidades

- Sintesis de voz a partir de texto en portugues de Brasil (pt-BR).
- Generacion de audio en formato WAV mediante la API `synthesize_wav` de phoonnx.
- Entrada basada en fonemas espeak en alfabeto IPA, lo que permite un control preciso de la pronunciacion.
- Integracion con el ecosistema OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Ejecucion en navegador a traves de phoonnx.js, con soporte para entrada espeak o unicode.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (es un modelo exclusivamente TTS).
- No dispone de capacidades multimodales mas alla del audio generado (no procesa vision ni audio de entrada).

## Casos de uso

- Asistentes de voz locales en portugues de Brasil: el modelo puede integrarse en OVOS o en aplicaciones Python para generar respuestas habladas sin depender de servicios en la nube, gracias a su formato ONNX y su bajo requisito de recursos.
- Lectores de pantalla y accesibilidad: conversion de texto a voz para aplicaciones de lectura de documentos, noticias o interfaces de usuario en pt-BR, con pronunciacion controlada mediante fonemas IPA.
- Sistemas de anuncios automatizados: generacion de locuciones para transporte publico, aeropuertos o comercios que requieran mensajes en portugues brasileno con bajo coste de inferencia.
- Integracion en pipelines de CI/CD para pruebas de voz: el modelo puede usarse para generar audio sintetico en tests automatizados de sistemas de reconocimiento de voz o de calidad de audio.
- Prototipado rapido de interfaces conversacionales: desarrolladores que necesiten validar un flujo de voz en pt-BR pueden desplegar el modelo en local con phoonnx y espeak-ng en pocos minutos.
- Educacion y aprendizaje de idiomas: generacion de ejemplos de pronunciacion en portugues de Brasil para aplicaciones de ensenanza, con la posibilidad de ajustar la entrada fonetica.
- Kioscos interactivos y domotica: integracion en dispositivos de bajo consumo que requieran respuestas habladas en pt-BR sin conexion a internet.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del repositorio (0,1 GB) y el formato ONNX, es probable que la inferencia pueda ejecutarse en CPU sin GPU dedicada, aunque el autor no proporciona cifras.
- GPU recomendadas: no disponible. Al ser un modelo ligero en ONNX, no requiere GPU de gama alta; podria ejecutarse en GPU consumer como GTX 1060 o superiores, pero no hay datos confirmados.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con al menos 1-2 GB de VRAM, aunque no se dispone de confirmacion oficial.
- Opciones de despliegue: phoonnx (Python), ovos-tts-plugin-phoonnx (OVOS), phoonnx.js (navegador). No se mencionan vLLM, llama.cpp, Ollama ni TGI, ya que no son aplicables a un modelo TTS.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vits-pt_br-faber-medium-espeak | no disponible | no aplica | no disponible | MIT | Hugging Face (Phoonnx) |
| vits-pt_br-faber-medium-espeak-v2 | no disponible | no aplica | no disponible | MIT (presumible) | Hugging Face (Phoonnx) |
| Piper pt_BR-faber-medium (upstream) | no disponible | no aplica | no disponible | MIT | Hugging Face (rhasspy/piper-voices) |

La comparativa se limita a variantes del mismo modelo original, ya que no se dispone de datos de rendimiento de alternativas TTS en la informacion proporcionada. El modelo v2 es la version retrenada sobre Piper 1.5 y sustituye a este repositorio, por lo que es la opcion recomendada frente a la version aqui descrita.

## Limitaciones y advertencias

- Modelo obsoleto: el autor indica explicitamente que este repositorio ha sido sustituido por `Phoonnx/vits-pt_br-faber-medium-espeak-v2`; para nuevos proyectos se recomienda usar la version v2.
- Dependencia de espeak-ng: sin espeak-ng instalado, la fonemizacion puede fallar o producir errores de pronunciacion; la alternativa espyak incluida en phoonnx puede diferir en algunos fonemas y provocar palabras mal pronunciadas.
- Idioma unico: solo soporta portugues de Brasil (pt-BR); no es multilingue.
- Riesgo de alucinacion: como modelo TTS, no genera texto libre, pero puede producir pronunciaciones incorrectas o artefactos de audio ante entradas fuera de dominio o fonemas no vistos.
- Sesgos: no se dispone de informacion sobre sesgos de generacion vocal (por ejemplo, sesgos de genero o acento) en la model card.
- Restricciones de licencia: licencia MIT, lo que permite uso comercial, pero se recomienda verificar la licencia del modelo upstream en rhasspy/piper-voices.
- Sin datos de rendimiento: no hay benchmarks publicados que permitan evaluar la calidad objetiva del audio frente a alternativas.
- Formato ONNX: aunque facilita el despliegue, limita la portabilidad a frameworks que no soporten ONNX.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/vits-pt_br-faber-medium-espeak
- Version retrenada (v2): https://huggingface.co/Phoonnx/vits-pt_br-faber-medium-espeak-v2
- Upstream Piper Voices: https://huggingface.co/rhasspy/piper-voices/tree/main/pt/pt_BR/faber/medium
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Repositorio phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
