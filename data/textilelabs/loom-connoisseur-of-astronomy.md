# textilelabs/Loom-Connoisseur-of-Astronomy

## Resumen

Loom Connoisseur of Astronomy es un adaptador de recuperación (retrieval adapter) publicado por Textile Labs que convierte el modelo base Loom Crucible 4.5, de 130 millones de parámetros, en un experto de dominio cerrado sobre astronomía. No se trata de un modelo entrenado de nuevo: el autor indica explícitamente que no hay entrenamiento y que los pesos del modelo base permanecen sin cambios. Lo que se añade es un fichero de notas, `astronomy.loompack`, de 2,2 MB, compuesto por 11.757 notas cortas extraídas de 440 artículos de la Wikipedia en inglés, con un total de 1.013.959 palabras.

El problema que resuelve es acotar y hacer verificable la generación: en lugar de responder de memoria, el sistema busca las notas más relevantes para la consulta y cita las frases que contienen la respuesta junto con su fuente. Cuando la respuesta no está en las notas, el modelo lo declara con la frase "That isn't in my notes on astronomy". Esto lo convierte en un caso de estudio interesante sobre arquitecturas de recuperación aumentada de bajo coste, ejecutables en CPU y totalmente offline.

Es relevante ahora porque demuestra empíricamente que un modelo pequeño con notas de calidad puede superar a un modelo mucho mayor respondiendo de memoria en tareas de consulta factual, aunque el modelo grande siga leyendo mejor las mismas notas cuando se le proporcionan. El conjunto se distribuye con licencia CC BY-SA 4.0 y está pensado para ejecutarse en un portátil de 2019, con un tiempo de respuesta de unos 5 segundos por pregunta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador de recuperación sobre Loom Crucible 4.5 (transformer, arquitectura del base no detallada) |
| Parametros totales | 130M (modelo base, sin cambios) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | No disponible para los pesos; las notas se distribuyen como `.loompack` (2,2 MB) |
| Modelo base | textilelabs/Loom-Crucible-4.5 (relación: adapter) |
| Tamaño del repositorio | 0,5 GB |
| Corpus de notas | 11.757 notas de 440 artículos de Wikipedia en inglés (1.013.959 palabras) |
| Ejecución | CPU, offline, ~5 s por pregunta en un portátil de 2019 |
| Descargas | 84 |
| Fecha de creación | 2026-11-27 |

## Arquitectura y entrenamiento

El modelo no introduce entrenamiento nuevo. La model card es explícita: "No training: it is Loom Crucible 4.5 (130M parameters, unchanged) plus one notes file". Por tanto, la arquitectura efectiva es la del modelo base Loom Crucible 4.5, entrenado desde cero por Textile Labs, sobre el que se aplica un mecanismo de recuperación externo. El adaptador consiste en un pipeline que, ante una consulta, busca las notas más relevantes dentro del `.loompack` y devuelve las frases que responden a la pregunta, acompañadas de su línea de fuente.

El corpus de notas se construyó a partir de 440 artículos de la Wikipedia en inglés sobre astronomía, descargados en noviembre de 2026, reorganizados en secciones con eliminación de guías de pronunciación, fórmulas y listas de referencias. No se documentan en la información disponible detalles sobre el mecanismo de búsqueda, el tamaño de los embeddings, la estrategia de indexación ni si existe reranking. Tampoco se especifican datos sobre el entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO).

La innovación destacable es la separación estricta entre conocimiento y generación: el modelo no resume ni parafrasea, sino que cita oraciones literales de sus notas. Esto hace que las respuestas sean auditables y que el sistema pueda rechazar preguntas fuera de dominio de forma controlada.

## Capacidades

- Recuperación factual sobre astronomía: localiza la nota relevante y cita la frase que contiene la respuesta, con su fuente.
- Citación de fuentes: cada respuesta incluye la línea de origen dentro de las notas.
- Abstención explícita: responde "That isn't in my notes on astronomy" cuando la respuesta no está en el corpus.
- Ejecución en CPU y offline: no requiere GPU ni conexión a internet una vez descargados el modelo y las notas.
- Servidor local compatible con APIs: expone endpoints estilo Ollama (`/api/chat`) y estilo OpenAI (`/v1/chat/completions`) en `http://127.0.0.1:11435` bajo el identificador `loom-connoisseur-of-astronomy`.
- No soporta, según el autor: resumen, comparación de documentos, matemáticas, escritura creativa ni opiniones.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Consulta astronómica de referencia rápida: un aficionado pregunta por la magnitud aparente de un objeto o la clasificación de una variable y el sistema devuelve la frase exacta de la nota con su fuente, sin riesgo de paráfrasis incorrecta.
- Asistente de estudio con trazabilidad: un estudiante revisa conceptos de astronomía y puede verificar cada respuesta contra la fuente citada, lo que facilita el aprendizaje autónomo y la detección de lagunas.
- Base para un chat local sin conexión: en entornos con conectividad restringida (observatorios de campo, aulas sin red), el modelo se ejecuta íntegramente en CPU y sirve respuestas desde su corpus local.
- Integración en herramientas existentes vía API compatible: al exponer endpoints estilo Ollama y OpenAI, puede conectarse a clientes ya existentes sin adaptadores adicionales, útil para prototipos de asistentes de dominio.
- Filtro de preguntas fuera de dominio: el mecanismo de abstención permite usar el modelo como primera línea de triaje en un sistema mayor, derivando a otros componentes las consultas que no cubre.
- Demostración educativa de RAG de bajo coste: sirve para ilustrar en cursos y talleres cómo un modelo de 130M con recuperación supera a modelos mucho mayores respondiendo de memoria en tareas factuales.
- Punto de partida para connoisseurs propios: con el Loom Connoisseur Maker se pueden construir adaptadores equivalentes sobre notas propias (apuntes, manuales) siguiendo el mismo patrón.

