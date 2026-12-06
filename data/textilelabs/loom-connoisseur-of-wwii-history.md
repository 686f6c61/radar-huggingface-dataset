# textilelabs/Loom-Connoisseur-of-WWII-History

## Resumen

Loom Connoisseur of WWII History es un sistema de recuperación aumentada (RAG) empaquetado como si fuera un modelo conversacional, publicado por Textile Labs. No entrena ningún parámetro nuevo: reutiliza el modelo base Loom Crucible 4.5 (130M de parámetros, entrenado desde cero por el mismo laboratorio) y le acopla un fichero de notas (`wwii-history.loompack`, 2,7 MB) con 14.110 fragmentos cortos extraídos de 292 artículos de la Wikipedia en inglés sobre la Segunda Guerra Mundial, que suman 1.278.204 palabras.

El sistema responde localizando las notas más relevantes para la pregunta y citando las frases que contienen la respuesta, junto con su fuente. Cuando no encuentra nada en sus notas, devuelve explícitamente "That isn't in my notes on World War II history". Está diseñado para ejecutarse en CPU, sin conexión y con una latencia de unos 5 segundos por pregunta en un portátil de 2019.

Su relevancia es doble: por un lado, demuestra que un modelo de 130M parámetros con un corpus bien curado puede superar a un modelo 30 veces mayor (Gemma 4 e4b) respondiendo de memoria en preguntas factuales (13/16 frente a 5/16); por otro, introduce un formato de distribución propio (los "connoisseurs" y el runtime Loom) que no es compatible con Ollama, llama.cpp ni LM Studio estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Loom Crucible 4.5, transformer, sin confirmar en la informacion) |
| Parametros totales | 130M (modelo base, sin cambios) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | cc-by-sa-4.0 (notas: CC BY-SA 4.0, Wikipedia; runtime y modelo base: MIT) |
| Formato de pesos | no disponible (el adaptador se distribuye como `wwii-history.loompack`, 2,7 MB; el modelo base se descarga aparte) |

## Arquitectura y entrenamiento

No hay entrenamiento ni ajuste fino: el adaptador es un fichero de notas, no un conjunto de pesos. El modelo base Loom Crucible 4.5 (130M parámetros) se mantiene intacto y se combina con un índice de recuperación sobre 14.110 notas cortas derivadas de 292 artículos de la Wikipedia inglesa (1,27M de palabras), reorganizadas conservando las secciones y eliminando guías de pronunciación, fórmulas y listas de referencias.

El pipeline de respuesta combina búsqueda sobre las notas con extracción de las frases que responden a la consulta, mostrando siempre la fuente. No se especifican en la información disponible detalles sobre el tipo de índice, el tokenizador ni el mecanismo exacto de selección de frases. El runtime Loom (versión 1.0.0, wheel de Python) es el encargado de ejecutar esta búsqueda y expone una API local en `http://127.0.0.1:11435` compatible con los endpoints `/api/chat` (estilo Ollama) y `/v1/chat/completions` (estilo OpenAI), con el identificador de modelo `loom-connoisseur-of-wwii-history`.

## Capacidades

- Respuesta factual con recuperación: localiza la nota relevante y cita la frase que responde, con su fuente.
- Abstención explícita: devuelve "That isn't in my notes on World War II history" cuando la respuesta no está en el corpus.
- Trazabilidad: cada respuesta muestra la línea de origen de la nota.
- Ejecución en CPU y sin conexión, con latencia de aproximadamente 5 segundos por pregunta en un portátil de 2019.
- Servidor local compatible con clientes Ollama y OpenAI mediante el runtime Loom.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, matemáticas, escritura ni opiniones (limitaciones declaradas por el autor).
- Solo inglés.

## Casos de uso

- Consulta histórica de referencia rápida: un estudiante o aficionado pregunta por fechas, nombres, operaciones o tratados de la Segunda Guerra Mundial y obtiene la frase exacta de la Wikipedia con su fuente, sin necesidad de conexión.
- Verificación de datos en entornos sin red: archivos, museos o aulas con equipos aislados pueden desplegar el sistema en local para consultar hechos históricos concretos.
- Docencia y talleres sobre RAG: sirve como ejemplo mínimo y reproducible de recuperación aumentada con abstención y citación de fuentes, ejecutable en hardware modesto.
- Asistente de escritura histórica con control de fuentes: el autor consulta hechos puntuales y recibe la cita textual que puede incorporar a su texto, evitando alucinaciones porque el sistema se abstiene si no encuentra la nota.
- Demo de despliegue local con API compatible OpenAI: permite integrar el sistema en prototipos que ya hablan con la API de OpenAI cambiando solo la URL base y el nombre del modelo.
- Evaluación comparativa de estrategias de recuperación: el examen congelado de 16 hechos, 4 explicaciones y 4 preguntas sin respuesta en las notas permite medir cambios en el corpus o en el índice sin reentrenar nada.
- Creación de nuevos "connoisseurs" con el Loom Connoisseur Maker: el mismo flujo sirve para empaquetar apuntes de curso, manuales o temas de afición en un asistente local con citas.

## Benchmarks y rendimiento

