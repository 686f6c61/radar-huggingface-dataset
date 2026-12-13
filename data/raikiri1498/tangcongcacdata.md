# raikiri1498/TangCongCacData

## Resumen

TangCongCacData no es un modelo de lenguaje único, sino un repositorio agregado de datos y artefactos para la aplicación de lectura Tàng Công Các (FreeBook). Lo mantiene el usuario raikiri1498 y agrupa los recursos que la app descarga bajo demanda: modelos de síntesis de voz (TTS), diccionarios de traducción vietnamita-chino y modelos auxiliares de filtrado de nombres. El pipeline declarado en Hugging Face es text-to-speech y el repositorio contiene pesos en formato ONNX y GGUF, además de ficheros de texto y plist.

El dato de parámetros reportado (145.947.328) corresponde a los safetensors presentes en el repositorio, pero no describe un transformer monolítico: el contenido es una mezcla de componentes heterogéneos (motores TTS como VieNeu-TTS v3 y NghiTTS, el modelo LAC 2.1.2 de Baidu para filtrado de nombres, diccionarios VietPhrase y tablas de nombres japoneses). Por tanto, las cifras de arquitectura, contexto o entrenamiento propias de un LLM no son aplicables a este repositorio.

Su relevancia es práctica: centraliza en un único punto de descarga todos los recursos que antes estaban repartidos en tres repositorios distintos, con verificación sha256 y anclaje por commit para que los clientes ya instalados no tengan que volver a descargar datos. Es útil para quienes mantienen o auditan la app FreeBook, no como modelo para evaluación general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Agregado de artefactos heterogéneos (modelos TTS, modelo LAC 2.1.2 de filtrado de nombres, diccionarios y tablas); no es un transformer único |
| Parametros totales | 145.947.328 (según safetensors del repo; suma de componentes, no de un modelo único) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (no aplica a un repositorio de datos y modelos TTS) |
| Tipos de cuantizacion | no disponible; el repo incluye ONNX, GGUF y artefactos Core ML (nano-coreml, nano-static) |
| Idiomas soportados | vi, zh, en, ja |
| Licencia | other (cada componente conserva su licencia de origen: Apache-2.0, MIT y CC BY-NC 4.0 para la voz Ngọc Huyền) |
| Formato de pesos | safetensors, ONNX, GGUF, Core ML, plist, txt, json |

## Arquitectura y entrenamiento

El repositorio no documenta el entrenamiento de un modelo propio. Su contenido se compone de artefactos de terceros y propios reorganizados: los motores TTS NghiTTS (licencia MIT) y VieNeu-TTS v3 (Apache-2.0) con sus variantes common, nano, nano-coreml, nano-static y turbo; el modelo LAC 2.1.2 de Baidu (Apache-2.0) reformateado para el filtrado de nombres; y el diccionario VietPhrase junto con reglas de traducción rápida y tablas de pronunciación. La model card describe el proceso de consolidación desde tres repositorios anteriores, con copia byte a byte verificada mediante sha256.

La innovación técnica relevante no está en el modelado sino en la ingeniería de distribución: la app resuelve ficheros por ruta y revisión, ancla por commit los componentes críticos (VieNeu, Core ML, voces vtts, LAC, modelo de predicción de nombres latinos y tabla de nombres japoneses) y usa `main` para los recursos actualizables (NghiTTS, diccionarios). Un flujo de CI del repositorio buudvh/FreeBook publica directamente en `tts/vieneu/nano-static/` mediante Trusted Publisher con OIDC.

## Capacidades

- Síntesis de voz (text-to-speech) en vietnamita mediante los motores NghiTTS y VieNeu-TTS v3, con variantes optimizadas para Core ML y modelos nano.
- Voces adicionales vietnamita-inglés en el directorio vtts (nu-en, nam-1, Ngọc Huyền).
- Traducción y romanización vietnamita-chino mediante VietPhrase, reglas de traducción rápida y tablas de pronunciación (phienam).
- Filtrado y predicción de nombres: modelo LAC 2.1.2 reformateado y tabla translit_latin.json para nombres latinos.
- Soporte de tabla de nombres japoneses con conmutador de preferencia en la app.
- No incluye generación de texto libre, razonamiento, código, matemáticas ni visión.
- No dispone de tool calling ni de capacidades de agente.
- Idiomas cubiertos por los recursos: vietnamita, chino, inglés y japonés.

