# rafiki-ai-paneotech/grounded-answer-judge

## Resumen

Grounded answer judge es un clasificador de pares (sección aprobada, oración de respuesta) desarrollado por Rafiki AI (PANEOTECH) para detectar respuestas no fundamentadas en asistentes conversacionales con recuperación (RAG). Dada una sección de un documento aprobado por la organización y una frase de la respuesta del agente, el modelo emite una de tres etiquetas: `supported` (la sección respalda la frase), `contradicted` (la sección dice algo distinto) o `not_in_document` (la frase añade información ausente en la sección).

El modelo parte de `jhu-clsp/mmBERT-small`, un encoder multilingüe de unos 140 millones de parámetros, ajustado de extremo a extremo como clasificador de tres clases con un máximo de 256 tokens. Su rasgo diferencial es el enfoque cross-lingual: la sección y la oración pueden estar en idiomas distintos (por ejemplo, manual en inglés y respuesta en kiswahili), un escenario habitual en servicios públicos de África oriental.

Es relevante ahora porque propone una alternativa ligera y ejecutable en CPU (0,30 s de mediana por frase) a los jueces basados en LLM generativos, con un umbral calibrado (0,77) para obtener alta precisión en la detección de respuestas no fundamentadas. La licencia MIT facilita su integración en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), clasificador de pares de 3 clases |
| Parámetros totales | 140.642.691 (~140 M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens (sección primero, después la oración) |
| Tipos de cuantización | No disponible (publicado en float32 safetensors) |
| Idiomas soportados | Inglés (en), kiswahili (sw), francés (fr) |
| Licencia | MIT (fine-tune y modelo base) |
| Formato de pesos | Safetensors (float32, 563 MB) |

## Arquitectura y entrenamiento

El modelo se construye sobre `jhu-clsp/mmBERT-small` (revisión `abc32620`, licencia MIT), un encoder transformer de la familia ModernBERT, y se ajusta de extremo a extremo como clasificador de secuencias de tres etiquetas (`supported`, `contradicted`, `not_in_document`). La entrada concatena primero la sección del documento aprobado y después la oración a evaluar, con un límite de 256 tokens. La decisión de "no soportado" se toma cuando P(`contradicted`) + P(`not_in_document`) alcanza o supera el umbral de 0,77, seleccionado sobre servicios de validación no vistos para obtener un 95 % de precisión.

Los datos de entrenamiento son completamente sintéticos y no incluyen datos de clientes: 2.500 pares generados por un script con semilla (`code/make_grounded_train.py`) a partir de texto redactado con asistencia de IA para esta publicación. El corpus simula 20 servicios públicos ficticios con hechos organizados en slots (oficina, documentos, días de apertura, duración, tarifa, elegibilidad, aprobador, canal), escritos como secciones aprobadas en inglés, kiswahili y francés, junto con oraciones de respuesta en los tres idiomas que reformulan, cambian, niegan o añaden hechos. La validación usa tres servicios completos retenidos (374 pares), con precisión 0,95 y recall 0,94 en el umbral 0,77. El entrenamiento empleó 3 épocas, AdamW, tasa de aprendizaje 4e-5, tamaño de lote 16, semilla fija, ejecutado en CPU en 90 minutos.

## Capacidades

- Clasificación de pares (sección de documento, oración de respuesta) en tres etiquetas: `supported`, `contradicted` y `not_in_document`.
- Detección de respuestas no fundamentadas con agregación de las dos clases negativas en un veredicto "unsupported".
- Evaluación cross-lingual: la sección y la oración pueden estar en idiomas distintos entre inglés, kiswahili y francés.
- Comprobación de hechos concretos: tarifas, fechas, plazos, oficinas, requisitos, responsables, canales de contacto.
- Detección de omisiones o adiciones indebidas: líneas de contacto inventadas, promesas de aprobación, excepciones y requisitos extra.
- Ejecución en CPU con latencia de 0,30 s (mediana) por oración.
- Pensada como capa de registro y señalización para revisión humana, no como filtro automático.

## Casos de uso

- Atención al ciudadano en ventanilla pública: un asistente responde consultas sobre trámites a partir de manuales aprobados y el clasificador señala qué frases de la respuesta carecen de respaldo documental, para que un supervisor las revise antes de que la conversación continúe.
- Servicios públicos en kiswahili con documentación en inglés: el caso principal de uso; una respuesta en kiswahili generada a partir de una sección en inglés se verifica en el mismo paso, permitiendo mantener un solo repositorio de manuales en inglés sin renunciar al control de calidad en kiswahili.
- Registro de auditoría en asistentes RAG: el modelo puntúa cada oración de las respuestas emitidas y almacena los casos con alta probabilidad de ser no fundamentados, construyendo una lista priorizada de respuestas a revisar por calidad documental.
- Detección de contradicciones en chatbots de clínicas o escuelas: comprobar que la respuesta sobre horarios, plazos de matrícula o requisitos sanitarios no altera la fuente (por ejemplo, cambiando una fecha o un requisito), señalando discrepancias para revisión humana.
- Investigación sobre grounding cross-lingual: el modelo sirve como punto de partida y línea base para estudiar la detección de alucinaciones en lenguas africanas y diseño de jueces ligeros comparados con jueces generativos.
- Segunda opinión en pipelines de agentes: integrado como paso de verificación en flujos multi-paso, marca oraciones de salida para revisión, complementando al `grounded-figure-judge` que cubre únicamente cifras.
- Clasificación de respuestas de centros de llamadas de servicios financieros comunitarios (SACCO) o mercados: tras un prompt con la sección pertinente al trámite, el juez señala frases que añaden información no documentada (contactos, promesas, excepciones).

## Benchmarks y rendimiento

Conjunto retenido (`data/heldout.jsonl`): 260 pares (sección, oración) de 40 secciones ficticias (condado, clínica, agua, escuela, SACCO, mercado, registro civil), con 90 oraciones soportadas, 85 contradichas y 85 no presentes en el documento; 146 pares (56 %) son cross-language. Medición del 24 de diciembre de 2026. "Unsupported" = contradicha o no presente en el documento.

| Modelo o método | Precisión (unsupported) | Recall (unsupported) | F1 | Precisión global | Soporte marcado como no soportado |
|---|---|---|---|---|---|
| Solapamiento de palabras (umbral en validación) | 0,63 | 0,65 | 0,64 | 52 % | 66 / 90 |
| `grounded-figure-judge` (solo cifras) | 0,81 | 0,56 | 0,66 | 63 % | 22 / 90 |
| **Grounded answer judge (umbral 0,77)** | 0,79 | **0,85** | **0,82** | **75 %** | 39 / 90 |

Desglose de aciertos del modelo: detectó 62 de 85 contradicciones y 83 de 85 hechos ausentes (contacto añadido 14/14, requisito añadido 24/24, promesa añadida 17/18, excepción añadida 18/19, conocimiento general 9/9). Pares en el mismo idioma: 83 % correctos; cross-language: 70 %. Las tres etiquetas exactas de forma simultánea: 55 %.

## Requisitos de hardware

- Memoria de inferencia: el modelo en float32 ocupa unos 563 MB de pesos; con overhead de activaciones y KV cache de encoder, estimación práctica por debajo de 2 GB de RAM o VRAM.
- GPU: no requiere GPU; se ejecuta en CPU (latencia medida de 0,30 s por oración). Cualquier GPU con al menos 2 GB de VRAM puede alojarlo, aunque no se han publicado mediciones de throughput en GPU.
- GPU consumer: cabe holgadamente en cualquier tarjeta moderna (RTX 3060, RTX 4090, etc.) y en entornos sin GPU.
- Opciones de despliegue: `transformers` (requiere soporte ModernBERT, versión 4.48 o posterior; entrenado con 5.19.0), `torch`; inferencia ejecutable en CPU; compatible con Text Embeddings Inference (según los tags del repositorio) y endpoints compatibles.
- Latencia: mediana de 0,30 s por oración en CPU (entorno compartido). Throughput en GPU no disponible.

## Comparativa con modelos similares

No se dispone de modelos directamente comparables en la misma categoría (clasificadores ligeros de grounding cross-lingual). La referencia más cercana es el propio `grounded-figure-judge` del mismo autor.

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Rendimiento (held-out) |
|---|---|---|---|---|---|
| Grounded answer judge | ~140 M | 256 tokens | Clasificador 3 clases, cross-lingual (en, sw, fr) | MIT | F1 0,82 en unsupported; 75 % precisión global |
| `grounded-figure-judge` | No disponible | No disponible | Detección de cifras no fundamentadas | No disponible | 0,81 precisión; 0,56 recall; 0,66 F1 |
| Solapamiento léxico (baseline) | No aplica | No aplica | Similitud de palabras | No aplica | F1 0,64; 52 % precisión global |

## Limitaciones y advertencias

- **Falsos positivos elevados en respuestas soportadas**: marca 39 de las 90 oraciones correctamente soportadas como no soportadas. Paráfrasis (14/27 aciertos), resúmenes (4/8) y respuestas sí/no (7/17) se confunden con frecuencia; traducciones (23/34). Secciones en inglés respondidas en kiswahili: 66 % correctas. Es demasiado ruidoso para bloquear o reescribir respuestas por sí solo; debe usarse para registrar y señalar oraciones a revisión humana.
- **Contradicciones de una sola palabra**: lado débil del modelo (oficina incorrecta 2/5, persona incorrecta 5/10, fecha incorrecta 0/2).
- **Confusión entre `contradicted` y `not_in_document`**: 49 de los 85 hechos añadidos se clasifican como contradichos; conviene leer ambas etiquetas como un único veredicto "unsupported".
- **Ventana limitada**: solo 256 tokens; se le debe pasar la sección exacta que usó el agente, no un manual completo.
- **Datos sintéticos**: el entrenamiento usa 20 servicios públicos ficticios generados con asistencia de IA; el conjunto retenido es pequeño y redactado por un escritor separado con apoyo de IA, no por hablantes nativos de todos los idiomas. Es necesario medir con los documentos propios antes de confiar en producción.
- **Fuera de alcance**: verificación legal, médica o financiera; el modelo contrasta la frase contra la sección dada, no contra el mundo real. No cubre idiomas fuera de inglés, kiswahili y francés.
- **Licencia MIT**: permite uso comercial sin restricciones relevantes más allá de la atribución; tanto el modelo base como el fine-tune son MIT.
- **Sesgos**: no documentados de forma explícita; el riesgo derivado del dataset sintético (servicios públicos ficticios) puede infrarrepresentar dominios y estilos reales.

## Enlaces

- Hugging Face: https://huggingface.co/rafiki-ai-paneotech/grounded-answer-judge
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Modelo relacionado (`grounded-figure-judge`): https://huggingface.co/rafiki-ai-paneotech/grounded-figure-judge
- Paper referencia: arXiv:2509.06888
- Repositorio de código (según la model card, scripts en `code/`): https://huggingface.co/rafiki-ai-paneotech/grounded-answer-judge/tree/main
