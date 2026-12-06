# Phoonnx/glowtts-it-mai_male

## Resumen

glowtts-it-mai_male es un modelo de sintesis de voz (text-to-speech) en italiano, empaquetado en formato ONNX por Phoonnx a partir de los pesos originales de Coqui TTS. Se trata de un modelo Glow-TTS, una arquitectura de TTS no autorregresiva basada en flujo normalizante que genera espectrogramas mel de forma paralela, lo que permite sintesis rapida sin dependencia de alineamientos externos. El modelo original corresponde a la version v0.6.1 de Coqui TTS para la voz masculina italiana `mai_male`.

El modelo no es un LLM ni un modelo de lenguaje: es un sintetizador acustico puro que recibe caracteres del texto italiano y produce audio. Su relevancia actual radica en su empaquetado ligero (0,1 GB en el repositorio) y su integracion con el ecosistema phoonnx y OVOS, lo que facilita su despliegue en asistentes de voz y sistemas de sintesis en produccion sin necesidad de infraestructura pesada.

Al estar basado en Glow-TTS, el modelo emplea un front end basado en grafemas (`GraphemePhonemizer` de scriptconv) en lugar de fonemas, lo que simplifica el pipeline de conversion texto-a-voz para italiano. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Glow-TTS (flujo normalizante con encoder transformer) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica a TTS; longitud de utterance variable) |
| Tipos de cuantizacion | no disponible (pesos ONNX empaquetados) |
| Idiomas soportados | Italiano (`it`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |
| Tamano del repositorio | 0,1 GB |
| Entrada de texto | Caracteres (grafemas) |
| Pipeline | text-to-speech |
| Libreria | phoonnx |
| Autor original | Coqui |
| Fecha de creacion | 2026-11-14 |
| Fecha de actualizacion | 2026-11-16 |
| Descargas | 89 |
| Likes | 0 |

## Arquitectura y entrenamiento

Glow-TTS es un modelo de sintesis de voz no autorregresivo que combina un encoder transformer con un flujo normalizante (Glow) y un decodificador. A diferencia de los modelos autorregresivos como Tacotron 2, Glow-TTS genera el espectrograma mel completo en paralelo, lo que reduce la latencia de inferencia. El modelo aprende alineamientos monotonos entre texto y audio mediante busqueda de alineamiento monotono (MAS) durante el entrenamiento, sin necesidad de un modelo de atencion separado.

El modelo original fue entrenado por Coqui para la voz masculina italiana `mai_male` y publicado en la release v0.6.1 de Coqui TTS. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO (no aplicables a TTS acustico). La innovacion principal de Glow-TTS es la generacion paralela de mel-espectrogramas, que permite sintesis mas rapida que modelos autorregresivos manteniendo calidad de voz natural. El empaquetado en ONNX por Phoonnx anade portabilidad y ejecucion eficiente en CPU y GPU sin dependencia del framework original de PyTorch.

## Capacidades

- Sintesis de voz en italiano a partir de texto con entrada basada en grafemas (no requiere fonemizacion manual).
- Generacion de audio en formato WAV mediante la API de phoonnx (`synthesize_wav`).
- Integracion con el ecosistema OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Normalizacion y conversion de texto a traves de la libreria scriptconv.
- Ejecucion en formato ONNX, lo que permite inferencia en CPU y GPU sin PyTorch.
- Voz masculina italiana preentrenada (`mai_male`).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni vision: es exclusivamente un modelo TTS.
- No soporta otros idiomas distintos del italiano.
- No dispone de modo thinking ni capacidades multimodales mas alla del audio generado.

## Casos de uso

- Asistentes de voz en italiano: integracion via OVOS con el plugin `ovos-tts-plugin-phoonnx` para responder oralmente a consultas de usuario en italiano, aprovechando la baja latencia de la generacion paralela de Glow-TTS.
- Lectura de articulos y documentos: conversion de texto escrito a audio para aplicaciones de accesibilidad o lectura por voz en italiano, con un pipeline simple de grafemas a WAV.
- Sistemas de anuncios automatizados: generacion de locuciones para transporte publico, aeropuertos o comercios en italiano, donde se requiere una voz masculina consistente y sintesis rapida.
- Integracion en aplicaciones de escritorio o moviles: el formato ONNX y el tamano reducido (0,1 GB) permiten embeber el modelo en aplicaciones sin infraestructura de servidor.
- Prototipado de interfaces conversacionales: uso en entornos de desarrollo para validar flujos de voz en italiano antes de invertir en modelos TTS comerciales.
- Generacion de audiolibros o contenido educativo: sintesis por lotes de texto italiano a audio con una voz masculina estable, usando la API de phoonnx en scripts de automatizacion.
- Pruebas de regresion en pipelines de TTS: al ser un modelo ONNX ligero, sirve como referencia para comparar calidad y latencia frente a otros modelos en el ecosistema phoonnx.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 0,1 GB, por lo que el modelo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente; no requiere A100 ni H100.
- Cabe en GPU consumer: si, en cualquier GPU consumer moderna (GTX 1050, RTX 2060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: phoonnx (Python), plugin OVOS (`ovos-tts-plugin-phoonnx`), ejecucion ONNX Runtime. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a TTS.
- Latencia y throughput estimados: no disponibles; Glow-TTS es no autorregresivo y genera el mel-espectrograma en paralelo, lo que tipicamente reduce la latencia frente a modelos autorregresivos, pero no se proporcionan cifras concretas.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Formato | Licencia | Tamano | Notas |
|---|---|---|---|---|---|---|
| glowtts-it-mai_male (este) | Glow-TTS | Italiano | ONNX | Apache 2.0 | 0,1 GB | Empaquetado por Phoonnx, voz masculina |
| Coqui TTS `tts_models--it--mai_male--glow-tts` | Glow-TTS | Italiano | PyTorch (checkpoint) | Apache 2.0 | no disponible | Modelo upstream original de Coqui |
| Otros modelos Glow-TTS de la coleccion Phoonnx | Glow-TTS | Varios | ONNX | Apache 2.0 | variable | Misma arquitectura, distintos idiomas y voces |
| Modelos TTS neuronales comerciales (p. ej. voces en la nube) | Variable | Italiano | API | Propietaria | no disponible | No comparables en licencia ni despliegue local |

No se dispone de datos de rendimiento comparativo (MOS, latencia, WER) en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Modelo exclusivamente en italiano: no soporta otros idiomas, por lo que su uso fuera del italiano producira resultados incorrectos o ininteligibles.
- Entrada basada en grafemas: la calidad de sintesis depende de la normalizacion de texto de scriptconv; texto con abreviaturas, numeros o simbolos no normalizados puede generar pronunciaciones erroneas.
- Riesgo de alucinacion acustica: como todo modelo TTS, puede producir artefactos, prosodia incorrecta o pronunciaciones anomalas en palabras fuera del dominio de entrenamiento.
- No se dispone de informacion sobre sesgos de voz (genero, edad, acento regional) mas alla de que la voz es masculina italiana `mai_male`.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda verificar la procedencia de los datos de entrenamiento originales de Coqui para cumplir con posibles restricciones de los datasets subyacentes.
- Modelo con muy baja adopcion (89 descargas, 0 likes) y actualizado en 2026: no hay evidencia de validacion en produccion por parte de la comunidad.
- No apto para tareas de razonamiento, codigo, matematicas, vision ni agentes: es un sintetizador acustico, no un modelo de lenguaje.
- El rendimiento y la calidad de audio no estan documentados con metricas objetivas (MOS, CMOS) en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/glowtts-it-mai_male
- Modelo upstream (Coqui TTS v0.6.1): https://github.com/coqui-ai/TTS/releases/download/v0.6.1_models/tts_models--it--mai_male--glow-tts.zip
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion Glow-TTS de Phoonnx: https://huggingface.co/collections/Phoonnx/glow-tts-6af8ea830386ac5f126ba7e3
