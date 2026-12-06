# Phoonnx/vits-lb_lu-androgynous

## Resumen

vits-lb_lu-androgynous es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura VITS, empaquetado por Phoonnx en formato ONNX para su uso con la libreria phoonnx. El modelo original fue entrenado por mbarnig a partir del corpus Rhasspy Piper TTS, concretamente la variante androgynous de tamano medium para luxemburgues (lb-LU). Su proposito es convertir texto en luxemburgues a audio inteligible, con una voz de timbre androgino.

El modelo no es un LLM ni un modelo de lenguaje: es un sistema TTS de proposito especifico, con un unico idioma soportado (luxemburgues) y una unica voz. Su relevancia radica en que cubre una lengua minoritaria con pocos recursos TTS disponibles, y en que su empaquetado ONNX permite ejecucion ligera en CPU y en entornos embebidos o de asistente de voz (OVOS).

El repositorio ocupa aproximadamente 0,1 GB, lo que indica un modelo compacto orientado a inferencia en tiempo real en hardware modesto. La entrada de texto se realiza mediante fonemas espeak-ng en alfabeto IPA, no directamente en texto plano, lo que condiciona el pipeline de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (text-to-speech end-to-end) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica a TTS) |
| Tipos de cuantizacion | no disponible (pesos ONNX; el repo no detalla variantes) |
| Idiomas soportados | luxemburgues (lb-LU) |
| Licencia | cc-by-4.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

VITS es una arquitectura de sintesis de voz end-to-end que combina un encoder de texto, un prior variacional, un decoder generativo basado en flujos normalizadores y un discriminador adversarial durante el entrenamiento. Permite generar audio de forma directa desde fonemas sin un vocoder externo separado, lo que reduce la latencia y simplifica el despliegue. En este caso el modelo se distribuye ya exportado a ONNX para su ejecucion con phoonnx.

El modelo procede del repositorio mbarnig/lb_rhasspy_piper_tts, en la ruta lb/lb_LU/androgynous/medium, vinculado al ecosistema Rhasspy Piper. No se dispone en la informacion proporcionada de datos sobre el numero de horas de audio de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o ajuste fino adicional. La unica innovacion tecnica documentada es el empaquetado para phoonnx y la integracion con el fonemizador espeak-ng a traves de la libreria scriptconv.

## Capacidades

- Sintesis de voz a partir de texto en luxemburgues (lb-LU), con salida en formato WAV.
- Conversion de texto a fonemas IPA mediante espeak-ng (o el port espyak incluido en el extra `phoonnx[espeak]`).
- Voz unica de timbre androgino; no ofrece seleccion de hablante ni control de estilo.
- Ejecucion en Python mediante `TTSModelManager` y la API de phoonnx.
- Integracion como plugin de OVOS (`ovos-tts-plugin-phoonnx`) para asistentes de voz.
- Ejecucion en navegador mediante phoonnx.js con entrada espeak o unicode.
- No soporta tool calling, agentes, vision, audio de entrada ni razonamiento multi-paso: es exclusivamente un modelo TTS.

## Casos de uso

- Asistentes de voz en luxemburgues: integrado como plugin de OVOS, el modelo permite que un asistente domestico responda en lb-LU con una voz androgina, aprovechando la inferencia ligera en CPU.
- Lectura de contenido web o documentos: conversion de articulos, noticias o avisos a audio en luxemburgues para accesibilidad o consumo pasivo, dado el bajo coste computacional del modelo.
- Sistemas de anuncios publicos o transporte: generacion de mensajes hablados en luxemburgues para paneles informativos, con sintesis rapida y determinista.
- Prototipado de aplicaciones de aprendizaje de idiomas: produccion de audio de referencia en luxemburgues para ejercicios de pronunciacion y comprension auditiva.
- Investigacion en lenguas minoritarias: uso como linea base TTS para lb-LU en estudios de sintesis de voz con pocos recursos, comparando con otros sistemas Piper.
- Demos web interactivas: despliegue en el navegador mediante phoonnx.js, permitiendo probar la voz sin backend, util para validacion con hablantes nativos.
- Automatizacion de locuciones para contenidos multimedia: generacion de narraciones en luxemburgues para videos o podcasts de forma programatica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; por el tamano del repo (0,1 GB) el modelo es muy compacto y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. Cualquier GPU moderna (RTX 3060 o superior, A100, H100) aceleraria la inferencia pero no es necesaria.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer e incluso en hardware embebido (Raspberry Pi y similares, segun el ecosistema Rhasspy Piper).
- Opciones de despliegue: phoonnx (Python), OVOS mediante `ovos-tts-plugin-phoonnx`, phoonnx.js en navegador. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vits-lb_lu-androgynous (este) | VITS / ONNX | lb-LU | ~0,1 GB | cc-by-4.0 | Hugging Face, phoonnx |
| Otros modelos Piper de mbarnig (lb_rhasspy_piper_tts) | VITS | lb-LU y otras | variable | cc-by-4.0 (upstream) | Hugging Face |
| Modelos VITS de la coleccion Phoonnx | VITS / ONNX | multiples | variable | segun modelo | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de un solo idioma (luxemburgues) y una sola voz; no es multilingue ni permite cambio de hablante.
- La entrada debe ser texto en lb-LU; el front-end convierte a fonemas espeak-ng, y el uso del port espyak puede producir pronunciaciones incorrectas en algunas palabras, segun advierte la propia model card.
- Requiere espeak-ng instalado en el sistema (o el extra `phoonnx[espeak]`) para el fonemizado correcto.
- Riesgo de alucinacion no aplica en el sentido de LLM, pero si puede generar prosodia o pronunciacion incorrecta en palabras fuera del dominio de entrenamiento.
- No se documentan sesgos especificos, aunque al ser una voz sintetica de un corpus limitado puede no representar la variacion real del luxemburgues hablado.
- Licencia cc-by-4.0: permite uso comercial con atribucion; es necesario citar al autor original (mbarnig) y respetar los terminos de la licencia.
- No apto para tareas de generacion de texto, razonamiento, codigo o vision; su uso esta restringido a sintesis de voz.
- No se dispone de informacion sobre el dataset de entrenamiento ni sobre evaluaciones de calidad (MOS u otras), lo que limita la evaluacion objetiva antes de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-lb_lu-androgynous
- Modelo upstream: https://huggingface.co/mbarnig/lb_rhasspy_piper_tts/tree/main/lb/lb_LU/androgynous/medium
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
