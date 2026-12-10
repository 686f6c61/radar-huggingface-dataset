# raikiri1498/TangCongCacData

## Resumen

TangCongCacData es un repositorio de datos auxiliares publicado por el usuario raikiri1498 para la aplicación de lectura Tàng Công Các (FreeBook). No es un modelo de lenguaje generativo al uso, sino un contenedor que agrupa los artefactos que la app descarga bajo demanda: modelos de síntesis de voz (TTS), diccionarios de traducción VietPhrase y modelos auxiliares de filtrado de nombres. El repositorio se presenta con la etiqueta de pipeline text-to-speech y contiene pesos en formato ONNX y GGUF, además de ficheros de texto y plist.

El dato de parámetros totales registrado en safetensors asciende a 145.947.328, aunque este recuento corresponde a la suma de los distintos componentes incluidos (modelos TTS y modelos de filtrado), no a una única red neuronal. El tamaño del repositorio es de 2,7 GB y el contenido está segmentado en directorios con orígenes y licencias diferenciados.

Su relevancia es acotada: sirve como punto único de distribución para la app FreeBook y como archivo de datos multilingües (vietnamita, chino, inglés y japonés) para TTS y traducción. No se han publicado resultados de benchmarks ni documentación técnica sobre arquitectura o entrenamiento de los modelos subyacentes.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (agregado de modelos TTS y de filtrado de nombres; sin especificar) |
| Parametros totales | 145.947.328 (suma de los componentes en safetensors) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuyen pesos ONNX y GGUF) |
| Idiomas soportados | vi, zh, en, ja |
| Licencia | other (cada componente mantiene su licencia de origen: Apache-2.0, MIT y mecab-ipadic) |
| Formato de pesos | ONNX, GGUF, safetensors, plist, txt, json |

## Arquitectura y entrenamiento

El repositorio no documenta una arquitectura unificada. Según la model card, agrega componentes de tres repositorios previos: `raikiri1498/nghitts` (voces NghiTTS, licencia MIT), `raikiri1498/VieNeu-TTS` (VieNeu-TTS v3 con variantes common, nano, nano-coreml, nano-static y turbo, licencia Apache-2.0) y `datasets/raikiri1498/vietpharse` (diccionarios de traducción VietPhrase y reglas de traducción rápida). Incluye además el modelo LAC 2.1.2 de Baidu (Apache-2.0) reformateado para el filtrado de nombres, junto con un fichero `translit_latin.json` para la transliteración de nombres latinos y una tabla de nombres japoneses con material derivado de mecab-ipadic.

No se proporcionan datos sobre número de tokens de entrenamiento, composición del dataset, técnicas de alineación (RLHF/DPO) ni innovaciones arquitectónicas. La model card indica que los ficheros se copiaron byte a byte desde los repositorios originales, verificados por sha256, y que la app fija commits concretos para los componentes críticos (VieNeu, Core ML, LAC, modelo de predicción de nombres latinos y tabla de nombres japoneses). Un flujo de CI (`vieneu-nano-static.yml` del proyecto `buudvh/FreeBook`) publica directamente en `tts/vieneu/nano-static/` mediante Trusted Publisher con OIDC.

## Capacidades

- Síntesis de voz (text-to-speech) en vietnamita mediante los componentes NghiTTS y VieNeu-TTS.
- Variantes TTS con soporte de Core ML (`nano-coreml`) y versión estática (`nano-static`) para despliegue en dispositivos Apple.
- Traducción y transliteración asistida mediante diccionarios VietPhrase, reglas de traducción rápida y listas de pronombres.
- Filtrado y predicción de nombres propios (modelo LAC 2.1.2 de Baidu y `translit_latin.json`).
- Soporte de nombres japoneses mediante tabla específica y material de mecab-ipadic.
- Idiomas cubiertos: vietnamita, chino, inglés y japonés.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, tool calling ni agentes.

## Casos de uso

- Lectura por voz dentro de la app FreeBook: la app descarga los modelos TTS desde `tts/nghitts/` y `tts/vieneu/` para narrar textos en vietnamita; el formato ONNX y las variantes Core ML permiten ejecución local en dispositivos.
- Traducción de textos chinos al vietnamita: los diccionarios `vietpharse.txt`, `phienam.txt` y `QuickTranslateRules.txt` alimentan el motor de traducción de la app para convertir obras chinas.
- Transliteración de nombres propios: `translit_latin.json` y el modelo LAC permiten detectar y adaptar nombres latinos en el flujo de traducción.
- Localización de nombres japoneses: la tabla `NameFilterJapaneseNames.json` se usa cuando el usuario activa la opción de priorizar nombres japoneses en la app.
- Distribución controlada de artefactos: el versionado por commits y la verificación sha256 permiten a la app validar la integridad de cada descarga antes de usarla.
- Archivado de datos heredados: el repositorio conserva ficheros retirados de la app (por ejemplo, `luatnhan.txt`) para trazabilidad y compatibilidad con versiones antiguas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- No se especifican requisitos de VRAM ni de GPU en la documentación disponible.
- Los componentes TTS en ONNX y las variantes Core ML están pensados para ejecución local en dispositivos Apple, lo que sugiere despliegue en CPU/NPU más que en GPU dedicada.
- No se documentan opciones de despliegue como vLLM, llama.cpp, Ollama o TGI; el consumo se realiza mediante descarga directa de ficheros desde Hugging Face.
- No se publican datos de latencia ni throughput.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo único comparable con alternativas de la misma categoría; agrega componentes TTS y de filtrado de distintos orígenes (NghiTTS, VieNeu-TTS, LAC 2.1.2) sin métricas publicadas que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no debe evaluarse como generador de texto ni usarse para tareas de razonamiento o código.
- La licencia es "other" y cada componente conserva su licencia de origen (Apache-2.0, MIT, mecab-ipadic); es necesario revisar cada subdirectorio antes de un uso comercial.
- El repositorio depende de la app FreeBook y de sus commits fijados; cambios en los ficheros sin actualizar la versión fijada en la app pueden provocar descargas de versiones antiguas.
- No hay información sobre sesgos, alucinación ni evaluación de calidad de los modelos TTS o de filtrado incluidos.
- Los idiomas cubiertos son vi, zh, en y ja; no se garantiza soporte para otros.
- Parte del contenido (tabla de nombres japoneses) deriva de mecab-ipadic, con obligaciones de atribución recogidas en la documentación de la app.
- El recuento de parámetros (145.947.328) es agregado y no representa el tamaño de un modelo individual.

## Enlaces

- Repositorio principal: https://huggingface.co/raikiri1498/TangCongCacData
- Repositorio NghiTTS: https://huggingface.co/raikiri1498/nghitts
- Repositorio VieNeu-TTS: https://huggingface.co/raikiri1498/VieNeu-TTS
- Dataset VietPhrase: https://huggingface.co/datasets/raikiri1498/vietpharse
