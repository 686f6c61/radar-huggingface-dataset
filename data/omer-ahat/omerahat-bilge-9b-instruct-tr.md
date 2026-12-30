# omer-ahat/omerahat-Bilge-9B-Instruct-TR

## Resumen

omerahat-Bilge-9B-Instruct-TR es un modelo de lenguaje centrado en turco, afinado por instrucciones y para conversación, derivado del modelo base BILGEM-AI/Bilge-9B-base de TÜBİTAK BİLGEM. Lo desarrolla el usuario independiente omer-ahat y no está respaldado ni aprobado por TÜBİTAK BİLGEM. El problema que aborda es doble: por un lado, los modelos base no están entrenados para seguir instrucciones conversacionales; por otro, la mayoría de modelos multilingües de tamaño medio no rinden de forma fiable en turco, con repeticiones y compliance bajo en instrucciones de formato.

El modelo tiene 9.031.693.312 parámetros y un tamaño de repositorio de 18,1 GB en safetensors. Se ha entrenado con SFT (59.994 conversaciones más 9.405 de una segunda ronda con LoRA de rango 64) seguido de cuatro rondas de DPO, todo en una única NVIDIA L4 de 24 GB en Google Colab. La model card reporta una mejora sustancial frente al base en pruebas en turco: media de 75,6 frente a 49,4 en cuatro benchmarks, y 65,7 frente a 29,4 en IFEval-TR. La longitud de contexto no está declarada en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (tag `qwen3`); detalles internos no disponibles |
| Parametros totales | 9.031.693.312 |
| Parametros activos | No aplica (no es un MoE según la información disponible) |
| Longitud de contexto | No disponible (la model card indica que los ejemplos de entrenamiento fueron de 2.048 tokens como máximo y que no se probó contexto muy largo) |
| Tipos de cuantizacion | BF16 (modelo completo), GGUF (incluido Q4_K_M y Q8_0 mencionados), MLX 4 bits y MLX 8 bits |
| Idiomas soportados | Turco (tr) y inglés (en); el enfoque principal es el turco |
| Licencia | TÜBİTAK Bilge Community License 1.0 (bilge-community-1.0) |
| Formato de pesos | Safetensors (modelo completo), GGUF, MLX 4 bits y MLX 8 bits |

## Arquitectura y entrenamiento

El modelo se basa en Bilge-9B-base de TÜBİTAK BİLGEM, etiquetado como familia `qwen3` en el Hub, con 9.031 millones de parámetros. La model card no detalla capas, atención, uso de decodificación especulativa ni mecanismos de atención lineal; esos datos no están disponibles. Es un modelo exclusivamente de texto: no soporta visión, audio ni acceso a archivos o red.

El entrenamiento se realizó en cuatro fases guiadas por SFT y DPO: (1) SFT sobre 59.994 conversaciones y una segunda ronda de 9.405 conversaciones usando LoRA de rango 64; (2) DPO contra respuestas repetitivas generadas por el propio modelo (800 pares); (3) DPO para cumplimiento de reglas de formato, con respuestas validadas por código (1.069 pares más 120 pares de repetición); (4) DPO de identidad, para corregir autodescripciones incorrectas (421 pares más 280 pares de protección). La ronda principal de SFT duró aproximadamente 5 horas y 50 minutos en una NVIDIA L4 de 24 GB. Los datos combinan tres conjuntos abiertos (MarulAI/Marul-SFT-TR, zonay/turkish-instruct-50k y cisimcik/turkish-chat-max-25k, este último Apache-2.0) y conversaciones sintéticas en turco generadas por un LLM, con temas inspirados en la porción turca de FineWeb-2 (ODC-BY). Se aplicó un filtro de coincidencia de 13 palabras para eliminar líneas compartidas con los conjuntos de evaluación.

## Capacidades

- Generación de texto y conversación multi-turno en turco, con propósito relativamente concreto o conversacional.
- Mejora del cumplimiento de instrucciones de formato: 45 de 62 respuestas cumplen todas las reglas dadas frente a 6 de 62 del base en la comparación reportada.
- Reducción drástica de bucles de repetición: 2 de 92 respuestas con repetición frente a 36 de 92 del base, en la misma comparación con 92 preguntas y cuantización Q8_0.
- Resolución de problemas de razonamiento y matemáticas básicas en turco: GSM8K-TR 75,9 en la evaluación del autor.
- Conocimiento factual y razonamiento de sentido común en turco: ARC-Challenge-TR 72,5, HellaSwag-TR 79,2, PIQA-TR 75,0 y TurkishMMLU 47,0 (muestra de 900 preguntas).
- Identidad de modelo coherente: la DPO de identidad corrige autodescripciones erróneas; admite corrección de detalles del desarrollador solo de forma limitada.
- No se ha verificado tool calling ni agentes multi-paso; la model card indica explícitamente que no se probaron.
- No tiene modo thinking ni capacitación de seguridad separada.

