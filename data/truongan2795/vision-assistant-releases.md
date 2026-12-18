# truongan2795/vision-assistant-releases

## Resumen

Vision Assistant Releases es un repositorio de distribucion OTA (over-the-air) firmado que empaqueta un conjunto de seis modelos y sus runtimes para una aplicacion Android de asistencia visual offline (`com.visionassistant`, `arm64-v8a`, alineacion de pagina ELF de 16 KB). El autor es el usuario de Hugging Face `truongan2795` y el repositorio esta licenciado bajo Apache 2.0. No es un modelo unico, sino un bundle de modelos especializados: un VLM de ~4.000 millones de parametros (`qwen3vl-4b`, con 4.022.468.096 parametros segun metadatos del Hub), dos detectores YOLO (`yolo11s-vietnam82` y `yoloe-11s`), un detector y clasificador de billetes de dong vietnamita (`vnd-banknote-fusion`), un modelo de reconocimiento de voz en vietnamita (`moonshine-tiny-vi`) y un modelo de sintesis de voz (`piper-vie`).

Su relevancia radica en la arquitectura de inferencia en dispositivo con triple nivel de respaldo sobre hardware Qualcomm. El nivel 1 usa QNN/GenieX sobre Hexagon HTP (objetivos `v73`, `v75`, `v79`, `v81`), el nivel 2 usa DLC de QNN y el nivel 3 un respaldo portable con ONNX Runtime o llama.cpp. El repositorio ocupa 19,1 GB e incluye manifiestos firmados con Ed25519 y digests SHA-256 fijados para cada archivo, lo que permite verificar la integridad de cada entrega.

El caso de uso principal es una aplicacion movil de asistencia para personas con discapacidad visual en Vietnam, con soporte de escena, VQA, OCR, reconocimiento de senales de trafico, deteccion de billetes y voz bidireccional, todo sin conexion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM transformer (Qwen3-VL 4B) mas detectores YOLO11s/YOLOE-11s, detector/clasificador de billetes, STT Moonshine-tiny y TTS VITS (Piper) |
| Parametros totales | 4.022.468.096 (pesos completos del bundle segun metadatos del Hub); por modelo individual no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M y Q8_0 (mmproj GGUF) para el VLM; DLC/ONNX binarios para el resto |
| Idiomas soportados | vietnamita (STT/TTS y reconocimiento de senales); idiomas del VLM no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF, ONNX, QNN DLC, QNN HTP context binary, skels Hexagon |

## Arquitectura y entrenamiento

El bundle combina varias familias de modelos. El componente principal es `qwen3vl-4b`, un modelo de lenguaje y vision de ~4.000 millones de parametros que actua como cerebro para descripcion de escena, VQA, OCR y una compuerta de deteccion de billetes extranjeros ("Foreign Banknote Gate"). Se ejecuta en tres niveles: `geniex_qairt_vlm` sobre HTP (Snapdragon 8 Gen 2/3/Elite/Elite Gen 5), y como respaldo portable `llamacpp_mtmd` con pesos GGUF `Q4_K_M` y proyector multimodal `Q8_0`.

Los demas componentes son modelos especializados de vision y audio: `yolo11s-vietnam82` (deteccion de 82 clases de senales de trafico vietnamitas), `yoloe-11s` (buscador de objetos de vocabulario abierto con 365 clases de Objects365), `vnd-banknote-fusion` (detector y clasificador de 10 clases de billetes de dong vietnamita con proteccion anti-falsificacion), `moonshine-tiny-vi` (STT offline en vietnamita con frontend, encoder y decoder) y `piper-vie` (TTS VITS en vietnamita con datos de fonemas `espeak-ng`). La linea de herramientas declarada es QAIRT 2.50.0, GenieX 0.10.0, ONNX Runtime 1.32.0, llama.cpp `32da68d`, `espeak-ng` `ee9fa7c` y Android NDK 30.0.16248370. No hay informacion sobre el dataset de entrenamiento, el numero de tokens ni si se aplico RLHF o DPO.

## Capacidades

- Descripcion de escena y respuesta visual a preguntas (VQA) mediante el VLM `qwen3vl-4b`.
- OCR sobre imagenes capturadas por la camara.
- Deteccion de objetos de vocabulario abierto (365 clases de Objects365) con `yoloe-11s`.
- Reconocimiento de 82 clases de senales de trafico vietnamitas.
- Deteccion, conteo y clasificacion de billetes de dong vietnamita con compuerta anti-falsificacion.
- Reconocimiento de voz offline en vietnamita (`moonshine-tiny-vi`).
- Sintesis de voz offline en vietnamita (`piper-vie`, VITS con `espeak-ng`).
- Ejecucion completamente en dispositivo con triple nivel de respaldo (HTP, DLC, ONNX/llama.cpp).
- Soporte de verificacion criptografica de actualizaciones OTA mediante firma Ed25519 y digests SHA-256.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso en la informacion disponible.

