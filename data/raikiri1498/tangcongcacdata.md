# raikiri1498/TangCongCacData

## Resumen

TangCongCacData es un repositorio de datos y artefactos publicado por el usuario raikiri1498 en Hugging Face, no un modelo entrenado de propósito general. Su función es servir como almacen único de los recursos que la aplicación de lectura Tàng Công Các (FreeBook) descarga bajo demanda: modelos y voces de síntesis de voz (NghiTTS, VieNeu-TTS v3, vtts, ViPocket-TTS, DongLao-TTS), música y ambientes de fondo, diccionarios de traducción VietPhrase y Phiên âm, así como modelos de filtrado de nombres propios (LAC 2.1.2 de Baidu, un modelo NER derivado de hfl/rbt4 y una tabla de nombres japoneses).

El repositorio agrega contenido procedente de tres repositorios anteriores del mismo autor, replicado byte a byte (verificado con sha256), y lo organiza en directorios por tipo de recurso. Las etiquetas de pipeline lo clasifican como `text-to-speech`, los idiomas declarados son vietnamita, chino, inglés y japonés, y los metadatos del Hub reportan 39.750.594 parámetros en los pesos almacenados, con un tamaño total de repositorio de 3,4 GB.

Su relevancia es logística más que algorítmica: concentra en una sola revisión todo lo que necesita el cliente FreeBook (descarga vía `resolve/<revision>/<ruta>`, fijado de commits con sha256 e integración mediante CI con Trusted Publisher/OIDC), y deja explícita la licencia de cada componente, varios de ellos restringidos a uso no comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (repositorio agregador de múltiples artefactos: modelos TTS, modelos de etiquetado de nombres, diccionarios y audios) |
| Parámetros totales | 39.750.594 según los metadatos del Hub sobre los pesos almacenados |
| Parámetros activos | No aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible; el repositorio contiene formatos Core ML, ONNX y GGUF, entre otros artefactos |
| Idiomas soportados | vietnamita (vi), chino (zh), inglés (en), japonés (ja) |
| Licencia | `other`; cada componente conserva su licencia de origen (Apache-2.0, MIT, CC BY 4.0, CC0 1.0 y CC BY-NC 4.0) |
| Formato de pesos | Core ML, ONNX y GGUF; además ficheros JSON, plist, TXT y sumas sha256 |

## Arquitectura y entrenamiento

TangCongCacData no describe el entrenamiento de un modelo propio. Es un contenedor curado de artefactos heterogéneos con un esquema de directorios documentado: `tts/nghitts/`, `tts/vieneu/` (variantes `common/`, `nano/`, `nano-coreml/`, `nano-static/` y `turbo/`), `tts/vtts/`, `tts/vipocket/`, `tts/donglao/`, `tts/music/`, `translate/`, y `name-filter/` con `lac/`, `ner/` y `NameFilterJapaneseNames.json`. Cada subdirectorio incluye su propio README con procedencia, licencia y, en varios casos, fichero `SHA256SUMS`.

Los componentes incorporan modelos de terceros: NghiTTS de nghimestudio, VieNeu-TTS y sea-g2p de Phạm Nguyễn Ngọc Bảo, vtts de tuanpmt, ViPocket-TTS de HoaPham98, DongLao-TTS de DongLaoAI, LAC 2.1.2 de Baidu y un ajuste adicional sobre `hfl/rbt4` de HFL. Una voz concreta (Ngọc Huyền) fue entrenada por FreeBook a partir del dataset `pnnbao-ump/ngochuyen_voice`. El repositorio detalla la composición de datos, la licencia y la suma sha256 de cada artefacto, y describe que la aplicación fija commits concretos para las dependencias críticas (VieNeu, Core ML, voces vtts, LAC, modelo predictor de nombres latinos y tabla de nombres japoneses) mientras usa `main` para NghiTTS, diccionarios y reglas de traducción.