## Casos de uso

- Atención al cliente en turco: el modelo puede gestionar conversaciones multi-turno con un tono conversacional coherente y sin bucles de repetición, lo que reduce la necesidad de penalizaciones externas de repetición.
- Asistentes conversacionales en turco para productos locales: con 65,7 en IFEval-TR, sigue instrucciones de formato con suficiente fiabilidad para plantillas de respuesta estructurada.
- Generación de resúmenes y redacción de mensajes en turco: la model card incluye una demostración de redacción y ajuste de tono de mensajes de cumpleaños, un caso realista para herramientas de redacción asistida.
- Tutoría y ejercicios de matemáticas elementales en turco: con GSM8K-TR 75,9, sirve para problemas aritméticos de varios pasos, aunque la precisión dependerá del formato del enunciado.
- Despliegue local en portátiles Mac con 16 GB: las versiones MLX 4 bits y GGUF Q4_K_M permiten ejecutar el modelo en un portátil de consumo, adecuado para prototipos y uso sin conexión.
- Traslado de ideas a borradores en turco: la capacidad de seguir reglas de formato permite generar listas, tablas o guiones con estructuras definidas, siempre con revisión humana.
- Tareas de clasificación o extracción en turco con prompts conversacionales: el modelo puede usarse en pipelines ligeros de generación de etiquetas o texto breve en turco, siempre que se valide con datos propios.

## Benchmarks y rendimiento

| Prueba | Bilge-9B-base | omerahat-Bilge-9B-Instruct-TR |
|---|---:|---:|
| ARC-Challenge-TR | 53,0 | **72,5** |
| GSM8K-TR | 55,2 | **75,9** |
| HellaSwag-TR | 39,2 | **79,2** |
| PIQA-TR | 50,2 | **75,0** |
| Media de las cuatro | 49,4 | **75,6** |
| IFEval-TR | 29,4 | **65,7** |
| TurkishMMLU (muestra de 900) | no medido | 47,0 ± 1,7 |

| Comparación diaria (92 preguntas, Q8_0 GGUF, greedy) | Bilge-9B-base | omerahat-Bilge-9B-Instruct-TR |
|---|---:|---:|
| Respuestas que cumplen todas las reglas dadas | 6 / 62 | **45 / 62** |
| Respuestas que repiten el mismo texto | 36 / 92 | **2 / 92** |

Notas del autor: las pruebas se hicieron en modo 0-shot, con plantilla de chat, greedy, sin penalización de repetición y con pesos BF16 en vLLM (excepto TurkishMMLU). El evaluador es código propio del autor y no debe compararse directamente con números de otras model cards. La puntuación de GSM8K-TR es sensible a la instrucción: aproximadamente el 2 % de los datos de entrenamiento contiene una plantilla similar a la del test ("Adım adım çöz", "Sonuç: …"), sin incluir preguntas del test; con una instrucción distinta, la puntuación fue del 72,0 en las mismas 300 preguntas. No se detectó bucle de repetición en 200 preguntas diarias no usadas en entrenamiento ni en otras 178 preguntas.

## Requisitos de hardware

