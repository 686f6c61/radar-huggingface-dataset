# ZETIC-ai/d1-2B-IQ9

## Resumen

d1-2B-IQ9 es un paquete de inferencia del modelo LiquidAI/d1-2B, empaquetado por ZETIC para ejecutarse en la NPU Hexagon del SoC Qualcomm Dragonwing IQ9 (QCS9075). No se trata de un modelo nuevo entrenado desde cero, sino de una conversión cuantizada (pesos de 8 bits para el modelo de lenguaje y el codificador de visión) del checkpoint original de Liquid AI, distribuida en formato propietario `.ztc` y ejecutada mediante el ixian Hexagon SDK de ZETIC. El modelo base d1-2B es un modelo de decisión de Liquid AI: en lugar de generar texto libre, responde en una sola pasada a un conjunto de preguntas estructuradas sobre una entrada (sí/no con probabilidad, elección entre opciones, puntuación en una escala).

La relevancia de este paquete es la ejecución totalmente on-device sobre hardware edge: la NPU Hexagon del Dragonwing IQ9, sin GPU ni servidor. El paquete admite una pasada de decisión de hasta 2.048 filas, que incluyen la entrada, sus medios y hasta 16 preguntas simultáneas. Existen dos variantes: `d1-2B.ztc`, que usa ambas NSPs del SoC, y `d1-2B-1nsp.ztc`, que usa una sola NSP y deja la otra libre.

