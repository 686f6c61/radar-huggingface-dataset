# TheStageAI/phonon-31m-en

## Resumen

phonon-31m-en es un motor de síntesis de voz (text-to-speech) publicado por TheStageAI como parte de su SDK para Apple. No se trata de un modelo entrenado desde cero por TheStageAI, sino de una conversión a Core ML / ANE del modelo original gradium/phonon-31m-en (licencia Apache-2.0), empaquetada con `model_type: phonon` para su consumo directo desde el SDK de TheStage en dispositivos Apple.

El modelo resuelve el problema de ejecutar TTS neuronal de forma local y eficiente sobre la Neural Engine (ANE) de los chips Apple, evitando dependencias de servidor y aprovechando el hardware de aceleración específico de iPhone, iPad y Mac. Con un tamaño nominal de 31 millones de parámetros, está pensado para inferencia de baja latencia en dispositivo, no para generación de voz de alta fidelidad en servidor.

La relevancia actual reside en la creciente demanda de capacidades de voz on-device en aplicaciones iOS/macOS, donde la privacidad y la latencia importan. El repositorio ocupa 1,3 GB, coherente con un paquete de pesos Core ML y artefactos auxiliares del SDK. La información pública disponible es muy escasa: la model card se limita a indicar el origen del modelo y su propósito como motor del SDK.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (motor Core ML / ANE; modelo base de 31M de parametros) |
| Parametros totales | 31 millones (según el nombre del modelo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (TTS, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (formato Core ML, presumiblemente cuantizado para ANE) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Core ML (.mlpackage / .mlmodelc) para Apple Neural Engine |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base gradium/phonon-31m-en más allá de su naturaleza TTS y su tamaño de 31 millones de parámetros. La model card de esta conversión no documenta la arquitectura (si es un modelo acústico tipo FastSpeech, VITS, diffusion o similar), ni los datos de entrenamiento, ni si hubo ajuste con RLHF o preferencias.

Lo que sí se documenta es el proceso de conversión: TheStageAI ha empaquetado el modelo original como motores Core ML optimizados para la Neural Engine de Apple, con el identificador `model_type: phonon` que lo integra en su SDK. Esta conversión implica típicamente grafo estático, operaciones compatibles con ANE y cuantización específica del hardware, aunque los detalles concretos no están publicados.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto en inglés.
- Ejecución local en dispositivo sobre Apple Neural Engine (ANE) mediante Core ML.
- Integración con el SDK de TheStage para Apple (`model_type: phonon`).
- Inferencia de baja latencia orientada a aplicaciones on-device.
- Soporte exclusivo de inglés; no se documentan otros idiomas.
- No se documentan capacidades de clonación de voz, control de estilo, emoción, tool calling ni razonamiento multi-paso (no aplica a un modelo TTS).

## Casos de uso

- Lectura por voz en aplicaciones iOS/macOS: el motor Core ML permite convertir texto a audio localmente sin enviar datos a un servidor, adecuado para lectores de artículos, notificaciones o accesibilidad.
- Asistentes de voz on-device: al ejecutarse sobre ANE con 31M de parámetros, encaja en flujos de respuesta hablada de baja latencia dentro de apps nativas Apple.
- Accesibilidad: síntesis de voz para usuarios con discapacidad visual o dificultades de lectura, con privacidad garantizada al no salir el texto del dispositivo.
- Aprendizaje de idiomas: reproducción de pronunciación en inglés dentro de apps educativas, con latencia mínima y sin coste de API.
- Integración en el SDK de TheStage: desarrolladores que ya usan el SDK pueden invocar el motor `phonon` para añadir TTS a sus apps sin gestionar infraestructura.
- Prototipado rápido en Mac: al ser Core ML, se puede probar en un Mac con Apple Silicon antes de desplegar en iPhone/iPad.
- Sistemas embebidos Apple (watchOS, tvOS): el tamaño reducido y el uso de ANE lo hacen viable en dispositivos con recursos limitados, siempre que el SDK lo soporte.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en memoria unificada de chips Apple (Apple Silicon), no en GPU discretas con VRAM dedicada.
- Hardware recomendado: cualquier dispositivo Apple con Neural Engine (A12 Bionic en adelante, chips M1 en adelante en Mac).
- GPU dedicadas (A100, H100, RTX 4090): no son el objetivo de este artefacto; el paquete es Core ML/ANE y no está pensado para CUDA.
- Cabe en dispositivos de consumo Apple: sí, por su tamaño de 31M de parámetros y su empaquetado Core ML; el repo de 1,3 GB incluye pesos y artefactos del SDK.
- Opciones de despliegue: Core ML / Apple Neural Engine a través del SDK de TheStage; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a TTS Core ML).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| TheStageAI/phonon-31m-en | 31M | no aplica | en | Apache-2.0 | Core ML (ANE) | Conversión del modelo gradium; enfocado a Apple on-device |
| gradium/phonon-31m-en | 31M | no aplica | en | Apache-2.0 | no disponible | Modelo base original del que deriva esta conversión |
| Alternativas TTS open source (p. ej. Piper, Coqui) | variable | no aplica | multi | variable | ONNX / varios | No se dispone de datos comparativos verificados en la información proporcionada |

No se dispone de datos de rendimiento comparativo entre estas opciones en la información disponible.

## Limitaciones y advertencias

- Solo soporta inglés; no es multilingüe.
- La información pública es mínima: no hay detalles de arquitectura, datos de entrenamiento ni evaluación de calidad de voz.
- Al ser una conversión Core ML/ANE, está atado al ecosistema Apple; no es portable a CUDA ni a otros aceleradores sin reconversión.
- Riesgo de artefactos o pronunciaciones incorrectas inherente a modelos TTS pequeños (31M), especialmente en nombres propios y términos técnicos; no se han publicado evaluaciones al respecto.
- Sesgos: no documentados; al no conocerse el dataset de entrenamiento del modelo base, no se puede evaluar sesgo de acento, género o dialecto.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar los términos del SDK de TheStage para el despliegue empaquetado.
- No apto para clonación de voz ni control expresivo: no se documentan esas capacidades.
- El modelo base pertenece a gradium; esta conversión solo añade el empaquetado Core ML, por lo que la calidad final depende del modelo original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/TheStageAI/phonon-31m-en
- Modelo base: https://huggingface.co/gradium/phonon-31m-en
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
