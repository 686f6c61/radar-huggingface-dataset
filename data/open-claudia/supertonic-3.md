# open-claudia/supertonic-3

## Resumen

Supertonic 3 es un sistema de texto a voz (TTS) de pesos abiertos publicado en Hugging Face bajo el identificador `open-claudia/supertonic-3`, con la librería `supertonic` y pesos en formato ONNX. La model card del autor atribuye el desarrollo original a Supertone (repositorio `supertone-inc/supertonic`, SDK de Python en PyPI y demo en Spaces); la cuenta que aloja este repositorio es `open-claudia`. El modelo esta disenado para sintesis de voz local mediante ONNX Runtime, sin llamadas a la nube, y su tamano de repositorio es de 0,4 GB.

La version 3 amplia la cobertura de idiomas de las 5 lenguas de Supertonic 2 a 31 lenguas, mejora la estabilidad de lectura reduciendo fallos de repeticion y omision en enunciados cortos y largos, e incrementa la similitud de hablante respecto a la version anterior. Resulta relevante porque ofrece un TTS multilingue ejecutable en dispositivo con etiquetas de expresion simples (`laugh`, `breath`, `sigh` en la model card) y estilos de voz predefinidos incluidos en el paquete de pesos abiertos.

La informacion disponible publicada no incluye el numero de parametros, la arquitectura interna de la red, la longitud de contexto ni resultados de benchmarks numericos, por lo que esos campos se marcan como no disponibles en esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (sistema TTS; inferencia mediante ONNX Runtime) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (modelo TTS; la model card no especifica limites de texto) |
| Tipos de cuantizacion | no disponible (pesos ONNX; no se detallan variantes cuantizadas) |
| Idiomas soportados | 31: en, ko, ja, ar, bg, cs, da, de, el, es, et, fi, fr, hi, hr, hu, id, it, lt, lv, nl, pl, pt, ro, ru, sk, sl, sv, tr, uk, vi |
| Licencia | openrail |
| Formato de pesos | ONNX |

Otros datos relevantes: pipeline `text-to-speech`, libreria `supertonic`, tamano del repositorio 0,4 GB, descargas registradas 0 y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna de la red (tipo de codificador de texto, modelo acustico ni vocoder), ni el numero de parametros. Lo unico indicado es que la inferencia se realiza con ONNX Runtime completamente en el dispositivo, sin llamadas a la nube para la sintesis, y que el SDK de Python (`supertonic`) descarga los activos del modelo desde Hugging Face en la primera ejecucion.

Respecto al entrenamiento, no se publica el numero de horas de audio, la composicion del dataset ni la existencia de etapas de RLHF o DPO. La model card si documenta cambios de version respecto a Supertonic 2: ampliacion de 5 a 31 idiomas, mayor estabilidad de lectura con menos fallos de repeticion y omision (especialmente en enunciados cortos y largos) y mayor similitud de hablante en el conjunto de idiomas compartidos. Tambien se menciona soporte de estilos de voz personalizados en zero-shot mediante embeddings en formato JSON generados con Supertonic Voice Builder a partir de audio de referencia; esos estilos personalizados no forman parte del paquete de pesos abiertos, que incluye estilos de voz predefinidos fijos.

## Capacidades

- Sintesis de voz multilingue en 31 idiomas, con parametro `lang` en la API de sintesis.
- Ejecucion local en dispositivo mediante ONNX Runtime, sin dependencia de servicios en la nube.
- Estilos de voz predefinidos incluidos en el paquete abierto (por ejemplo, el estilo `M1` que aparece en el ejemplo de codigo).
- Estilos de voz personalizados en zero-shot a partir de audio de referencia, gestionados mediante Voice Builder (fuera del paquete de pesos abiertos).
- Etiquetas de expresion simples en el texto de entrada: `laugh`, `breath` y `sigh` segun la model card.
- Generacion de audio con devolucion de la forma de onda y la duracion en segundos (`wav, duration = tts.synthesize(...)`).
- SDK de Python instalable con `pip install supertonic` y descarga automatica de activos (`TTS(auto_download=True)`).
- No se indica soporte de tool calling, agentes, vision ni audio de entrada; es un modelo exclusivamente de texto a voz.

## Casos de uso

