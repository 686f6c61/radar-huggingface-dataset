# Suarify/kapas-katijah-0.1

## Resumen
Kapas Katijah 0.1 es un modelo de síntesis de voz (text-to-speech) en bahasa malaya (ms) desarrollado por Suarify, publicado en Hugging Face bajo el identificador Suarify/kapas-katijah-0.1. Se trata de una voz femenina extremadamente compacta, con 513.131 parámetros y un peso total declarado de 550.383 bytes, lo que lo sitúa en la categoría de modelos "tiny" aptos para entornos con recursos muy limitados.

El modelo no funciona como un sistema extremo a extremo independiente: espera como entrada secuencias de identificadores de fonemas generadas por el frontend de Piper, concretamente mediante `espeak-ng -v ms`, y produce audio con una frecuencia de muestreo de 22.050 Hz. Está derivado del modelo base `csukuangfj/vits-piper-id_ID-news_tts-medium` y se distribuye con la licencia MIT.

Su relevancia radica en su tamaño: el repo ocupa aproximadamente 0,1 GB y los pesos emplean una representación híbrida con duración en fp16 y capas acústica y decoder en int8 por tensor. Esto facilita su despliegue en dispositivos embebidos, navegadores o servidores sin GPU, siempre para el idioma malayo y con una sola voz.

## Especificaciones técnicas
| Parametro | Valor |
|---|---|
| Arquitectura | VITS (Piper), modelo base csukuangfj/vits-piper-id_ID-news_tts-medium |
| Parametros totales | 513.131 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, entrada por fonemas) |
| Tipos de cuantizacion | Duracion en fp16; capas acustica y decoder en int8 por tensor (descuantizacion float32 = int8 * scale) |
| Idiomas soportados | ms (bahasa malaya) |
| Licencia | MIT |
| Formato de pesos | roota.raw-mixed.v1 (manifest.json con offsets, shapes y scales por tensor) |

## Arquitectura y entrenamiento
Kapas Katijah 0.1 se basa en una arquitectura VITS integrada en el ecosistema Piper, según indica el modelo base `csukuangfj/vits-piper-id_ID-news_tts-medium`. El flujo de inferencia acepta secuencias de identificadores de fonemas Piper generadas por `espeak-ng -v ms` y devuelve la forma de onda a 22.050 Hz. El repositorio utiliza el formato propietario `roota.raw-mixed.v1`, descrito en `manifest.json`, que define el desplazamiento en bytes, la forma y el tipo de dato de cada tensor.

Los pesos se almacenan de forma híbrida: el módulo de duración en fp16 y las partes acústica y decoder en int8 por tensor, con descuantización mediante `float32 = int8 * scale`. El modelo completo ocupa 550.383 bytes. No se especifica en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas como DPO o RLHF. La model card menciona una variante Kamarul, aclarando que se trata de una versión con desplazamiento de tono (pitch-shifted) de los mismos pesos, no de un modelo entrenado por separado.

## Capacidades
- Síntesis de voz en bahasa malaya a partir de texto malayo convertido previamente a fonemas con `espeak-ng -v ms`.
- Conversión texto a audio con salida de onda de audio a 22.050 Hz.
- Voz femenina única (no soporta multi-hablante).
- Funcionamiento con muy bajo consumo de memoria: pesos de 550.383 bytes y repositorio de 0,1 GB.
- Integración en el ecosistema Piper para el tratamiento de texto previo; el modelo no incluye internamente el frontend de texto completo, solo el de espeak-ng `ms`.
- No se documentan capacidades de razonamiento, generación de código, visión, tool calling ni agentes; es un modelo específicamente TTS.