- Inferencia en BF16: el peso completo ocupa aproximadamente 18,1 GB en disco, lo que exige del orden de 18-20 GB de VRAM para pesos más overhead de KV cache; una GPU de 24 GB (L4, A10, RTX 4090) es el mínimo cómodo.
- Inferencia cuantizada: con Q4_K_M o 4 bits se estima una huella en torno a 6-8 GB de VRAM, apta para GPUs de consumo de 8-12 GB (RTX 3060 Ti, RTX 4070) y para portátiles Mac de 16 GB.
- Q8_0 y 8 bits: el propio autor recomienda Q4_K_M o MLX 4 bits en Mac de 16 GB y advierte de que MLX 8 bits puede no caber con varias peticiones simultáneas.
- GPU recomendadas: NVIDIA L4 o A10G de 24 GB para BF16; A100 u H100 no son necesarias para inferencia pero servirían para mayor concurrencia; una RTX 4090 de 24 GB ejecuta BF16 cómodamente.
- Opciones de despliegue: transformers (se indica `transformers>=5`) y vLLM (`vllm serve omer-ahat/omerahat-Bilge-9B-Instruct-TR`), GGUF para llama.cpp/Ollama y MLX para Apple Silicon.
- Latencia y throughput: no disponibles. Las pruebas del autor se hicieron con vLLM en BF16 y greedy, pero no se reportan latencias ni tokens por segundo.
- El entrenamiento completo se realizó en una única NVIDIA L4 de 24 GB, lo que indica que un afinado adicional con LoRA es viable en hardware de consumo o de gama media.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Rendimiento en turco | Disponibilidad |
|---|---:|---|---|---|---|
| omerahat-Bilge-9B-Instruct-TR | 9,03 B | No disponible | Bilge Community 1.0 | ARC-TR 72,5; GSM8K-TR 75,9; IFEval-TR 65,7; TurkishMMLU 47,0 | Hugging Face (completo, GGUF, MLX 4 y 8 bits) |
| BILGEM-AI/Bilge-9B-base | 9 B | No disponible | Licencia de Bilge (no detallada) | ARC-TR 53,0; GSM8K-TR 55,2; HellaSwag-TR 39,2; PIQA-TR 50,2; IFEval-TR 29,4 | Hugging Face |
| Qwen3-8B/9B (modelo base de la familia) | ~8-9 B | No disponible | Licencia de Qwen (no detallada) | No disponible para los benchmarks en turco del autor | Hugging Face |
| Otros instruct en turco de tamaño similar | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación directa con Qwen3 u otros instruct en turco no puede hacerse con rigor porque el autor advierte de que su evaluador es propio; se recomienda reproducir los benchmarks en el entorno objetivo antes de decidir.

## Limitaciones y advertencias

- Puede generar información errónea o inventada; no sustituye asesoramiento médico, legal ni financiero.
- Debilidad en instrucciones de conteo exacto: escribir un número determinado de palabras en negrita o repetir una letra un número concreto de veces.
- Las respuestas largas de explicación y consejo son menos sólidas que las de otros tipos de tarea.
- Tool calling, function calling y agentes multi-paso no se probaron; los ejemplos de entrenamiento tuvieron como máximo 2.048 tokens y no se validó contexto largo.
- Puede afirmar que puede abrir archivos, aunque el modelo es solo de texto y no tiene acceso a archivos, a internet ni a herramientas.
- No se realizó entrenamiento de seguridad separado; el contenido sensible requiere filtrado adicional.
- El modelo se autodescribe correctamente, pero si se le pregunta por detalles del desarrollador puede inventarlos.
- El uso de `repetition_penalty` no está recomendado por el autor y puede degradar las respuestas.
- La licencia TÜBİTAK Bilge Community License 1.0 no es de código abierto estándar; antes de uso comercial revisar LICENSE, NOTICE y TRADEMARK.md. El modelo es un trabajo independiente no respaldado por TÜBİTAK BİLGEM.
- La puntuación de GSM8K-TR es sensible al formato de la instrucción y se midió en una muestra limitada.
- El modelo está optimizado para turco; su rendimiento en inglés u otros idiomas no está documentado con benchmark.
- Los resultados de benchmark del autor no son comparables de forma directa con los de otras model cards.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/omer-ahat/omerahat-Bilge-9B-Instruct-TR
- Versión GGUF: https://huggingface.co/omer-ahat/omerahat-Bilge-9B-Instruct-TR-GGUF
- Versión MLX 4 bits: https://huggingface.co/omer-ahat/omerahat-Bilge-9B-Instruct-TR-MLX-4bit
- Versión MLX 8 bits: https://huggingface.co/omer-ahat/omerahat-Bilge-9B-Instruct-TR-MLX-8bit
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Información de licencia Bilge: https://bilge.gov.tr/license
- Conjuntos de datos citados: MarulAI/Marul-SFT-TR, zonay/turkish-instruct-50k y cisimcik/turkish-chat-max-25k (disponibles en el Hub de Hugging Face)
- Paper, blog o demo adicionales: no disponibles en la información proporcionada