La integración operativa se realiza por CI (`vieneu-nano-static.yml` del repositorio `buudvh/FreeBook`), que actualiza `tts/vieneu/nano-static/`, `tts/music/` y las notas de atribución mediante un Trusted Publisher con OIDC.

## Capacidades

- Contenido listo para descarga por una aplicación de lectura: modelos TTS y perfiles de voz en vietnamita, diccionarios de traducción chino-vietnamita y de transliteración (VietPhrase, Phiên âm), y reglas de traducción rápida.
- Modelos de reconocimiento y filtrado de nombres propios, incluyendo el modelo LAC 2.1.2 reformateado con un fichero `translit_latin.json` para predecir nombres latinos y un modelo NER derivado de `hfl/rbt4`.
- Tabla de nombres japoneses (`NameFilterJapaneseNames.json`) destinada al interruptor de "prioridad a nombres japoneses" de la aplicación.
- Soportes de modelizado múltiple: versiones Core ML y ONNX orientadas a ejecución local en dispositivos Apple / móviles, además de GGUF.
- Biblioteca de 77 pistas de música y ambientes de fondo.
- Conjunto de recursos de pronunciación: acrónimos, palabras no vietnamitas y transcripción de japonés.

## Casos de uso

- Lectura por voz de novelas en vietnamita: la aplicación descarga los modelos TTS (NghiTTS, VieNeu-TTS, vtts, ViPocket, DongLao) y las voces desde este repositorio y las ejecuta localmente para narrar texto sin depender de servicios en la nube.
- Traducción china-vietnamita de novelas por reglas: `translate/vietpharse.txt`, `phienam.txt`, `pronouns.txt` y `QuickTranslateRules.txt` alimentan el traductor de la aplicación para preservar nombres y términos con consistencia entre capítulos.
- Filtrado automatizado de nombres propios: `name-filter/lac/` y `name-filter/ner/` identifican y normalizan entidades de personas o lugares en el texto de entrada antes de la traducción o de la síntesis de voz.
- Normalización de nombres japoneses: `NameFilterJapaneseNames.json` permite aplicar una política de prioridad a nombres de origen japonés en las lecturas traducidas del chino.
- Generación de ambientes y música de fondo durante la lectura: las 77 pistas de `tts/music/` se seleccionan y reproducen según el contexto narrativo o el estado de la aplicación.
- Despliegue de TTS local en iOS o macOS: las variantes `nano-coreml` y `nano-static` permiten empaquetar modelos Core ML y actualizarlos desde el Hub con comprobación de sha256 y fijado de revisión.
- Pipeline CI de distribución de recursos: el flujo con OIDC de `buudvh/FreeBook` publica variantes TTS y notas de atribución en el repositorio, de modo que las versiones de la aplicación descargan contenido alineado con cada commit.
- Auditoría de licencias de terceros: el repositorio reúne las licencias por carpeta, lo que facilita el inventario legal de componentes en la aplicación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio agrupa modelos de tamaño heterogéneo y las arquitecturas concretas de cada uno no constan en los metadatos; los artefactos Core ML y ONNX están orientados a dispositivos Apple y clientes móviles, mientras los GGUF permiten ejecución en CPU o GPU según el gestor de inferencia.
- GPU recomendadas: no disponibles. La biblioteca incluye formatos optimizados para hardware Apple (Core ML) y para ejecución portable (ONNX, GGUF), por lo que la elección depende del submodelo requerido.
- Compatibilidad con GPU de consumo: no disponible; las variantes `nano` y `nano-coreml` se destinan a las versiones de la aplicación en dispositivos personales, con el detalle de rendimiento no documentado.
- Opciones de despliegue: descarga por HTTP desde `https://huggingface.co/raikiri1498/TangCongCacData/resolve/<revision>/<ruta>`; ejecución local mediante Core ML (en macOS/iOS), ONNX Runtime y llama.cpp u otros cargadores GGUF según el submodelo. No se documentan despliegues específicos con vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles.
- Almacenamiento: el repositorio completo ocupa 3,4 GB; la aplicación descarga solo los ficheros necesarios.
- Integridad: los artefactos fijados incluyen sha256 y tamaño, lo que permite validación en el cliente.

