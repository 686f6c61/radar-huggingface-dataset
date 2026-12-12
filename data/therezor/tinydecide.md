# TheREZOR/TinyDecide

## Resumen

TinyDecide es un modelo de decisión de tipo encoder, desarrollado por TheREZOR, que responde preguntas tipadas sobre un mensaje de entrada en lugar de generar texto libre. Se construye mediante fine-tuning de `google/electra-small-discriminator` y se distribuye en una versión de 4 bits de 10,4 millones de parámetros, con una variante a precisión completa de 13,8 millones. Su propósito es resolver tareas de clasificación zero-shot, extracción de información y puntuación de atributos con una sola pasada del encoder, devolviendo probabilidades por respuesta en lugar de secuencias generadas.

El modelo está pensado para ejecutarse en entornos con recursos muy limitados, incluido un ESP32-S3 sin PSRAM con 8 MB de flash, como el M5Stack Cardputer. El repositorio incluye motores de inferencia en JavaScript (navegador y Node), Python, Rust y para el propio ESP32-S3, lo que lo convierte en una opción poco habitual para procesamiento de lenguaje natural completamente offline en microcontroladores.

Su relevancia actual reside en la combinación de tamaño mínimo, licencia Apache 2.0 y soporte multi-motor con pruebas de conformidad entre implementaciones. No obstante, el propio autor advierte de que las métricas de su Decision Index son autoevaluadas y no forman parte del ranking oficial, por lo que deben interpretarse con cautela.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (derivado de google/electra-small-discriminator) |
| Parámetros totales | 10,4 M (build de 4 bits); 13,8 M (precisión completa) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4 bits (build publicado); precisión completa (variante de 13,8 M) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.bin` + `meta.json` (formato propio del motor TinyDecide) |

## Arquitectura y entrenamiento

TinyDecide parte de `google/electra-small-discriminator`, un transformer encoder de tipo discriminador entrenado con el objetivo ELECTRA (detección de tokens sustituidos). Sobre esa base, el autor ha realizado un fine-tuning orientado a tareas de decisión tipadas: elección entre opciones (`choice`), verificación de afirmaciones (`noul`), puntuación ordinal (`score`) y extracción de fragmentos (`span`). El modelo no genera texto; una única pasada del encoder produce las probabilidades para todas las preguntas formuladas en la llamada.

La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Sí se menciona calibración como parte del enfoque, y el repositorio incluye un conjunto de conformidad con las salidas del motor JavaScript para 288 cadenas de tokenizador en varios sistemas de escritura y 84 peticiones que cubren los cuatro tipos de pregunta, correcciones y entradas malformadas. El motor JavaScript de referencia coincide con PyTorch hasta 3e-6.

## Capacidades

- Clasificación zero-shot con opciones definidas en tiempo de inferencia (entre 2 y 32 opciones por pregunta).
- Verificación de afirmaciones con devolución de probabilidad de veracidad.
- Puntuación ordinal sobre una escala definida por el usuario, con salida normalizada de 0 a 1.
- Extracción de fragmentos textuales (tiempos, importes, nombres, lugares) con probabilidad de presencia.
- Respuesta a múltiples preguntas en una sola pasada del encoder.
- Ejecución completamente offline, sin servidor ni clave de API.
- Motores de inferencia en JavaScript (navegador y Node 22+), Python (numpy), Rust y ESP32-S3.
- No soporta generación de texto libre, tool calling, agentes multi-paso, visión ni audio.

## Casos de uso

- Enrutado de comandos de voz o chat a la aplicación o skill correcta: el modelo recibe el texto transcrito y una lista de aplicaciones candidatas, y devuelve la opción más probable con su confianza, lo que permite derivar la petición al servicio adecuado sin conexión.
- Clasificación de bandeja de entrada por spam, urgencia y tipo de mensaje: con preguntas de tipo `noul` y `choice` se obtienen probabilidades independientes para cada criterio en una sola pasada, adecuado para dispositivos de bajo consumo que filtran correo o notificaciones localmente.
- Extracción de entidades en mensajes: mediante preguntas `span` se extraen horas, cantidades, nombres o lugares, útil en asistentes personales embebidos que necesitan estructurar recordatorios o eventos de calendario.
- Puntuación de tono, prioridad o sentimiento en una escala definida por el usuario: la salida `score` de 0 a 1 permite umbrales configurables para alertas o enrutado condicional en sistemas de monitorización de mensajes.
- Procesamiento en el navegador con privacidad por diseño: el playground y el motor JavaScript permiten clasificar mensajes sin enviarlos a ningún servidor, apropiado para aplicaciones web que manejan datos sensibles.
- Integración en firmware de microcontroladores: el build de 4 bits cabe en los 8 MB de flash de un ESP32-S3 sin PSRAM, lo que habilita asistentes de voz o domótica con clasificación de intenciones completamente local.
- Clasificación de texto en pipelines de datos con Python y numpy como única dependencia, para etiquetado ligero en entornos donde instalar frameworks de deep learning no es viable.

## Benchmarks y rendimiento

| Métrica | TinyDecide (10,4 M, 4 bits) | TinyDecide (13,8 M, precisión completa) | Referencia |
|---|---|---|---|
| Decision Index | 5,77 | 6,31 | Modelos más grandes del board: 1,38 a 5,07; líderes de 26B-31B: ~57 |
| Decision Index por millón de parámetros | 0,55 | no disponible | Mejor entrada del board: 0,052 |

El Decision Index evalúa modelos de decisión tipados sobre 38 benchmarks públicos. Según el autor, contra el board del 28 de septiembre de 2026, el build de 10,4 M se situaría primero entre las entradas de menos de 100 M de parámetros, pero la puntuación es autoevaluada y no figura como entrada listada. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en el build de 4 bits; el modelo completo ocupa del orden de decenas de megabytes en memoria.
- GPU recomendadas: no requiere GPU; el motor JavaScript de referencia se ejecuta en CPU y en navegador.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer e incluso en CPU sin aceleración.
- Despliegue en microcontroladores: ESP32-S3 sin PSRAM con 8 MB de flash (por ejemplo, M5Stack Cardputer).
- Opciones de despliegue: motor JavaScript propio (Node 22+ o navegador), motor Python con numpy, motor Rust y motor para ESP32-S3; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TinyDecide | 10,4 M (4 bits) / 13,8 M | no disponible | Clasificación y decisión tipada zero-shot | Apache 2.0 | Hugging Face, multi-motor |
| google/electra-small-discriminator | ~14 M | no disponible | Encoder discriminador preentrenado | Apache 2.0 | Hugging Face |
| Modelos del Decision Index de 26B-31B | 26B-31B | no disponible | Decisión tipada | no disponible | Board del Decision Index |

No se dispone de datos de benchmarks comparables con alternativas de la misma categoría en la información proporcionada, más allá de las puntuaciones del Decision Index citadas por el autor.

## Limitaciones y advertencias

- Solo soporta inglés; no se ha validado su comportamiento en otros idiomas.
- No genera texto libre: únicamente responde a preguntas tipadas predefinidas, lo que limita su uso a tareas de clasificación y extracción.
- Las métricas del Decision Index son autoevaluadas por el autor y no forman parte del ranking oficial, por lo que no son directamente comparables con las de modelos listados.
- El tamaño reducido implica menor capacidad de razonamiento y mayor sensibilidad a formulaciones ambiguas de las preguntas.
- Riesgo de alucinación en la extracción de fragmentos (`span`): la probabilidad `p_present` debe usarse con umbrales para descartar extracciones espurias.
- No se documentan sesgos conocidos ni la composición del dataset de fine-tuning, lo que dificulta evaluar su comportamiento en dominios sensibles.
- La licencia Apache 2.0 permite uso comercial, pero no se ofrece garantía alguna sobre el rendimiento en producción.
- El formato de pesos es propio (`model.bin` + `meta.json`), no estándar (safetensors/GGUF), lo que obliga a usar los motores del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TheREZOR/TinyDecide
- Playground: https://huggingface.co/spaces/TheREZOR/TinyDecide-Playground
- Decision Index: https://huggingface.co/spaces/multimodalart/jev-decision-index
- Vídeo promocional: https://huggingface.co/TheREZOR/TinyDecide/resolve/main/assets/promo.mp4
- Modelo base: https://huggingface.co/google/electra-small-discriminator