## Casos de uso

- Lectura por voz de novelas y textos en vietnamita: la app usa NghiTTS o VieNeu-TTS para convertir el texto en audio; los modelos nano y Core ML reducen el coste en dispositivos Apple.
- Traducción asistida chino-vietnamita de obras literarias: VietPhrase y las reglas de traducción rápida permiten preprocesar y romanizar términos antes de mostrarlos al lector.
- Normalización de nombres propios en traducciones: el modelo LAC y translit_latin.json detectan y clasifican nombres para evitar traducciones erróneas de entidades.
- Localización de nombres japoneses en textos traducidos: la tabla NameFilterJapaneseNames.json y el conmutador de la app priorizan la lectura correcta de nombres nipones.
- Distribución y actualización de recursos en clientes móviles: el anclaje por commit y la verificación sha256 permiten actualizar voces o diccionarios sin invalidar cachés ya descargadas.
- Auditoría y replicación del entorno de la app FreeBook: al centralizar los artefactos con sus licencias y sumas de verificación, facilita la revisión de procedencia y el cumplimiento legal.
- Integración de TTS vietnamita en otros proyectos: los pesos ONNX y GGUF pueden reutilizarse fuera de la app, respetando la licencia de cada componente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Al tratarse de modelos TTS y de clasificación de nombres de pequeño tamaño, el consumo es muy inferior al de un LLM; las variantes nano y Core ML están pensadas para ejecución en dispositivo.
- GPU recomendadas: no disponible. Los formatos ONNX y Core ML sugieren despliegue en CPU y en hardware Apple (Neural Engine); no se documentan requisitos de GPU dedicada.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño de los componentes, aunque no se aportan cifras oficiales.
- Opciones de despliegue: ONNX Runtime, Core ML y motores compatibles con GGUF; el repositorio no documenta servidores como vLLM o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TangCongCacData | Agregado de TTS, diccionarios y filtros | 145.947.328 (suma de componentes) | no aplica | other (mixta por componente) | Hugging Face, 82 descargas |
| VieNeu-TTS (raikiri1498/VieNeu-TTS) | TTS vietnamita | no disponible | no aplica | Apache-2.0 | Hugging Face (origen incluido aquí) |
| NghiTTS (raikiri1498/nghitts) | TTS vietnamita | no disponible | no aplica | MIT | Hugging Face (origen incluido aquí) |
| LAC 2.1.2 (Baidu) | Etiquetado léxico / nombres | no disponible | no aplica | Apache-2.0 | Incluido reformateado en este repo |

## Limitaciones y advertencias

- No es un modelo de lenguaje general: no debe evaluarse con benchmarks de razonamiento, código o matemáticas.
- La cifra de parámetros agregada puede inducir a error; no representa un único modelo entrenado.
- La licencia global es "other" y cada componente tiene condiciones distintas: la voz Ngọc Huyền es CC BY-NC 4.0 y solo permite uso no comercial; el resto es Apache-2.0 o MIT.
- El uso comercial del conjunto requiere revisar componente a componente las licencias incluidas en tts/vieneu/LICENSE, name-filter/lac/LICENSE, tts/nghitts/README.md y tts/vtts/README.md.
- La tabla de nombres japoneses incorpora material de mecab-ipadic con su propia licencia, recogida en el repositorio de la app.
- Los recursos están orientados a la app FreeBook; su reutilización externa exige respetar rutas, revisiones y sumas de verificación.
- No se documentan sesgos, tasas de alucinación ni evaluación de calidad de las voces o traducciones.
- La cobertura lingüística se limita a vietnamita, chino, inglés y japonés.

## Enlaces

- Repositorio principal: https://huggingface.co/raikiri1498/TangCongCacData
- Repositorio de origen NghiTTS: https://huggingface.co/raikiri1498/nghitts
- Repositorio de origen VieNeu-TTS: https://huggingface.co/raikiri1498/VieNeu-TTS
- Dataset de origen VietPhrase: https://huggingface.co/datasets/raikiri1498/vietpharse
- Repositorio de la app FreeBook: https://github.com/buudvh/FreeBook