Resultados medidos el 2026-11-27 sobre un examen congelado de la Segunda Guerra Mundial (16 hechos, 4 explicaciones y 4 preguntas cuya respuesta no está en las notas), redactado a partir de los artículos de Wikipedia antes de cualquier ajuste. La puntuación se calcula sobre el texto mostrado al usuario (nunca sobre la línea de fuente) mediante coincidencia de palabras clave contra respuestas redactadas antes de la prueba.

| Prueba | Loom Connoisseur | Gemma 4 (e4b, ~4B) de memoria | Gemma 4 con las mismas notas |
|---|---|---|---|
| Hechos correctos | 13 / 16 | 5 / 16 | 13 / 16 |
| Explicaciones (60% de puntos clave) | 2 / 4 | no disponible | no disponible |
| Dice "no está en mis notas" cuando falta | 2 / 2 | 0 / 20 | 20 / 20 |
| Total en los seis campos (hechos) | 58 / 84 | 42 / 84 | 69 / 84 |
| Total en los seis campos (abstención) | 16 / 20 | 0 / 20 | 20 / 20 |

Nota del autor: dos de las cuatro preguntas sin respuesta se retiraron del test porque sus respuestas aparecían en el corpus ampliado probado. El modelo pequeño con buenas notas supera al grande respondiendo de memoria, pero el grande leyendo las mismas notas las aprovecha mejor.

## Requisitos de hardware

- VRAM estimada: no aplica en el modo principal; el sistema está pensado para ejecutarse en CPU. No se especifica el consumo de memoria del modelo de 130M ni del índice de notas.
- GPU recomendadas: no disponibles; no se documenta soporte GPU.
- Cabe en cualquier portátil consumer: el autor cita un portátil de 2019 como referencia, con unos 5 segundos por pregunta.
- Despliegue: runtime Loom (`pip install` del wheel `loom_runtime-1.0.0-py3-none-any.whl`, comando `loom run wwii-history`) o la aplicación Loom Connoisseur Maker. Ollama, llama.cpp y LM Studio estándar no pueden ejecutar un connoisseur porque requieren la búsqueda sobre las notas.
- API local: `http://127.0.0.1:11435` con endpoints estilo Ollama (`/api/chat`) y OpenAI (`/v1/chat/completions`).
- Latencia y throughput: aproximadamente 5 s por pregunta en el portátil de referencia; no se publican cifras de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Loom Connoisseur of WWII History | 130M (base sin cambios) + notas de 2,7 MB | no disponible | RAG local con citas y abstención | cc-by-sa-4.0 (notas), MIT (runtime y base) | Hugging Face, runtime Loom |
| Loom Crucible 4.5 | 130M | no disponible | Modelo base generativo | MIT | Hugging Face |
| Gemma 4 (e4b) | ~4B efectivos | no disponible | LLM generativo de memoria | no disponible en esta ficha | Google |
| Ollama / llama.cpp con un LLM pequeño | variable | variable | Inferencia local sin recuperación integrada | según modelo | Amplia |

La comparación directa publicada por el autor es contra Gemma 4 e4b: 13/16 frente a 5/16 en hechos respondiendo de memoria, y empate a 13/16 cuando Gemma 4 recibe las mismas notas. No se dispone de datos de otros sistemas RAG comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo responde bien a preguntas de consulta cuya respuesta esté escrita en una frase de sus notas; es más débil con lenguaje coloquial que con lenguaje de manual.
- Las explicaciones son frases citadas, no texto propio: no resume, no compara documentos, no calcula, no redacta ni opina.
- Su conocimiento se limita a 292 artículos de la Wikipedia inglesa recuperados en noviembre de 2026; cualquier hecho posterior o ausente queda fuera.
- Solo inglés.
- Riesgo de alucinación bajo por diseño (se abstiene si no encuentra la nota), pero la recuperación puede seleccionar una nota poco relevante y citar una frase que no responde exactamente.
- La licencia cc-by-sa-4.0 de las notas obliga a atribuir a los contribuyentes de Wikipedia y a compartir bajo la misma licencia; el uso comercial exige revisar el cumplimiento del share-alike.
- No es ejecutable en Ollama, llama.cpp ni LM Studio estándar: depende del runtime Loom o del Connoisseur Maker.
- El repositorio tiene 88 descargas y 0 likes en el momento de la consulta; es un proyecto de nicho con poca validación externa.
- La model card incluye un bloque de listado de artículos que aparece vacío ("All 0 Wikipedia articles"), lo que impide auditar la composición exacta del corpus.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/textilelabs/Loom-Connoisseur-of-WWII-History
- Modelo base Loom Crucible 4.5: https://huggingface.co/textilelabs/Loom-Crucible-4.5
- Runtime Loom (wheel): https://huggingface.co/textilelabs/Loom-Runtime/resolve/main/loom_runtime-1.0.0-py3-none-any.whl
- Loom Connoisseur Maker: https://huggingface.co/textilelabs/Loom-Connoisseur-Maker
- Descarga del Maker (zip): https://huggingface.co/textilelabs/Loom-Connoisseur-Maker/resolve/main/loom-connoisseur-maker.zip?download=true
- Fichero de notas `wwii-history.loompack`: https://huggingface.co/textilelabs/Loom-Connoisseur-of-WWII-History/resolve/main/wwii-history.loompack?download=true
- Vídeo de presentación: https://huggingface.co/textilelabs/Loom-Connoisseur-of-WWII-History/resolve/main/loom-connoisseurs-film.mp4
- Sitio de Textile Labs: https://textilelabs.github.io
