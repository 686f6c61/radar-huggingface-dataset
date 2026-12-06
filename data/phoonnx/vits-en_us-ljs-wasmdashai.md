# Phoonnx/vits-en_us-ljs-wasmdashai

## Resumen

vits-en_us-ljs-wasmdashai es un modelo de sintesis de voz (text-to-speech) de la familia VITS, desarrollado por wasmdashai y empaquetado por Phoonnx en formato ONNX para su uso con la libreria phoonnx. El modelo original es wasmdashai/vits-eng-us-ljs, entrenado para ingles estadounidense (en-US), y esta version lo adapta para ejecucion en ONNX Runtime, lo que facilita su despliegue en entornos Python y en el asistente de voz OVOS.

VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) es una arquitectura end-to-end que combina un codificador de texto, un prior variacional, un decodificador acustico y un vocoder en un unico modelo generativo adversarial condicional. Esto permite sintetizar audio de forma directa a partir del texto sin necesidad de pipelines separados de alineamiento y vocoder, reduciendo latencia y complejidad de despliegue.

El modelo es relevante para proyectos que necesitan TTS ligero, local y de codigo abierto con licencia MIT, especialmente en el ecosistema OVOS/Mycroft. Su tamano de repositorio (0,1 GB) y su empaquetado ONNX lo hacen adecuado para entornos con recursos limitados, aunque su alcance se limita al ingles estadounidense y a la entrada por grafemas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (end-to-end TTS con aprendizaje adversarial) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles estadounidense (en-US) |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura VITS, un sistema text-to-speech end-to-end que integra en una sola red un codificador de texto, un prior variacional condicionado por el texto, un decodificador acustico basado en flujos normalizadores y un vocoder generativo. El entrenamiento combina aprendizaje adversarial condicional con una perdida de reconstruccion y una estimacion variacional para alinear texto y audio sin necesidad de alineamientos explicitos.

La model card no proporciona informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El modelo upstream es wasmdashai/vits-eng-us-ljs, y esta version se limita a empaquetar los pesos en ONNX para su uso con phoonnx. El front-end de texto utiliza GraphemePhonemizer de la libreria scriptconv, de modo que la entrada son caracteres del texto, no fonemas.

## Capacidades

- Sintesis de voz a partir de texto en ingles estadounidense (en-US).
- Entrada basada en grafemas: el texto se normaliza y convierte mediante GraphemePhonemizer de scriptconv.
- Generacion de audio en formato WAV mediante la API de phoonnx (synthesize_wav).
- Integracion con el asistente de voz OVOS a traves del plugin ovos-tts-plugin-phoonnx.
- Ejecucion en ONNX Runtime, lo que permite despliegue local sin dependencias de GPU propietarias.
- No soporta tool calling, function calling, agentes, razonamiento multi-step ni vision.
- No dispone de modo thinking ni capacidades multimodales.
- Capacidad multilingue limitada al ingles estadounidense.

## Casos de uso

- Asistente de voz local en OVOS: el modelo se integra mediante ovos-tts-plugin-phoonnx y se selecciona en mycroft.conf, permitiendo sintetizar respuestas del asistente sin conexion a servicios en la nube.
- Lectura de notificaciones y alertas: en aplicaciones de escritorio o domoticas, el modelo puede convertir mensajes cortos en audio en tiempo real gracias a su tamano reducido (0,1 GB) y a la inferencia ONNX.
- Prototipado rapido de interfaces de voz: desarrolladores que necesitan un TTS funcional en Python pueden instalarlo con pip install --pre phoonnx y sintetizar frases de prueba en pocos minutos.
- Accesibilidad en aplicaciones web o de escritorio: conversion de texto a voz para lectores de pantalla o contenido dinamico en ingles estadounidense.
- Generacion de audio para pruebas automatizadas: en pipelines de CI/CD que validan respuestas de voz de un asistente, el modelo puede generar audio de referencia de forma determinista y local.
- Sistemas embebidos y edge computing: al ejecutarse en ONNX Runtime y ocupar poco espacio, puede desplegarse en dispositivos con recursos limitados para avisos hablados en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamano del repositorio es de 0,1 GB, lo que sugiere un modelo ligero que puede ejecutarse en CPU.
- GPU recomendadas: no disponible; al ejecutarse en ONNX Runtime, puede funcionar en CPU y en GPU consumer sin requisitos especificos documentados.
- Cabe en GPU consumer: previsiblemente si, dado el tamano del repositorio, aunque no se documenta oficialmente.
- Opciones de despliegue: phoonnx (Python), ONNX Runtime, plugin ovos-tts-plugin-phoonnx para OVOS.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Licencia | Formato | Contexto | Rendimiento |
|---|---|---|---|---|---|---|
| vits-en_us-ljs-wasmdashai | VITS | en-US | MIT | ONNX | no aplica | no disponible |
| wasmdashai/vits-eng-us-ljs (upstream) | VITS | en-US | MIT | no disponible | no aplica | no disponible |
| Otros modelos VITS de la coleccion Phoonnx | VITS | varios | MIT | ONNX | no aplica | no disponible |

La comparativa se limita al modelo upstream y a otros modelos VITS empaquetados por Phoonnx, ya que no se dispone de datos de rendimiento para comparar con alternativas de otros autores.

## Limitaciones y advertencias

- Solo soporta ingles estadounidense (en-US); no es multilingue.
- La entrada se basa en grafemas, lo que puede producir errores de pronunciacion en palabras ambiguas o nombres propios.
- No se documentan sesgos especificos, pero al ser un modelo entrenado con datos no especificados, puede reflejar sesgos del corpus original.
- Riesgo de alucinacion acustica: como todo modelo generativo de audio, puede producir artefactos o pronunciaciones incorrectas en textos fuera de dominio.
- Licencia MIT: permite uso comercial, pero se recomienda revisar los terminos del modelo upstream (wasmdashai/vits-eng-us-ljs) por si imponen condiciones adicionales.
- El modelo esta empaquetado para phoonnx; su uso fuera de esa libreria requiere adaptar la carga de ONNX y el front-end de texto.
- No se documentan limitaciones de longitud de texto; textos muy largos pueden requerir segmentacion manual.
- La model card no especifica el numero de parametros ni los datos de entrenamiento, lo que dificulta evaluar su calidad de forma objetiva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-en_us-ljs-wasmdashai
- Modelo upstream: https://huggingface.co/wasmdashai/vits-eng-us-ljs
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