## Casos de uso

- Asistencia visual para personas ciegas o con baja vision: la aplicacion captura imagenes de la camara y el VLM `qwen3vl-4b` genera descripciones de escena y respuestas a preguntas, todo offline en el telefono.
- Lectura de texto en entornos cotidianos: el OCR del VLM permite leer carteles, menus o etiquetas sin conexion, util en zonas con cobertura limitada.
- Navegacion urbana con reconocimiento de senales: `yolo11s-vietnam82` identifica 82 clases de senales de trafico vietnamitas en tiempo real y el TTS `piper-vie` las anuncia por voz.
- Localizacion de objetos por voz: el usuario dicta un objeto en vietnamita, `moonshine-tiny-vi` transcribe la peticion y `yoloe-11s` lo busca entre 365 clases, con respuesta hablada.
- Accesibilidad financiera: `vnd-banknote-fusion` cuenta billetes de dong vietnamita y aplica una compuerta anti-falsificacion, util para personas con discapacidad visual en transacciones en efectivo.
- Interaccion conversacional manos libres: la combinacion STT + VLM + TTS permite un asistente por voz completamente offline en vietnamita.
- Despliegue en flotas Android gestionadas: el formato de releases firmados con Ed25519 y SHA-256 permite distribuir actualizaciones de modelos de forma verificable en dispositivos corporativos o institucionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Dispositivos objetivo: Android `arm64-v8a` con alineacion de pagina ELF de 16 KB.
- Aceleracion principal: Hexagon HTP en Qualcomm Snapdragon 8 Gen 2 (`htp-v73-sm8550`, S23), 8 Gen 3 (`htp-v75-sm8650`, S24), 8 Elite (`htp-v79-sm8750`, S25) y 8 Elite Gen 5 (`htp-v81-sm8850`).
- Nivel de respaldo portable: ONNX Runtime 1.32.0 y llama.cpp `32da68d`, lo que permite ejecucion en CPU sin aceleracion HTP.
- VRAM o memoria estimada: no disponible. El repositorio completo ocupa 19,1 GB, aunque el conjunto descargado en dispositivo puede ser menor segun el nivel seleccionado.
- No se documenta despliegue en GPU de escritorio (A100, H100, RTX 4090) ni en servidores; el diseno es exclusivamente edge/Android.
- Opciones de despliegue: GenieX con QAIRT 2.50.0 sobre HTP, QNN DLC, ONNX Runtime y llama.cpp con GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vision Assistant Releases (este bundle) | ~4,02 B (pesos totales) | no disponible | Bundle multimodal edge Android con 6 modelos | Apache 2.0 | Hugging Face (808 descargas) |
| Qwen3-VL 4B (modelo base del VLM) | ~4 B | no disponible en esta ficha | VLM generalista | Apache 2.0 (segun el modelo base) | Hugging Face |
| Moonshine Tiny (modelo base del STT) | no disponible | no disponible | STT en ingles y otros idiomas | MIT (segun el modelo base) | Hugging Face |

La comparativa directa con otros bundles edge es limitada porque este repositorio integra modelos especializados para el mercado vietnamita y una capa de distribucion OTA firmada que no suele acompanar a los modelos base individuales.

## Limitaciones y advertencias

- El bundle esta disenado para Android `arm64-v8a` con alineacion de pagina de 16 KB; no es directamente portable a otras plataformas sin adaptacion.
- El mejor rendimiento depende de hardware Qualcomm con Hexagon HTP; en dispositivos sin HTP se degrada al respaldo ONNX/llama.cpp, con mayor latencia y consumo.
- Los modelos especializados estan orientados al contexto vietnamita (senales de trafico, billetes de dong, STT/TTS en vietnamita); su utilidad fuera de Vietnam es limitada.
- No hay informacion sobre sesgos, tasas de alucinacion del VLM ni evaluaciones de precision de los detectores.
- No se documenta la longitud de contexto del VLM, lo que impide planificar conversaciones largas.
- La licencia Apache 2.0 permite uso comercial, pero los modelos base incluidos (Qwen3-VL, Moonshine, Piper, YOLO) pueden tener sus propias condiciones; conviene verificar cada componente.
- El repositorio tiene solo 1 like y 808 descargas; la madurez y el soporte de la comunidad son limitados.
- La verificacion de integridad depende de la clave publica Ed25519 del autor; si se pierde o compromete, la cadena de confianza OTA se rompe.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/truongan2795/vision-assistant-releases
- Manifiesto de catalogo: `manifests/app-v1.0.0/catalog.json` (dentro del repositorio)
- Canal estable: `channels/stable.json` (dentro del repositorio)
- Canal beta: `channels/beta.json` (dentro del repositorio)
