# vsmirn0v/gigaam-v4-coreml-int8

## Resumen

`vsmirn0v/gigaam-v4-coreml-int8` es una conversión a Core ML del modelo de reconocimiento automático del habla GigaAM v4, originalmente desarrollado por Salute Developers (Sber) y adaptado aquí por el usuario vsmirn0v para su ejecución en el Apple Neural Engine. Se trata de un encoder cuantizado en INT8 con esquema W8A16 (pesos de 8 bits, activaciones de 16 bits) acompañado de los pesos del frontend y la cabeza RNN-T en formato JSON y binarios float32.

El paquete está pensado para inferencia en dispositivo (on-device) en hardware Apple, con soporte para ruso e inglés y puntuación automática. Su relevancia radica en que permite ejecutar un modelo ASR de calidad en Mac, iPhone o iPad sin depender de la nube, manteniendo un tamaño de repositorio muy reducido (0,2 GB) gracias a la cuantización.

La información pública disponible es muy limitada: el repositorio tiene 0 descargas y 0 likes, y la model card solo detalla la lista de ficheros. No se publican detalles de arquitectura interna, datos de entrenamiento ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder + frontend + cabeza RNN-T (según nomenclatura de ficheros: `encoder-1024/stage-00`, `runtime.json`, `window.f32`, `mel.f32`, `e2e.f32`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR, ventana de audio no especificada) |
| Tipos de cuantizacion | INT8 W8A16 (pesos 8 bits, activaciones 16 bits) |
| Idiomas soportados | ruso (ru), inglés (en) |
| Licencia | MIT |
| Formato de pesos | Core ML (`.mlpackage`, `model.mlmodel`, `weight.bin`) + JSON y binarios float32 (`runtime.json`, `window.f32`, `mel.f32`, `e2e.f32`) |

## Arquitectura y entrenamiento

La model card indica que el paquete contiene un encoder Core ML cuantizado en INT8 W8A16 (`encoder-1024/stage-00.mlpackage`) y los pesos del frontend y la cabeza RNN-T (`runtime.json`, `window.f32`, `mel.f32`, `e2e.f32`), derivados de GigaAM v4 (`salute-developers/GigaAM` / `ilsvls/gigaam-v4-coreml`). La nomenclatura "encoder-1024" sugiere una dimensión de modelo de 1024, pero no se confirma en la información disponible.

No se proporcionan datos sobre el número de tokens de entrenamiento, composición del dataset, técnicas de alineación (RLHF/DPO) ni innovaciones técnicas específicas más allá de la cuantización W8A16 y la compilación para Apple Neural Engine. El modelo original GigaAM v4 es un sistema ASR con puntuación; esta conversión preserva esa funcionalidad.

## Capacidades

- Reconocimiento automático del habla (ASR) en ruso e inglés.
- Puntuación automática de la transcripción (según la model card: "speech recognition with punctuation").
- Ejecución on-device en Apple Neural Engine (ANE).
- Inferencia cuantizada INT8 W8A16 para reducir huella de memoria y acelerar en hardware Apple.
- No se documentan capacidades de tool calling, agentes, visión, audio más allá de ASR, ni modo de razonamiento.

## Casos de uso

- Transcripción de reuniones en local en Mac: el modelo puede procesar audio en ruso o inglés sin enviar datos a la nube, aprovechando el Apple Neural Engine para mantener la privacidad y reducir latencia.
- Subtitulado en tiempo real en aplicaciones iOS/macOS: al estar compilado como Core ML, se integra en apps nativas y permite generar subtítulos con puntuación sobre audio capturado por el micrófono.
- Dictado por voz en productos Apple: integración en apps de productividad para convertir voz en texto en ruso e inglés con puntuación automática, sin coste de API externa.
- Archivado y búsqueda de grabaciones: transcripción por lotes de grabaciones históricas en dispositivos Apple para indexar contenido y habilitar búsqueda textual.
- Accesibilidad: generación de transcripciones para personas con discapacidad auditiva en apps nativas, con inferencia local que no requiere conectividad.
- Procesamiento de audio confidencial (sanitario, legal): al ejecutarse on-device, evita el envío de grabaciones sensibles a servidores externos, cumpliendo requisitos de privacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: no disponible con precisión; el repositorio ocupa 0,2 GB, por lo que la huella en memoria del encoder INT8 W8A16 más los ficheros float32 del frontend/cabeza debería ser del orden de cientos de MB, aunque no se confirma.
- GPU recomendadas: hardware Apple con Neural Engine (Apple Silicon: series M1, M2, M3, M4; chips A-series recientes en iPhone/iPad). No está pensado para GPU NVIDIA/AMD.
- Cabe en hardware consumer: sí, en equipos Apple con Apple Silicon o chips A recientes; no aplica a GPU de escritorio convencionales.
- Opciones de despliegue: Core ML / Apple Neural Engine (`.mlpackage`); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este formato).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/ventana | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| vsmirn0v/gigaam-v4-coreml-int8 | no disponible | no disponible | ru, en | MIT | Core ML (INT8 W8A16) | Conversión on-device para ANE |
| ilsvls/gigaam-v4-coreml | no disponible | no disponible | ru, en | no disponible en esta ficha | Core ML | Fuente declarada de esta conversión |
| salute-developers/GigaAM | no disponible | no disponible | ru (principal) | no disponible en esta ficha | no disponible | Modelo original de Salute Developers |

No se dispone de datos suficientes para comparar parámetros, contexto ni rendimiento con alternativas como Whisper de OpenAI; la información proporcionada no incluye esas métricas.

## Limitaciones y advertencias

- Información muy escasa: la model card no documenta arquitectura detallada, datos de entrenamiento ni evaluación, lo que dificulta validar su calidad en producción.
- Solo soporta ruso e inglés; no se garantiza cobertura de otros idiomas.
- Repositorio sin tracción (0 descargas, 0 likes) y creado/actualizado en la misma fecha, lo que sugiere una conversión reciente y poco validada por la comunidad.
- Riesgo de errores de transcripción y alucinación en audio ruidoso o con acentos no representados en el entrenamiento original.
- Dependencia de hardware Apple con Neural Engine; no es portable a otras plataformas sin reconversión.
- La licencia MIT permite uso comercial, pero el modelo original GigaAM puede tener condiciones adicionales que no se detallan aquí; conviene verificar la licencia de `salute-developers/GigaAM` antes de uso comercial.
- La cuantización INT8 W8A16 puede degradar ligeramente la precisión respecto al modelo en punto flotante original; no se publican métricas de esa degradación.

## Enlaces

- Hugging Face: https://huggingface.co/vsmirn0v/gigaam-v4-coreml-int8
- Modelo original GigaAM (Salute Developers): https://huggingface.co/salute-developers/GigaAM
- Conversión Core ML de referencia: https://huggingface.co/ilsvls/gigaam-v4-coreml
