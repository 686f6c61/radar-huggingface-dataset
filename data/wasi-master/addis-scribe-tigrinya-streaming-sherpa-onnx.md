# wasi-master/addis-scribe-tigrinya-streaming-sherpa-onnx

## Resumen

`wasi-master/addis-scribe-tigrinya-streaming-sherpa-onnx` es una exportación al formato sherpa-onnx del modelo de reconocimiento automático del habla (ASR) en streaming `addisai/addis-scribe-tigrinya-streaming`, desarrollado por Addis AI y orientado al idioma tigriña. El artefacto convierte el modelo original en un paquete ONNX listo para inferencia en local mediante la librería sherpa-onnx, con cuantización int8 y una ventana de chunk de 320 ms, pensado para teclados y aplicaciones de dictado offline (en concreto, WM Keyboard).

La relevancia de esta ficha radica en que el tigriña es un idioma con muy pocos recursos en el ecosistema ASR open source, y esta exportación permite ejecutar reconocimiento de voz en streaming sin conexión ni GPU dedicada, lo que facilita su integración en aplicaciones de escritorio y móviles. El repositorio ocupa 1,3 GB y se distribuye bajo la licencia OpenMDW 1.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de Addis AI; exportado con el exportador Nemotron 3.5 de sherpa-onnx) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (ventana de chunk de 320 ms en streaming) |
| Tipos de cuantizacion | int8 |
| Idiomas soportados | tigriña (implícito en el nombre y el prompt del modelo; no se detalla lista oficial) |
| Licencia | OpenMDW 1.1 (campo `license: other`, `license_name: openmdw-1.1`) |
| Formato de pesos | ONNX (paquete sherpa-onnx) |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna del modelo base `addisai/addis-scribe-tigrinya-streaming` en la información proporcionada. Se sabe que el autor original del entrenamiento es Addis AI y que la exportación se realizó con el exportador Nemotron 3.5 de sherpa-onnx, lo que sugiere una arquitectura de tipo encoder-decoder o encoder con decoder de streaming compatible con dicho exportador, pero no se confirma en la documentación disponible.

El modelo se exportó en un chunk de 320 ms y cuantización int8, con el prompt propio del modelo (índice 49) configurado como `auto_prompt_id` del encoder, de modo que no es necesario especificar el idioma en cada stream. No hay información sobre número de tokens de entrenamiento, composición del dataset, ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Reconocimiento automático del habla en streaming para tigriña, con latencia de chunk de 320 ms.
- Inferencia offline mediante sherpa-onnx, sin necesidad de conexión a red ni de GPU dedicada.
- Gestión automática del idioma mediante el prompt interno del encoder (`auto_prompt_id`), sin configuración manual por stream.
- Compatibilidad con el ecosistema sherpa-onnx, lo que permite integrarlo en aplicaciones de escritorio y móviles.
- No se documentan capacidades de traducción, diarización, puntuación, tool calling ni agentes.

## Casos de uso

- Dictado por voz offline en teclados móviles y de escritorio: el modelo está pensado para WM Keyboard y su modo Offline Sherpa, permitiendo transcripción en tiempo real sin conexión gracias al chunk de 320 ms y a la cuantización int8.
- Subtitulado y transcripción de audio en tigriña en entornos sin internet: adecuado para grabaciones de reuniones, entrevistas o material educativo que deban procesarse localmente por privacidad.
- Aplicaciones de accesibilidad para hablantes de tigriña: entrada de texto por voz en sistemas operativos o aplicaciones que no ofrecen soporte nativo para este idioma.
- Procesamiento de audio en dispositivos de borde (edge): el formato ONNX int8 y la librería sherpa-onnx permiten ejecución en Raspberry Pi, portátiles sin GPU o móviles.
- Integración en pipelines de transcripción por lotes: al ser un paquete sherpa-onnx, puede invocarse desde scripts para transcribir archivos de audio en tigriña de forma reproducible.
- Prototipado de asistentes de voz para comunidades tigriña: sirve como componente ASR en un pipeline mayor (ASR + LLM + TTS) ejecutado íntegramente en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el repositorio ocupa 1,3 GB en disco y la cuantización int8 reduce el consumo frente al modelo base, pero no se indica el tamaño exacto en memoria.
- GPU recomendadas: no disponible; el modelo está orientado a inferencia CPU mediante sherpa-onnx.
- Compatibilidad con GPU de consumo: no confirmada; el formato ONNX y sherpa-onnx están diseñados para ejecución en CPU, por lo que no se requiere GPU.
- Opciones de despliegue: sherpa-onnx (librería principal), con soporte en aplicaciones de escritorio y móviles; no se documentan otros runtimes como vLLM, llama.cpp o TGI (no aplicables a ASR ONNX).
- Latencia y throughput: no disponibles; el chunk de 320 ms define la granularidad temporal del streaming.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de ASR en tigriña en la documentación proporcionada. Como referencia estructural, el modelo base `addisai/addis-scribe-tigrinya-streaming` es el único punto de comparación directo conocido, pero no se ofrecen métricas ni especificaciones detalladas de ninguno de los dos.

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| wasi-master/addis-scribe-tigrinya-streaming-sherpa-onnx | no disponible | chunk 320 ms | OpenMDW 1.1 | ONNX (sherpa-onnx) | Hugging Face |
| addisai/addis-scribe-tigrinya-streaming | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Otros modelos ASR en tigriña | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No se documentan sesgos conocidos del modelo; al ser un modelo específico de tigriña, su cobertura lingüística fuera de ese idioma es previsiblemente nula.
- Riesgo de alucinación en ASR: no se han publicado tasas de error (WER/CER) ni evaluaciones de robustez frente a ruido o acentos.
- Limitación de idioma: el prompt interno está fijado al idioma del modelo, por lo que no se espera soporte multilingüe.
- Restricciones de licencia: OpenMDW 1.1 es una licencia con términos específicos; debe revisarse el archivo LICENSE del repositorio antes de uso comercial.
- Caveat de producción: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.
- La exportación está vinculada a una revisión concreta del modelo base (`da29ac74411a68ee5fb0ccc9350bf176252c3b08`); cambios en el modelo base no se reflejarán automáticamente.
- No se especifica el hardware mínimo ni el rendimiento esperado, lo que dificulta planificar despliegues.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/wasi-master/addis-scribe-tigrinya-streaming-sherpa-onnx
- Modelo base: https://huggingface.co/addisai/addis-scribe-tigrinya-streaming
- Librería sherpa-onnx: no se proporciona enlace en la información disponible.