## Comparativa con modelos similares

No se dispone de comparativas directas: TangCongCacData es un paquete de recursos de aplicación y no un modelo aislado. La siguiente tabla resume los componentes citados en la model card y su licencia:

| Componente | Origen | Licencia |
|---|---|---|
| NghiTTS | nghimestudio | Apache-2.0 |
| VieNeu-TTS v3 y sea-g2p | Phạm Nguyễn Ngọc Bảo | Apache-2.0 |
| vtts (voz Ngọc Huyền) | tuanpmt / FreeBook sobre `pnnbao-ump/ngochuyen_voice` | Apache-2.0 / CC BY-NC 4.0 |
| ViPocket-TTS | HoaPham98 | CC BY-NC 4.0 |
| DongLao-TTS | DongLaoAI | MIT |
| LAC 2.1.2 | Baidu | Apache-2.0 |
| NER (`hfl/rbt4` ajustado) | HFL / FreeBook | Apache-2.0 |
| Música de fondo | Kevin MacLeod y autores en Freesound | CC BY 4.0 / CC0 1.0 |

Para comparativa de rendimiento con modelos TTS o de etiquetado externos no se han publicado datos en la información disponible.

## Limitaciones y advertencias

- No es un modelo unitario entrenado desde cero: es un repositorio de recursos con dependencias de terceros, por lo que su calidad funcional depende de cada componente individual.
- La licencia global es `other`, con restricciones específicas: las voces derivadas de datasets `ngochuyen_voice` y ViPocket-TTS están marcadas CC BY-NC 4.0 y solo pueden usarse en contextos no comerciales.
- La licencia de los diccionarios `translate/` (VietPhrase, pronunciación Han-Viet, pronombres y reglas rápidas) figura como no determinada en la model card original, lo que añade incertidumbre para uso comercial.
- El uso de la tabla de nombres japoneses arrastra la licencia de mecab-ipadic (Nara Institute of Science and Technology), que debe respetarse.
- Los modelos etiquetados como TTS pueden presentar limitaciones de idioma, cantidad y calidad de voces, y sesgos derivados de los datasets de entrenamiento; no constan evaluaciones.
- La cobertura lingüística se limita a los idiomas declarados (vi, zh, en, ja); no hay soporte documentado para otros.
- No se documentan criterios de validación de calidad, latencia ni huella de memoria por componente; para producción conviene validar cada artefacto por separado.
- El repositorio fija algunas dependencias por revisión y usa `main` para otras, lo que puede hacer que distintas versiones de la aplicación consuman contenidos desincronizados si no se actualizan las referencias.
- No se documenta el impacto de la arquitectura de cada submodelo, por lo que las estimaciones de recursos deben calcularse por componente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/raikiri1498/TangCongCacData
- Repositorios de origen citados:
  - https://huggingface.co/raikiri1498/nghitts
  - https://huggingface.co/raikiri1498/VieNeu-TTS
  - https://huggingface.co/datasets/raikiri1498/vietpharse
- Proyectos de terceros citados:
  - https://github.com/nghimestudio/nghitts
  - https://github.com/pnnbao97/VieNeu-TTS
  - https://github.com/pnnbao97/sea-g2p
  - https://github.com/tuanpmt/vtts
  - https://huggingface.co/datasets/pnnbao-ump/ngochuyen_voice
  - https://huggingface.co/mahpaoh/ViPocket-TTS-v2
  - https://github.com/DongLaoAI/donglao-tts
  - https://github.com/baidu/lac
  - https://huggingface.co/hfl/rbt4
  - https://incompetech.com (Kevin MacLeod, música de fondo)
