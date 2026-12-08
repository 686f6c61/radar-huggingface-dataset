# ZETIC-ai/d1-Omni-2B-IQ9

## Resumen

d1-Omni-2B-IQ9 es un paquete de despliegue del modelo multimodal de decisión LiquidAI/d1-Omni-2B, empaquetado por ZETIC para la NPU Hexagon del SoC Qualcomm Dragonwing IQ9 (QCS9075). No se trata de un modelo nuevo: es una conversión cuantizada (pesos del modelo de lenguaje en 8 bits, codificador de visión en 8 bits, codificador de audio en fp16) del checkpoint original de Liquid AI, distribuida en formato propietario `.ztc` que solo puede leer el runtime ixian Hexagon SDK de ZETIC.

El modelo subyacente es un sistema any-to-any orientado a decisión estructurada, no a generación libre de texto: recibe texto, imágenes y audio, y responde en una sola pasada a un conjunto de preguntas tipadas (sí/no con probabilidad, elección entre opciones, puntuación en una escala). Es relevante para quienes necesitan clasificación multimodal de baja latencia en hardware de borde Qualcomm, sin depender de un servidor.

La ficha siguiente se basa exclusivamente en la información de la model card del paquete y en los metadatos de Hugging Face; los detalles del modelo base que no aparecen en esa documentación se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LiquidAI/d1-Omni-2B; el paquete es una conversión para NPU Hexagon) |
| Parametros totales | 2B (según el nombre del modelo base; no confirmado en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 2.048 filas por pasada de decisión: entrada, sus medios y hasta 16 preguntas; solicitudes más largas devuelven `Status::ContextExceeded` |
| Tipos de cuantizacion | pesos del modelo de lenguaje en 8 bits, codificador de visión en 8 bits, codificador de audio en fp16 |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (etiqueta `license: other` con `license_name: lfm1.0`) |
| Formato de pesos | `.ztc` (paquete propietario de ZETIC); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

La model card del paquete no describe la arquitectura interna del modelo base. Lo que sí detalla es el proceso de conversión: los pesos del modelo de lenguaje y del codificador de visión se cuantizan a 8 bits, mientras que el codificador de audio se mantiene en fp16. El resultado se empaqueta en un único fichero `.ztc` que contiene pesos, tokenizador, configuraciones y sumas de verificación, y que el SDK lee en su sitio sin extraerlo.

El paquete se ofrece en dos variantes con idéntico tamaño (2,44 GB cada una): `d1-Omni-2B.ztc`, que ocupa las dos NSP (unidades de procesamiento neuronal) del Hexagon del QCS9075, y `d1-Omni-2B-1nsp.ztc`, que ejecuta el mismo modelo en una sola NSP y deja la otra libre para otras cargas. Según la validación del autor, ambas variantes producen las mismas respuestas. No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en el modelo base.

## Capacidades

- Decisión estructurada multimodal: responde preguntas tipadas sobre texto, imágenes y audio en una sola pasada.
- Preguntas de tipo sí/no con probabilidad asociada (`Question::Noul`).
- Elección entre opciones con descripción (`Question::Choice`), por ejemplo asignar un ticket a un equipo.
- Puntuación en una escala cualitativa (`Question::Score`), por ejemplo urgencia baja, media o alta.
- Procesamiento de hasta 16 preguntas por pasada sobre una misma entrada.
- Entrada de imágenes de cualquier tamaño: se recortan al límite de píxeles del paquete y se procesan como el procesador de Hugging Face del modelo base; admite PNG, JPEG, BMP, GIF, PPM y píxeles RGB/RGBA de 8 bits en memoria.
- Entrada de audio de hasta 30 segundos por parte; los WAV más largos deben dividirse en varias partes. Admite PCM de 8, 16, 24 y 32 bits o float, se mezcla a mono y se remuestrea a 16 kHz.
- Sin soporte de vídeo: devuelve `Status::Unsupported`.
- No se documentan en la model card capacidades de generación libre de texto, tool calling ni razonamiento multi-paso.

## Casos de uso

- Triaje de tickets de soporte: el ejemplo oficial del SDK clasifica un ticket de texto en tres decisiones simultáneas (si pide reembolso, qué equipo debe gestionarlo y qué urgencia tiene). Encaja porque el modelo devuelve probabilidades y etiquetas en una sola pasada, sin generar texto.
- Enrutado automático en atención al cliente: con `Question::Choice` se puede mapear cada mensaje entrante a un departamento concreto usando descripciones de cada opción, lo que facilita mantener el enrutado en el propio dispositivo.
- Moderación de contenido en el borde: preguntas de sí/no con probabilidad sobre texto o imágenes permiten filtrar contenido sin enviar datos a la nube, algo relevante en entornos con requisitos de privacidad.
- Inspección visual en línea de producción: con entrada de imagen y preguntas de sí/no o de elección se puede verificar presencia, estado o categoría de un producto en la propia línea, aprovechando que el paquete corre en la NPU del QCS9075.
- Análisis de audio corto en dispositivos: fragmentos de hasta 30 segundos permiten clasificar llamadas, detectar tono o etiquetar eventos sonoros localmente, dividiendo grabaciones largas en partes.
- Extracción de señales en formularios o documentos escaneados: combinando imagen y preguntas tipadas se obtienen decisiones estructuradas (por ejemplo, si un documento está firmado o a qué categoría pertenece) sin pipeline de OCR ni LLM generativo.
- Despliegue en dispositivos empotrados con dos cargas paralelas: la variante de una NSP deja la otra unidad libre, lo que permite reservar capacidad para otro modelo o tarea en el mismo SoC.

## Benchmarks y rendimiento

La única evaluación publicada en la información disponible es la comprobación de release del SDK 0.4.0 sobre el Dragonwing IQ9 (27-11-2026), con 231 preguntas de prueba sobre peticiones de texto, imagen y audio:

| Metrica | d1-Omni-2B.ztc (dos NSP) | d1-Omni-2B-1nsp.ztc (una NSP) | Modelo original |
|---|---|---|---|
| Respuestas principales idénticas al original | 231 / 231 | 231 / 231 (mismas respuestas) | referencia |
| Respuestas correctas | 177 / 231 | 177 / 231 | 177 / 231 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni datos de latencia o throughput.

## Requisitos de hardware

- Hardware obligatorio: Qualcomm Dragonwing IQ9 (QCS9075) con NPU Hexagon, sobre Qualcomm Linux (linux-arm64). El paquete no funciona en otras plataformas.
- Software obligatorio: ixian Hexagon SDK 0.4.0 o superior, distribuido aparte en GitHub. Versiones anteriores no pueden leer los ficheros `.ztc`.
- Almacenamiento: 2,44 GB por fichero `.ztc`, más el espacio del SDK.
- VRAM: no aplica; la inferencia se ejecuta en la NPU Hexagon, no en GPU.
- GPU de consumo: no compatible. No hay soporte para llama.cpp, Ollama, vLLM ni TGI.
- Despliegue: mediante la API `Decision` (`zetic_decision.h`) o la herramienta de línea de comandos `zetic_d1_cli` del SDK.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento de modelos comparables de la misma categoría (decisión multimodal en el borde), y el formato propietario `.ztc` limita la comparación directa con alternativas desplegables en GPU o CPU.

## Limitaciones y advertencias

- El paquete solo funciona en el Qualcomm Dragonwing IQ9 (QCS9075) con el SDK ixian Hexagon 0.4.0 o superior; no es portable a otro hardware ni runtime.
- El formato `.ztc` es propietario y el SDK se distribuye por separado, fuera del repositorio de Hugging Face.
- Contexto limitado a 2.048 filas por pasada y a 16 preguntas; las solicitudes más largas fallan con `Status::ContextExceeded`.
- Audio limitado a 30 segundos por parte; no hay soporte de vídeo.
- El modelo está diseñado para responder preguntas estructuradas, no para generar texto libre; no se documentan capacidades de tool calling ni de agente.
- Los pesos son una conversión derivada del checkpoint original, no los pesos originales; la model card no detalla el impacto de la cuantización más allá de la comparación de exactitud en 231 preguntas.
- Licencia lfm1.0: conviene revisar sus términos antes de uso comercial, ya que la model card solo enlaza al fichero de licencia sin resumir restricciones.
- No se documentan sesgos, tasas de alucinación ni cobertura idiomática del modelo base en la información disponible.
- El número de descargas (40) y de likes (0) indica una adopción muy temprana; no hay evidencia de uso en producción más allá de la validación del propio autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ZETIC-ai/d1-Omni-2B-IQ9
- Modelo base: https://huggingface.co/LiquidAI/d1-Omni-2B
- Revisión concreta del modelo base: https://huggingface.co/LiquidAI/d1-Omni-2B/tree/c8d48c08dada0191c6b362820f055cfb49c99426
- SDK ixian Hexagon para Dragonwing IQ9: https://github.com/zetic-ai/IxianHexagon
- Sitio de ZETIC: https://zetic.ai
