# TreyPrograms/Oscar-Flash-v1-GGUF

## Resumen

Oscar Flash v1 (GGUF) es un ajuste fino mediante LoRA del modelo openbmb/MiniCPM4-0.5B, publicado por TreyPrograms en formato GGUF para su uso con llama.cpp. Se presenta como la variante "rápida" de la familia Oscar v1: respuestas directas sin trazas de razonamiento, orientada a la ejecución en dispositivos con recursos limitados, como un teléfono móvil. El modelo base tiene 434 millones de parámetros y una licencia Apache 2.0.

El ajuste se realizó con LoRA de rango 16 sobre un conjunto de 352 filas distribuidas en seis categorías (código, hechos, general, identidad, multimodal y razonamiento), durante 6 épocas, con un entrenador propio en PyTorch puro ejecutado en Google Colab. El formato de conversación es ChatML con respuestas directas sin etiquetas think.

Su relevancia radica en ser un ejemplo de ajuste fino ligero y reproducible sobre un modelo pequeño, empaquetado en múltiples cuantizaciones GGUF (desde F32 hasta Q1_0) para facilitar el despliegue en hardware de consumo. No obstante, el repositorio tiene 0 descargas y 1 like en el momento de la consulta, y no se han publicado benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de MiniCPM4-0.5B; detalles concretos no disponibles) |
| Parametros totales | 434M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card (el ejemplo de uso emplea `-c 2048`) |
| Tipos de cuantizacion | F32, F16, BF16, Q8_0, Q6_K, Q5_0, Q4_K_M, Q4_K_S, Q4_0, Q3_K_L, Q3_K_M, Q3_K_S, Q2_0, Q1_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base openbmb/MiniCPM4-0.5B, un transformer de 434 millones de parámetros. La model card no detalla la arquitectura interna del base ni los datos de preentrenamiento originales. Sobre ese base se aplicó un ajuste fino con LoRA de rango 16 (r=16) sobre 352 filas de datos, repartidas en código (40), hechos (50), general (20), identidad (52), multimodal (60) y razonamiento (130), durante 6 épocas.

El entrenamiento se llevó a cabo con un entrenador propio en PyTorch puro, sin usar las librerías transformers ni peft, ejecutado en Google Colab. El formato de chat es ChatML y el modelo está configurado para dar respuestas directas sin trazas de razonamiento. La categoría "multimodal" del dataset entrena al modelo para razonar sobre descripciones textuales de imágenes, tablas, diagramas y capturas de pantalla (observar, inferir, responder), pero el modelo es de texto y no procesa imágenes directamente. No se menciona RLHF, DPO ni otras técnicas de alineación.

## Capacidades

- Generación de texto conversacional en formato ChatML con respuestas directas y sin trazas de razonamiento.
- Razonamiento básico y respuesta a preguntas factuales, según las categorías del dataset de ajuste.
- Generación y explicación de código (categoría "code" del dataset).
- Razonamiento sobre descripciones textuales de imágenes, tablas, diagramas y capturas de pantalla (observar, inferir, responder), sin visión real.
- Conocimiento de identidad propia: el modelo sabe qué versión de la familia Oscar es y quién la creó.
- Ejecución optimizada para velocidad en dispositivos con pocos recursos, como un teléfono.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Asistente conversacional en móvil: el modelo está diseñado para ejecutarse con llama.cpp en un teléfono con cuantizaciones Q4_K_M o Q6_K, ofreciendo respuestas directas sin razonamiento intermedio, lo que reduce la latencia percibida.
- Chatbot ligero embebido en aplicaciones: con 434M de parámetros y cuantización Q4_K_S o Q4_0, puede integrarse en apps de escritorio o móviles que necesiten un asistente de texto sin depender de la nube.
- Respuestas a preguntas factuales en entornos sin conexión: el ajuste incluye 50 filas de hechos, útil para asistentes offline con conocimiento acotado.
- Generación de fragmentos de código sencillos: la categoría de código del dataset permite usar el modelo como autocompletado o explicador de snippets en herramientas ligeras.
- Interpretación de descripciones de diagramas o capturas: si otra herramienta extrae texto de una imagen (OCR o un modelo de visión), Oscar Flash puede razonar sobre esa descripción textual para responder preguntas.
- Prototipado y experimentación educativa: el modelo sirve como ejemplo reproducible de ajuste fino con LoRA en PyTorch puro sobre un modelo pequeño, útil para aprender el flujo completo de fine-tuning y cuantización GGUF.
- Pruebas de identidad y personalización: el ajuste incluye 52 filas de identidad, por lo que puede usarse como caso de estudio de cómo inyectar una persona o marca en un modelo pequeño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 434M de parámetros, las cuantizaciones de 4 bits ocupan aproximadamente 250-300 MB y las de 6-8 bits en torno a 400-500 MB; estas cifras son estimaciones basadas en el tamaño de parámetros, no datos publicados en la model card.
- GPU recomendadas: no se especifican; el modelo está pensado para CPU y dispositivos móviles mediante llama.cpp.
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) e incluso en CPU sin GPU dedicada.
- Opciones de despliegue: llama.cpp (el autor proporciona el comando `llama-cli -hf TreyPrograms/Oscar-Flash-v1-GGUF:Q6_K -c 2048 -t 4 --jinja`), y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles; el autor lo describe como "built for speed on a phone" sin cifras concretas.
- Cuantización recomendada por el autor: Q6_K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Oscar Flash v1 (GGUF) | 434M | No disponible | Apache 2.0 | GGUF en Hugging Face | Ajuste LoRA de MiniCPM4-0.5B, sin benchmarks |
| openbmb/MiniCPM4-0.5B | 0.5B (base) | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face | Modelo base original de OpenBMB |
| Otros modelos de ~0.5B (p. ej. Qwen2.5-0.5B) | ~0.5B | No disponible en la informacion proporcionada | Variable | Hugging Face | Alternativas de la misma categoría; datos no verificados en esta ficha |

La comparativa se limita a los datos disponibles; no se han encontrado benchmarks que permitan comparar el rendimiento de Oscar Flash v1 frente a alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el ajuste se hizo sobre solo 352 filas, lo que limita la cobertura y puede introducir sesgos de los datos de ajuste.
- Riesgo de alucinación: alto en un modelo de 434M ajustado con un dataset tan pequeño; no hay evaluación publicada.
- Limitaciones de contexto e idioma: la longitud de contexto del base no se documenta en la model card; los idiomas soportados no están disponibles. El ejemplo de uso fija `-c 2048`.
- El modelo no tiene visión real: la categoría "multimodal" solo entrena el razonamiento sobre descripciones textuales de imágenes.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe mantenerse la atribución a OpenBMB como base y a TreyPrograms como ajuste.
- Caveats para producción: 0 descargas y 1 like en el repositorio; sin benchmarks ni evaluación independiente; el entrenamiento se realizó en Colab con un entrenador casero, lo que reduce la trazabilidad y reproducibilidad.
- Las cuantizaciones Q2_0 y Q1_0 degradan la calidad según el propio autor ("quality suffers, for science").
- No se documenta soporte de tool calling ni de agentes, por lo que no es adecuado para pipelines que requieran esas capacidades.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/TreyPrograms/Oscar-Flash-v1-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM4-0.5B
