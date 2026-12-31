# Sumit67/llama-indian-history-v4

## Resumen

Llama Indian History v4 es un adaptador LoRA de tipo PEFT desarrollado por Sumit67 sobre el modelo base unsloth/Llama-3.2-3B-Instruct. Su propósito es ajustar las respuestas del modelo base para contestar preguntas de historia de la India con un estilo claro y cercano al de un libro de texto. No se distribuyen pesos completos: el repositorio, de 0,1 GB, contiene únicamente los tensores del adaptador en formato safetensors, que deben cargarse junto al modelo base.

El adaptador se entrenó con 3.111 pares pregunta-respuesta del dataset `wizardoftrap/indianHistoryEnhanced`, descrito por el autor como basado en contenido NCERT. La ficha del proyecto evalúa el resultado con una prueba interna de 45 preguntas factuales y recomienda explícitamente usar el adaptador junto con recuperación (RAG): con recuperación responde correctamente 44 de 45 preguntas, mientras que en modo aislado baja a 34 de 45, solo dos por encima del modelo base sin ajustar (32 de 45). Es relevante ahora como ejemplo de adaptador de bajo coste para dominios concretos, pero su utilidad práctica está acotada por el tamaño del modelo base, el idioma (solo inglés) y la ausencia de una licencia clara en el dataset de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder-only (Llama 3.2 3B Instruct) |
| Parametros totales | No disponible para el adaptador; el modelo base tiene 3.000 millones de parámetros (dato del modelo base, no del adaptador) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la ficha; heredada de Llama 3.2 3B Instruct |
| Tipos de cuantizacion | El adaptador se entrenó con QLoRA en 4 bits; no se indican formatos de cuantizacion distribuidos para el adaptador |
| Idiomas soportados | Inglés (en) |
| Licencia | llama3.2 (heredada del modelo base) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA; el repo contiene la configuración y los tensores adaptados) |
| Libreria | peft |
| Modelo base | unsloth/Llama-3.2-3B-Instruct |
| Dimension del repo | 0,1 GB |
| Tarea (pipeline) | text-generation |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Llama-3.2-3B-Instruct, un transformer decoder-only de 3.000 millones de parámetros optimizado para instrucciones y conversación. El ajuste se realizó con QLoRA en 4 bits, rango 16, alpha 32, tasa de aprendizaje 1e-4 y 2 épocas. No se documenta el número total de tokens procesados, la composición exacta del dataset ni si hubo etapas adicionales de RLHF o DPO específicas para el adaptador.

Los datos de entrenamiento proceden de 3.111 pares pregunta-respuesta del dataset `wizardoftrap/indianHistoryEnhanced`, tras eliminar las filas que hacían referencia a pasajes fuente inexistentes o que no trataban sobre la India. El dataset se describe como basado en contenido NCERT y no especifica licencia. La pérdida sobre 164 filas reservadas baja de 2,32 con el modelo base a 1,66 con el adaptador, lo que refleja una mejora de ajuste al estilo y formato de las respuestas, aunque la prueba factual muestra que sin recuperación el margen frente al base es pequeño.

## Capacidades

- Generación de texto en inglés con estilo explicativo y de libro de texto sobre historia de la India.
- Respuesta a preguntas factuales sobre historia india (dinastías, fechas, causas, personajes), con un acierto del 44/45 en la prueba interna cuando se apoya en recuperación.
- Conversación de un solo turno o multi-turno limitada al modelo base Llama 3.2 3B Instruct (instrucciones generales, resumen, preguntas y respuestas).
- Compatibilidad con pipelines de generación aumentada por recuperación (RAG): el autor recomienda explícitamente pasar el contexto recuperado al prompt.
- Soporte de tool calling, agentes y razonamiento multi-paso: no documentado en la ficha; depende del modelo base, no está verificado para el adaptador.
- Capacidades multilingües: solo inglés; no se documenta soporte de otros idiomas.
- Capacidades especiales (visión, audio, modo de razonamiento explícito): no disponibles.

## Casos de uso

