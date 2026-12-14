# TheStageAI/pocket-tts-100m-es

## Resumen

pocket-tts-100m-es es la versión en castellano del modelo de síntesis de voz (text-to-speech) pocket-tts-100m de Kyutai, empaquetada por TheStageAI como motores Core ML orientados al Apple Neural Engine (ANE) para su uso dentro del SDK de Apple de TheStage. El modelo base es un TTS de aproximadamente 100 millones de parámetros, publicado por Kyutai bajo licencia CC-BY-4.0, y este repositorio redistribuye los motores compilados para la variante lingüística española (bundle `es`).

El problema que resuelve es la síntesis de voz en castellano en dispositivos Apple con aceleración por hardware nativa: al estar convertido a Core ML y optimizado para el ANE, permite inferencia local de baja latencia sin depender de servicios en la nube ni de GPUs dedicadas. Es relevante para desarrolladores que construyen aplicaciones de voz en macOS/iOS y necesitan un TTS ligero, multilingüe en origen y con licencia permisiva para uso comercial.

El repositorio ocupa 0,7 GB, no registra descargas ni interacciones en el momento de la consulta, y la model card es mínima: solo identifica el modelo base, la licencia y el tipo de artefacto (motores Core ML/ANE), sin detallar arquitectura interna, datos de entrenamiento ni métricas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base pocket-tts de Kyutai; artefacto distribuido como motores Core ML/ANE) |
| Parametros totales | 100M (aproximado, segun nombre del modelo) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (formato Core ML; precision no especificada) |
| Idiomas soportados | Espanol (es) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | Core ML (motores para Apple Neural Engine); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo. El repositorio es una redistribucion de los motores Core ML/ANE del modelo `kyutai/pocket-tts` en su variante `languages/spanish`, por lo que la arquitectura de red subyacente corresponde al diseno de Kyutai para pocket-tts, del cual no se aportan especificaciones en la model card. El tamano declarado es de 100 millones de parametros.

Tampoco se documentan en este repositorio los datos de entrenamiento (numero de tokens, composicion del corpus, horas de audio), ni si hubo etapas de ajuste fino supervisado, RLHF o preferencia. El trabajo de TheStageAI parece centrarse en la conversion y optimizacion del modelo para el Apple Neural Engine y su integracion como bundle de idioma dentro del SDK, no en el entrenamiento del modelo base. Cualquier innovacion tecnica concreta (vocoder, tokenizador de audio, decodificacion) debe consultarse en la documentacion del modelo original de Kyutai, no disponible en esta ficha.

## Capacidades

- Sintesis de voz (text-to-speech) a partir de texto en castellano.
- Ejecucion local en dispositivos Apple con aceleracion por Apple Neural Engine mediante Core ML.
- Integracion como bundle de idioma (`es`) en el SDK de Apple de TheStage (`model_type: pocket-tts`).
- Modelo ligero (aproximadamente 100M de parametros), adecuado para entornos con recursos limitados.
- Soporte de un unico idioma en este repositorio: espanol.
- No se documentan capacidades de clonacion de voz, control de emocion, streaming, tool calling ni razonamiento; el modelo es exclusivamente de sintesis de voz.

## Casos de uso

- Lectura de textos en voz alta en aplicaciones iOS/macOS: el modelo convierte articulos, noticias o documentos en audio en castellano ejecutandose en local sobre el ANE, sin enviar contenido a servidores externos.
- Accesibilidad para personas con discapacidad visual: integracion como motor de lectura de pantalla en apps nativas de Apple, con baja latencia al no requerir red.
- Asistentes de voz offline: un asistente embebido en una app puede generar respuestas habladas en castellano sin conexion, usando el motor Core ML como componente de salida de voz.
- Aprendizaje de idiomas: generacion de audio de pronunciacion para ejercicios y tarjetas didacticas en espanol, con sintesis bajo demanda en el dispositivo.
- Audiolibros y contenido narrado generado en el dispositivo: conversion por lotes de capitulos de texto a audio en castellano, aprovechando el tamano reducido del modelo (0,7 GB de repositorio) para su empaquetado dentro de la app.
- Sistemas de navegacion o anuncios por voz en apps de movilidad: indicaciones habladas generadas dinamicamente con latencia baja gracias a la ejecucion en el Neural Engine.
- Prototipado de interfaces conversacionales en el ecosistema Apple: uso del SDK de TheStage para incorporar rapidamente un TTS en castellano en demos y productos internos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica en el sentido tradicional; el modelo esta empaquetado para Core ML y Apple Neural Engine, por lo que se ejecuta en memoria unificada de dispositivos Apple.
- Hardware objetivo: chips Apple con Neural Engine (series M y A compatibles con el SDK de TheStage); no se especifican modelos minimos.
- GPU dedicadas (A100, H100, RTX 4090): no son el objetivo de este artefacto; no se documenta soporte para CUDA.
- Consumer GPU: no aplica; el despliegue previsto es en hardware Apple.
- Opciones de despliegue: Core ML / Apple Neural Engine a traves del SDK de TheStage (`model_type: pocket-tts`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| pocket-tts-100m-es (TheStageAI) | ~100M | No disponible | Espanol | CC-BY-4.0 | Core ML / ANE |
| kyutai/pocket-tts (base) | ~100M | No disponible | Multiples (incluye es) | CC-BY-4.0 | Pesos originales (formato no detallado) |
| Alternativas TTS open source de tamano similar | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- La model card es minima: no se documentan sesgos, calidad de sintesis, prosodia ni cobertura de vocabulario.
- Riesgo de pronunciacion incorrecta de nombres propios, siglas, numeros y terminos extranos, habitual en sistemas TTS; no hay evaluacion publicada que lo cuantifique.
- Unicamente soporta espanol en este repositorio; no se debe esperar cobertura multilingue.
- El artefacto esta ligado al ecosistema Apple (Core ML/ANE) y al SDK de TheStage; no es portable a otros entornos sin conversion adicional.
- No se especifican requisitos minimos de hardware Apple ni versiones de sistema operativo compatibles.
- La licencia CC-BY-4.0 permite uso comercial con atribucion; es necesario citar a Kyutai (modelo base) y a TheStageAI (empaquetado) segun los terminos de la licencia.
- El repositorio no registra descargas ni validacion de la comunidad en el momento de la consulta, por lo que la madurez y el soporte son inciertos.
- No se documentan medidas de mitigacion de uso indebido (por ejemplo, suplantacion de voz), aunque el modelo no declara capacidades de clonacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/TheStageAI/pocket-tts-100m-es
- Modelo base de Kyutai: https://huggingface.co/kyutai/pocket-tts