El interés práctico está en pipelines de clasificación y enrutamiento de baja latencia (tickets de soporte, triaje de imágenes, decisiones estructuradas) donde no se quiere generar texto ni depender de la nube. La licencia es la LFM Open License v1.0 de Liquid AI, con las restricciones que esta impone.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base LiquidAI/d1-2B (arquitectura exacta no disponible en la informacion proporcionada); paquete de inferencia para NPU Hexagon |
| Parametros totales | 2B (segun el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 2.048 filas por pasada de decisión (entrada + medios + hasta 16 preguntas); solicitudes más largas devuelven `Status::ContextExceeded` |
| Tipos de cuantizacion | Pesos del modelo de lenguaje en 8 bits; codificador de visión en 8 bits; empaquetado propietario `.ztc` |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (Liquid AI) |
| Formato de pesos | `.ztc` (paquete propietario con pesos, tokenizador, configuraciones y checksums); no safetensors ni GGUF |

## Arquitectura y entrenamiento

El paquete deriva del checkpoint LiquidAI/d1-2B en la revisión `cfe5760ff5d5998f91d9ac56bd4b2dbd96996d41`. ZETIC ha convertido dicho checkpoint a un formato propietario ejecutable sobre la NPU Hexagon: los pesos del modelo de lenguaje y del codificador de visión se cuantizan a 8 bits y se empaquetan junto con el tokenizador, las configuraciones y los checksums en un único fichero `.ztc`. El SDK ixian lee el paquete en su sitio, sin extraerlo.

No se dispone de información sobre la arquitectura interna del modelo base (tipo de transformer, mecanismos de atención, datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO) en la información proporcionada. La innovación destacable del paquete es el modo de decisión: todas las preguntas sobre una misma entrada se resuelven en una única pasada por la NPU, hasta 16 preguntas por pasada, con salidas tipadas (probabilidad de sí, elección de una lista, puntuación en una escala). Las imágenes se recortan al límite de píxeles del paquete y se procesan como lo hace el procesador de Hugging Face; cada imagen ocupa 256 filas de la pasada. No se admite vídeo (`Status::Unsupported`).

## Capacidades

- Decisión estructurada sobre texto e imágenes: respuestas sí/no con probabilidad, elección entre opciones y puntuación en una escala definida por el usuario.
- Procesamiento multimodal de entrada: texto e imágenes de cualquier tamaño (PNG, JPEG, BMP, GIF, PPM, o píxeles RGB/RGBA de 8 bits en memoria).
- Resolución de hasta 16 preguntas por pasada de NPU sobre una misma entrada.
- Ejecución on-device en la NPU Hexagon del Dragonwing IQ9, con opción de usar una o ambas NSPs.
- Verificación de integridad del paquete mediante checksums (`info --verify`).
- No genera texto libre: la salida es siempre un conjunto de decisiones tipadas.
- No soporta vídeo.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling, agentes y razonamiento multi-paso: no disponibles en la información proporcionada.

## Casos de uso

- Triaje de tickets de soporte: el ejemplo oficial del SDK evalúa un ticket para decidir si procede reembolso (sí/no con probabilidad), qué equipo debe gestionarlo (elección entre facturación y envíos) y su urgencia (puntuación baja/media/alta), todo en una pasada.
- Enrutamiento de correo o formularios entrantes: clasificar cada mensaje en un departamento mediante preguntas de elección, con la ventaja de resolver varias decisiones simultáneas sobre el mismo texto.
- Moderación de contenido con imagen y texto: combinar una imagen y su pie de texto para decidir con preguntas de sí/no si el contenido cumple las políticas, aprovechando el codificador de visión del paquete.
- Control de calidad visual en línea de producción: dado un frame o una foto, decidir si la pieza presenta defectos (sí/no) y su severidad (escala), ejecutándose en la NPU del dispositivo sin enviar imágenes a la nube.
- Clasificación de documentos escaneados: extraer decisiones sobre tipo de documento, presencia de firma o campos obligatorios mediante preguntas estructuradas, con la ventaja de privacidad del procesamiento local.
- Automatización de decisiones en dispositivos de campo: en equipos con Qualcomm Linux y Dragonwing IQ9, integrar decisiones de negocio en tiempo real mediante la API C++ `Decision` (`zetic_decision.h`), con la opción de reservar una NSP para otras cargas.

## Benchmarks y rendimiento

Los únicos datos publicados en la información proporcionada corresponden a la validación del paquete por ZETIC (SDK 0.4.0, 27-11-2026) sobre 181 preguntas de prueba con peticiones de texto e imagen:

| Metrica | d1-2B.ztc (ambas NSPs) | Modelo original |
|---|---|---|
| Respuestas principales idénticas al modelo original | 181 / 181 | referencia |
| Respuestas correctas | 137 / 181 | 137 / 181 |

`d1-2B-1nsp.ztc` ofrece las mismas respuestas que la variante de dos NSPs. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ni datos de latencia o throughput.

## Requisitos de hardware

- Hardware objetivo exclusivo: Qualcomm Dragonwing IQ9 (QCS9075) con NPU Hexagon, sobre Qualcomm Linux (linux-arm64). No se ejecuta en GPU ni en CPU convencional.
- VRAM: no aplica; el paquete ocupa 2,21 GB en almacenamiento (`d1-2B.ztc` y `d1-2B-1nsp.ztc` tienen el mismo tamaño).
- GPU recomendadas: no aplica; el paquete no soporta GPU.
- Consumer GPU: no; requiere el SoC Dragonwing IQ9.
- Despliegue: ixian Hexagon SDK 0.4.0 o superior (biblioteca, cabeceras, herramientas de línea de comandos y biblioteca DSP Hexagon), distribuido por separado en GitHub. Los SDK anteriores no pueden leer los ficheros `.ztc`. Herramientas incluidas: `bin/zetic_d1_cli info --verify` y `bin/zetic_d1_cli demo`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ZETIC-ai/d1-2B-IQ9 | 2B | 2.048 filas por pasada, hasta 16 preguntas | `.ztc` / NPU Hexagon Dragonwing IQ9 | LFM Open License v1.0 | Hugging Face (44 descargas) |
| LiquidAI/d1-2B | 2B | no disponible | checkpoint original | LFM Open License v1.0 | Hugging Face |
| Alternativas de decisión on-device | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos comparables de la misma categoría (modelos de decisión estructurada empaquetados para NPU edge) en la información proporcionada.

## Limitaciones y advertencias

- El paquete solo funciona en el Qualcomm Dragonwing IQ9 (QCS9075) con el ixian Hexagon SDK 0.4.0 o superior; no es portable a otros hardware ni a runtimes estándar como vLLM, llama.cpp, Ollama o TGI.
- No genera texto: solo produce decisiones estructuradas; no sirve para tareas de generación abierta.
- Límite de contexto de 2.048 filas por pasada y de 16 preguntas; solicitudes más largas fallan con `Status::ContextExceeded`.
- No admite vídeo (`Status::Unsupported`).
- Los pesos son una conversión cuantizada a 8 bits del checkpoint original, no los pesos originales; puede haber divergencias fuera de las 181 preguntas validadas.
- Riesgo de alucinación y sesgos del modelo base: no documentados en la información proporcionada.
- Idiomas soportados no especificados; conviene validar el rendimiento en castellano antes de producción.
- La licencia LFM Open License v1.0 impone condiciones para uso comercial y redistribución; debe leerse el texto completo antes de desplegar.
- El SDK se distribuye por separado con su propia licencia; el paquete no incluye la biblioteca ni las cabeceras.
- El número de descargas (44) y de likes (0) es bajo, lo que sugiere poca validación externa independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ZETIC-ai/d1-2B-IQ9
- Modelo base: https://huggingface.co/LiquidAI/d1-2B
- Revisión del checkpoint base: https://huggingface.co/LiquidAI/d1-2B/tree/cfe5760ff5d5998f91d9ac56bd4b2dbd96996d41
- ixian Hexagon SDK: https://github.com/zetic-ai/IxianHexagon
- ZETIC: https://zetic.ai
- ixian-bench: https://ixian.zetic.ai
- Contacto: contact@zetic.ai