- Asistente educativo de historia india en inglés: el adaptador responde a preguntas de estudiantes con un estilo de texto académico; conviene combinarlo con un índice documental (por ejemplo, apuntes NCERT) y pasar los fragmentos recuperados en el prompt, escenario en el que la prueba interna alcanza 44/45.
- Chatbot de apoyo a docentes: generación de resúmenes y explicaciones sobre movimientos, dinastías o eventos para usar como borrador en material didáctico, revisando las fechas y nombres antes de publicar.
- Sistema RAG para consulta de archivo histórico: indexar textos sobre historia india y usar el adaptador para redactar la respuesta final a partir de los fragmentos recuperados, lo que reduce las alucinaciones frente al uso aislado.
- Generación de preguntas y respuestas de práctica: el adaptador puede redactar cuestionarios y respuestas modelo a partir de temario NCERT para plataformas de repaso; el formato de respuesta libro de texto reduce el trabajo de edición posterior.
- Prototipado rápido con recursos limitados: al ser un adaptador de 0,1 GB sobre un modelo de 3.000 millones de parámetros, permite experimentar con ajuste de dominio en una GPU de consumo (cuantizado a 4 bits) sin servir modelos de mayor tamaño.
- Filtrado y clasificación previa en pipelines de contenido educativo: usar el modelo para etiquetar o reescribir preguntas de historia india en un pipeline de curación de datos, aprovechando que el adaptador ya está alineado con la terminología del dominio.
- Demostración de QLoRA para equipos de investigación: replicar el flujo de 4-bit QLoRA con rango 16 sobre un modelo base pequeño para validar metodología de adaptación de dominio antes de escalar a modelos mayores.

## Benchmarks y rendimiento

La prueba publicada por el autor consiste en 45 preguntas factuales escritas por el propio proyecto, puntuadas según si aparece la respuesta clave. El autor advierte de que es una prueba interna pequeña, no un benchmark estándar.

| Configuracion | Aciertos |
|---|---|
| Este adaptador + recuperación | 44 / 45 |
| Modelo base + recuperación | 43 / 45 |
| Este adaptador sin recuperación | 34 / 45 |
| Modelo base sin recuperación | 32 / 45 |

| Metrica | Valor |
|---|---|
| Pérdida en 164 filas reservadas (modelo base) | 2,32 |
| Pérdida en 164 filas reservadas (este adaptador) | 1,66 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K ni similares) en la información disponible.

## Requisitos de hardware

- El adaptador ocupa 0,1 GB en disco; el requisito real lo marca el modelo base Llama-3.2-3B-Instruct.
- VRAM estimada para el modelo base en full precision (FP16/BF16): en torno a 6-7 GB más overhead de activaciones; no se documenta una cifra oficial en la ficha.
- VRAM estimada en 4 bits: el reparto exacto no se indica; el autor indica que el modelo base se puede cargar con `device_map="auto"`, lo que permite ejecución en GPU de consumo si cabe en memoria.
- GPU recomendadas: no disponibles en la información del modelo. Para el modelo base de 3B, cualquier GPU con al menos 8 GB de VRAM en cuantización de 4 bits es, en principio, suficiente, pero este dato no viene de la ficha.
- Opciones de despliegue: el autor muestra un script con `transformers` + `peft` (`PeftModel.from_pretrained`). vLLM, llama.cpp, Ollama o TGI no están documentados para el adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han documentado comparativas con otros adaptadores de dominio sobre Llama 3.2 3B Instruct en la información disponible. La única comparación publicada es frente al propio modelo base, ya recogida en la sección de benchmarks.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| llama-indian-history-v4 | Adaptador LoRA sobre 3B (rango 16) | No disponible (heredado del base) | llama3.2 | Hugging Face |
| unsloth/Llama-3.2-3B-Instruct (base) | 3.000 millones | Heredado de Llama 3.2 | llama3.2 | Hugging Face |
| Otros adaptadores de dominio sobre el mismo base | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El propio autor advierte de que el modelo puede afirmar detalles erróneos con seguridad, incluso con recuperación: nombres, fechas y causas fallan con frecuencia en modo aislado.
- La prueba de evaluación es interna (45 preguntas redactadas por el proyecto) y no un benchmark; el margen frente al modelo base sin recuperación es de solo 2 respuestas correctas (34 frente a 32).
- Idioma: solo inglés; no se documenta soporte de otros idiomas, incluido el español.
- Riesgo de alucinación en datos históricos; el autor indica explícitamente que no debe citarse como fuente y que los hechos importantes deben verificarse aparte.
- Licencia: el adaptador hereda la licencia llama3.2 del modelo base, pero el dataset de entrenamiento (`wizardoftrap/indianHistoryEnhanced`) no declara licencia; el autor recomienda comprobarlo antes de un uso comercial.
- Tamaño del modelo base limitado (3.000 millones de parámetros), lo que condiciona la calidad del razonamiento y la longitud de las respuestas complejas.
- Longitud de contexto no documentada en la ficha; debe consultarse la del modelo base.
- No se documenta soporte de tool calling, agentes, visión ni audio para este adaptador.
- El modelo tiene 0 descargas y 0 likes en el momento de redactar la ficha; es un proyecto con validación escasa por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sumit67/llama-indian-history-v4
- Modelo base: https://huggingface.co/unsloth/Llama-3.2-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/wizardoftrap/indianHistoryEnhanced
- Librería PEFT: https://huggingface.co/docs/peft