- Atencion al cliente automatizada: sintesis local de respuestas en centros de llamadas (la model card incluye un ejemplo de voz de call center en ingles) para evitar enviar texto de conversaciones a servicios TTS externos.
- Audiolibros y narracion larga: la version 3 reduce fallos de repeticion y omision en enunciados largos, lo que la hace adecuada para narrar capitulos completos por fragmentos; la model card muestra muestras de audiolibro en ingles y japones.
- Asistentes de voz en aplicaciones de escritorio o moviles: al ejecutarse con ONNX Runtime en el dispositivo, permite generar voz sin conexion y sin coste por caracter en entornos sin red.
- Doblaje y localizacion de contenido: con 31 idiomas y estilos de voz personalizados zero-shot, se puede reutilizar un timbre de referencia para generar versiones en distintos idiomas.
- Accesibilidad y lectura de pantalla: conversion de texto de interfaces, notificaciones o documentos a voz para usuarios con discapacidad visual, con estilos predefinidos listos para usar.
- Generacion de voz para personajes y videojuegos: las etiquetas de expresion (`laugh`, `breath`, `sigh`) y los estilos de voz personalizados permiten producir locuciones de personaje (la model card incluye ejemplos de voz de personaje en japones y voz de anciano en coreano).
- Locucion de noticias y boletines: sintesis de guiones informativos con un estilo de voz concreto, como muestra el ejemplo de noticias en ingles de la model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card solo afirma cualitativamente que Supertonic 3 mejora la estabilidad de lectura (menos repeticiones y omisiones), la similitud de hablante y la cobertura de idiomas respecto a Supertonic 2, sin cifras de MMLU, MOS, WER ni latencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el repositorio pesa 0,4 GB, pero la model card no indica el consumo exacto de memoria ni la variante de ejecucion).
- GPU recomendadas: no disponible; el diseno es para inferencia local con ONNX Runtime, por lo que se puede ejecutar en CPU o en GPU con backend ONNX.
- Cabe en GPU de consumo: no se especifica; el tamano del paquete (0,4 GB) sugiere que es viable en equipos de consumo, aunque no hay datos publicados que lo confirmen.
- Opciones de despliegue: SDK de Python `supertonic` con ONNX Runtime; no se mencionan vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a modelos de lenguaje, no a este TTS).
- Latencia y throughput: no disponible. La model card describe el sistema como "lightning fast" y orientado a inferencia en dispositivo, pero sin cifras de factor de tiempo real ni de velocidad de sintesis.

## Comparativa con modelos similares

No se han encontrado en la informacion disponible datos de parametros, contexto ni benchmarks de modelos comparables, por lo que no es posible construir una comparativa numerica fiable.

| Modelo | Parametros | Idiomas | Formato | Licencia | Datos de rendimiento |
|---|---|---|---|---|---|
| Supertonic 3 (`open-claudia/supertonic-3`) | no disponible | 31 | ONNX | openrail | solo mejoras cualitativas frente a Supertonic 2 |
| Supertonic 2 | no disponible | 5 | ONNX | no disponible en esta busqueda | referencia cualitativa de la model card |
| Otros TTS open weight | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La model card no publica arquitectura, numero de parametros ni datos de entrenamiento, lo que dificulta evaluar sesgos o riesgos de forma rigurosa.
- Riesgo de alucinacion en sintesis de voz: la propia model card reconoce fallos de repeticion y omision en versiones anteriores; aunque la version 3 los reduce, no indica que hayan desaparecido por completo.
- Cobertura de idiomas: se listan 31 idiomas, pero no se detalla la calidad relativa por idioma ni el volumen de datos de entrenamiento de cada uno; los idiomas con menos datos podrian tener peor pronunciacion.
- Estilos de voz personalizados: los estilos zero-shot requieren audio de referencia y, segun la model card, los estilos comprados en Voice Builder incluyen embeddings descargables; el paquete abierto solo trae estilos predefinidos fijos.
- Licencia OpenRAIL: es una licencia con restricciones de uso aceptable; antes de un despliegue comercial conviene revisar sus clausulas de uso permitido y prohibido.
- El repositorio aparece con 0 descargas y 0 likes y fue creado el mismo dia de su actualizacion (27 de diciembre de 2026); la cuenta `open-claudia` no coincide con la cuenta `Supertone` que aloja los enlaces de la model card, por lo que procede verificar la procedencia de los pesos antes de usarlos en produccion.
- No se dispone de informacion sobre latencia, consumo de memoria ni calidad subjetiva (MOS) en condiciones de produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/open-claudia/supertonic-3
- Repositorio de referencia mencionado en la model card: https://huggingface.co/Supertone/supertonic-3
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Supertone/supertonic-3
- Codigo fuente en GitHub: https://github.com/supertone-inc/supertonic
- SDK de Python en PyPI: https://pypi.org/project/supertonic/
- Demo de muestras de audio y voces personalizadas: https://supertonic3.github.io/
- Supertonic Voice Builder: https://supertonic.supertone.ai/voice-builder