## Casos de uso
- Narración de avisos por megafonía en malayo: el modelo genera audio a 22.050 Hz a partir de texto breve, suficiente para anuncios en comercios, transporte público o edificios con texto previamente normalizado.
- Audiolibros de baja calidad o prototipos: permite convertir frases cortas en audio rápidamente en CPU, útil para validar guiones o accesibilidad antes de una grabación final.
- Integración en aplicaciones móviles y embebidas: al ocupar apenas 0,1 GB y carecer de dependencias de GPU, puede ejecutarse en Raspberry Pi, sistemas Android u otros dispositivos con memoria restringida para interfaces de voz básicas.
- Sistemas de lectura de pantalla en malayo para entornos sin conexión: el modelo sintetiza frases de interfaz o lecturas cortas en local, con la normalización de números y abreviaturas delegada al consumidor.
- Generación de audio para avisos automatizados en cadenas de atención al cliente: los mensajes de confirmación, recordatorios o instrucciones breves se dividen en oraciones y se sintetizan por lotes sin necesidad de infraestructura GPU.
- Prototipado de asistentes de voz en malayo: sirve como banco de pruebas para pipelines de ASR/TTS donde el modelo de voz deba tener huella mínima, aceptando la menor naturalidad para iterar rápido sobre la lógica de diálogo.
- Sistemas de e-learning y aplicaciones de idiomas: generación de clips de pronunciación de frases malayas en dispositivos de bajo coste para estudiantes.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card no reporta métricas MOS, WER ni comparativas numéricas con otros sistemas TTS.

## Requisitos de hardware
- VRAM estimada para inferencia: prácticamente despreciable; el peso total del modelo es de 550.383 bytes (0,55 MB), por lo que cabe en cualquier dispositivo.
- GPU recomendadas: no se requieren; el modelo está etiquetado como "tiny" y orientado a ejecución en CPU. En caso de aceleración, cualquier GPU, incluso integrada, es suficiente.
- Cabe en consumer GPU: sí, en todas las GPU de consumo descritas desde hace más de una década, ya que el uso de memoria es mínimo.
- Opciones de despliegue: el runtime está etiquetado como `sanotts`; la librería Piper es el ecosistema asociado por la etiqueta `piper`. No se indica en la información disponible si existe soporte para llama.cpp, Ollama, vLLM o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kapas Katijah 0.1 | 513.131 | no disponible | sin benchmarks publicados | MIT | Hugging Face (Suarify) |
| csukuangfj/vits-piper-id_ID-news_tts-medium (modelo base) | no disponible | no disponible | no disponible | no disponible en la informacion | Hugging Face |
| Modelos Piper VITS de otros idiomas | no disponible | no disponible | no disponible | variable según el modelo | Hugging Face y ecosistema Piper |

No se dispone de información sobre modelos comparables publicados con datos cuantitativos en la información proporcionada.

## Limitaciones y advertencias
- Una sola voz, de género femenino; no hay soporte para cambio de hablante ni control de emoción.
- Solo idioma malayo (ms); no cubre otras lenguas.
- El texto debe dividirse en oraciones antes de la inferencia; los textos largos se procesan por fragmentos.
- Los números y abreviaturas deben escribirse como palabras antes de enviarlos al modelo.
- La calidad está limitada por el presupuesto de 513k parámetros; la model card reconoce explícitamente que no alcanza una naturalidad de nivel humano.
- La variante Kamarul es un desplazamiento de tono de los mismos pesos y no un modelo entrenado por separado.
- Requiere normalización previa del texto y la conversión a fonemas con `espeak-ng -v ms`; el modelo no realiza este paso automáticamente.
- Licencia MIT para los pesos; el runtime y las herramientas tienen sus propias licencias y deben revisarse antes del uso comercial.
- Riesgo de alucinación: no aplica en el sentido habitual de LLM, pero pueden aparecer errores de prosodia, pronunciación o artefactos de audio derivados de una normalización deficiente o de la cuantización int8.
- Al derivar del modelo base `csukuangfj/vits-piper-id_ID-news_tts-medium`, conviene revisar la licencia y condiciones de ese modelo original antes de usar este en producción.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Suarify/kapas-katijah-0.1
- Modelo base: https://huggingface.co/csukuangfj/vits-piper-id_ID-news_tts-medium
- Repositorio y ecosistema Piper (etiqueta del modelo): no se proporciona URL específica en la información disponible.
- Paper: no disponible.
- Blog o demo: no disponible.
