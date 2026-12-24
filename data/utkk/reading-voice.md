# utkk/reading.voice

## Resumen

`utkk/reading.voice` es un repositorio de Hugging Face que contiene una copia sin modificar de los ficheros del modelo de síntesis de voz Supertonic 3, desarrollado originalmente por Supertone Inc. El modelo se publica en formato ONNX y está etiquetado con el pipeline `text-to-speech`. Su propósito declarado es servir como origen de descarga para una extensión de navegador de lectura en voz alta, que descarga los ficheros una sola vez y ejecuta la inferencia localmente en el equipo del usuario.

El repositorio ocupa 0,4 GB y replica únicamente los ficheros necesarios para la síntesis: cinco componentes ONNX (predictor de duración, codificador de texto, estimador vectorial y vocoder), dos ficheros JSON auxiliares (`tts.json` y `unicode_indexer.json`), diez estilos de voz y la licencia. Los ficheros son idénticos byte a byte a los de la revisión `aafc6e32416a594460b32413efc49d7fe4ce6d46` del repositorio original.

La relevancia de esta ficha radica en que el autor no ha publicado detalles técnicos propios (arquitectura, datos de entrenamiento, benchmarks ni idiomas), por lo que toda la información técnica disponible proviene de los tamaños de los componentes ONNX y de la referencia al repositorio fuente. El modelo se distribuye bajo licencia BigScience OpenRAIL-M con restricciones de uso.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (el modelo card no describe la arquitectura; se distribuye como componentes ONNX separados: duration_predictor, text_encoder, vector_estimator y vocoder) |
| Parámetros totales | No disponible (tamaño de los ficheros ONNX: 3,7 MB duration_predictor, 36,4 MB text_encoder, 256,5 MB vector_estimator, 101,4 MB vocoder) |
| Parámetros activos | No disponible (no se indica que sea un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (los ficheros se distribuyen en formato ONNX sin detallar precisión) |
| Idiomas soportados | No disponible |
| Licencia | openrail (BigScience OpenRAIL-M) |
| Formato de pesos | ONNX (con ficheros JSON auxiliares `tts.json` y `unicode_indexer.json`) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna, los datos de entrenamiento, el número de tokens procesados ni si se empleó RLHF, DPO u otras técnicas de alineación. El modelo card solo indica que se trata de una copia sin cambios de Supertonic 3 de Supertone Inc., compuesta por cuatro componentes ONNX que cubren las etapas típicas de un sistema text-to-speech (predicción de duración, codificación de texto, estimación vectorial y vocoder).

La innovación técnica que se puede inferir del empaquetado es la ejecución totalmente local en formato ONNX, lo que permite integrar la síntesis de voz en una extensión de navegador sin depender de servidores externos. No obstante, esta afirmación se deduce de la descripción del modelo card, no de documentación técnica detallada.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto.
- Ejecución local mediante ONNX, apta para entornos de escritorio y navegador.
- Selección de estilos de voz: el repositorio incluye diez ficheros en `voice_styles/`.
- La etiqueta del pipeline (`text-to-speech`) indica la capacidad principal, pero no se documentan capacidades adicionales como control de emoción, velocidad o idioma.
- No se dispone de información sobre soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.

## Casos de uso

- Extensión de navegador de lectura en voz alta: el caso de uso declarado en el modelo card; la extensión descarga los ficheros ONNX una vez y sintetiza voz localmente en el equipo del usuario, lo que evita enviar texto a servidores externos.
- Lectura de artículos y documentos en entornos sin conexión: al ejecutarse en local con ONNX, el modelo puede sintetizar texto cuando no hay acceso a la red.
- Accesibilidad para personas con discapacidad visual: puede integrarse en aplicaciones de escritorio o extensiones que lean contenido de la pantalla o del navegador.
- Generación de narraciones para vídeos o contenidos educativos: se puede usar para convertir guiones en audio con distintas voces seleccionando los estilos disponibles.
- Integración en pipelines de procesamiento de texto a audio en entornos de escritorio: el empaquetado ONNX facilita la ejecución con runtimes como ONNX Runtime, sin necesidad de GPUs de gran tamaño.
- Pruebas de prototipado de TTS local: para desarrolladores que quieran experimentar con síntesis de voz en el navegador sin depender de APIs de terceros.
- Aviso: estas aplicaciones son potenciales y dependen de que el modelo rinda correctamente; el autor no ha publicado benchmarks ni demos de calidad de audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- No se dispone de estimaciones oficiales de VRAM ni de GPU recomendadas por parte del autor.
- Como referencia basada en el tamaño de los ficheros ONNX (en total unos 398 MB de pesos entre los cuatro componentes principales), el modelo podría ejecutarse en CPU y en GPUs de consumo, pero no hay datos confirmados de latencia ni de throughput.
- Opciones de despliegue: al estar en formato ONNX, es compatible con ONNX Runtime y otros runtimes que ejecuten modelos ONNX. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros / tamaño | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `utkk/reading.voice` (copia de Supertonic 3) | No disponible; 0,4 GB de repo en ONNX | No disponible | No disponible | OpenRAIL-M | Hugging Face |
| Supertonic 3 (supertone-oss-archive/supertonic-3) | No disponible | No disponible | No disponible | OpenRAIL-M | Hugging Face |
| Otros modelos TTS comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de suficiente información para establecer una comparativa numérica con alternativas concretas.

## Limitaciones y advertencias

- El repositorio es una copia de terceros y no está respaldado ni soportado por Supertone Inc.
- La licencia OpenRAIL-M impone restricciones de uso (párrafo 5 y Apéndice A), como no suplantar identidades sin consentimiento, no dar consejo médico ni difundir contenido generado por máquina sin indicarlo. Estas obligaciones se transmiten a quien utilice o comparta los ficheros.
- No hay información sobre idiomas soportados, por lo que no se puede garantizar el funcionamiento en castellano ni en otros idiomas.
- No se documentan sesgos, tasas de alucinación ni calidad de la voz; el texto generado es audio y el riesgo de artefactos en la síntesis no está medido.
- Al tratarse de una copia no modificada, la trazabilidad depende de coincidir con la revisión indicada del repositorio fuente (hashes SHA-256 incluidos en el modelo card).
- Para uso en producción conviene verificar la calidad del audio con los estilos de voz incluidos antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/utkk/reading.voice
- Repositorio fuente (Supertonic 3): https://huggingface.co/supertone-oss-archive/supertonic-3
- Revisión fuente: `aafc6e32416a594460b32413efc49d7fe4ce6d46`