## Benchmarks y rendimiento

Resultados medidos el 2026-11-27 sobre un examen congelado de astronomía (16 hechos, 4 explicaciones y 6 preguntas cuya respuesta no está en las notas), redactado a partir de los artículos de Wikipedia antes de cualquier ajuste:

| Métrica | Resultado |
|---|---|
| Hechos respondidos correctamente | 15 / 16 |
| Explicaciones (60 % de los puntos clave) | 3 / 4 |
| Respuestas "not in my notes" correctas | 5 / 5 (una prueba adicional descartada) |

Comparativa con Gemma 4 (e4b, ~4B parámetros efectivos, ~30 veces mayor), mismas preguntas y versión anterior de las notas:

| Modelo | Hechos (16) | Falsos negativos detectados (20) |
|---|---|---|
| Loom Connoisseur | 15 / 16 | — |
| Gemma 4 de memoria | 4 / 16 | 0 / 20 |
| Gemma 4 con las mismas notas | 15 / 16 | 20 / 20 |
| Connoisseurs (seis campos, agregado) | 58 / 84 | 16 / 20 |
| Gemma 4 solo (seis campos) | 42 / 84 | 0 / 20 |
| Gemma 4 con notas (seis campos) | 69 / 84 | 20 / 20 |

La puntuación se calcula sobre el texto mostrado al usuario (nunca sobre la línea de fuente) mediante coincidencia de palabras clave contra respuestas redactadas antes de las pruebas. El autor concluye que un modelo pequeño con buenas notas supera a uno grande respondiendo de memoria, pero que el grande sigue leyendo mejor las mismas notas.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo base de 130M y las notas de 2,2 MB están pensados para ejecutarse en CPU.
- GPU recomendadas: no aplica; no se documenta despliegue en GPU.
- Consumer GPU: irrelevante para el caso de uso previsto; el sistema funciona en CPU.
- Despliegue: exclusivamente mediante el Loom Runtime (`pip install` del wheel `loom_runtime-1.0.0-py3-none-any.whl` y `loom run astronomy`) o el Loom Connoisseur Maker. El autor advierte que Ollama, llama.cpp y LM Studio no pueden ejecutar un connoisseur porque necesitan la búsqueda sobre las notas.
- Latencia: aproximadamente 5 segundos por pregunta en un portátil de 2019.
- Throughput: no disponible.
- Almacenamiento: repositorio de 0,5 GB; notas de 2,2 MB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Loom Connoisseur of Astronomy | 130M (base sin cambios) | No disponible | Recuperación sobre notas + citación | CC BY-SA 4.0 | Hugging Face + Loom Runtime |
| Loom Crucible 4.5 (base) | 130M | No disponible | Modelo generativo desde cero | MIT | Hugging Face |
| Gemma 4 (e4b) | ~4B efectivos | No disponible | Modelo generativo de propósito general | No disponible en la información | No disponible en la información |

La comparación directa con Gemma 4 solo está documentada en la propia model card y se limita a la tarea de respuesta factual con y sin notas; no hay datos de benchmarks estándar (MMLU, HumanEval, GSM8K) para ninguno de los dos en la información disponible.

## Limitaciones y advertencias

- Solo es competente en preguntas de consulta cuya respuesta esté escrita literalmente en una frase de sus notas; el rendimiento cae con formulaciones coloquiales frente a las de manual.
- Las explicaciones son oraciones citadas, no texto propio; no resume, no compara documentos, no hace matemáticas, no escribe ni opina.
- Su conocimiento se limita a 440 artículos de astronomía de la Wikipedia en inglés descargados en noviembre de 2026; cualquier tema fuera de ese corpus queda fuera de alcance.
- Idioma: solo inglés; no se documenta soporte multilingüe.
- Riesgo de alucinación: reducido por diseño al citar fuentes, pero la selección de la nota relevante puede fallar y devolver una cita que no responde a la pregunta.
- Licencia CC BY-SA 4.0: permite uso comercial con atribución a los contribuyentes de Wikipedia y obligación de compartir igual; conviene revisar las implicaciones antes de integrarlo en productos propietarios.
- Dependencia del Loom Runtime: no funciona en stacks estándar como Ollama, llama.cpp o LM Studio, lo que limita la portabilidad y la integración en infraestructuras existentes.
- No se documentan sesgos específicos, pero al derivar de Wikipedia en inglés hereda los sesgos de cobertura y redacción de esa fuente.
- No hay datos publicados sobre cuantización, contexto máximo ni comportamiento en producción a escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/textilelabs/Loom-Connoisseur-of-Astronomy
- Modelo base Loom Crucible 4.5: https://huggingface.co/textilelabs/Loom-Crucible-4.5
- Loom Runtime: https://huggingface.co/textilelabs/Loom-Runtime
- Loom Connoisseur Maker: https://huggingface.co/textilelabs/Loom-Connoisseur-Maker
- Notas en formato `.loompack`: https://huggingface.co/textilelabs/Loom-Connoisseur-of-Astronomy/resolve/main/astronomy.loompack
- Vídeo de presentación: https://huggingface.co/textilelabs/Loom-Connoisseur-of-Astronomy/resolve/main/loom-connoisseurs-film.mp4
