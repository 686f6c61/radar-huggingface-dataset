# textilelabs/Loom-Connoisseur-of-Biology

## Resumen

Loom Connoisseur of Biology es un adaptador de recuperación sobre el modelo base Loom Crucible 4.5 (130M parámetros), desarrollado por Textile Labs. No se trata de un modelo entrenado desde cero ni de un ajuste fino: el modelo base permanece sin cambios y se le añade un fichero de notas (`biology.loompack`) con 16.901 fragmentos cortos extraídos de 440 artículos de la Wikipedia en inglés sobre biología, que suman 1.442.652 palabras en 3,2 MB.

Su funcionamiento es el de un sistema de recuperación aumentada: ante una consulta, busca las notas más relevantes y cita las frases que responden a la pregunta, indicando su fuente. Cuando la respuesta no está en las notas, responde explícitamente "That isn't in my notes on biology". Está diseñado para ejecutarse en CPU, sin conexión, con una latencia de unos 5 segundos por pregunta en un portátil de 2019.

Es relevante por su planteamiento de "conocimiento acotado y verificable": prioriza la trazabilidad de la fuente y la honestidad sobre la cobertura, en lugar de generar respuestas plausibles sin respaldo. Requiere el runtime propietario Loom (o la aplicación Loom Connoisseur Maker); no funciona con Ollama, llama.cpp ni LM Studio estándar, ya que necesita la búsqueda sobre las notas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador de recuperación sobre transformer decoder-only (Loom Crucible 4.5) |
| Parametros totales | 130M (modelo base, sin cambios) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | No disponible (notas en formato `.loompack`, 3,2 MB; repo de 0,5 GB) |

## Arquitectura y entrenamiento

El modelo base Loom Crucible 4.5 es un transformer de 130M parámetros entrenado desde cero por Textile Labs, según indica la model card. Sobre él no se aplica ningún entrenamiento adicional: el adaptador consiste exclusivamente en el fichero de notas `biology.loompack`, generado a partir de 440 artículos de la Wikipedia inglesa (consulta de noviembre de 2026). Las notas conservan las secciones de los artículos, pero eliminan guías de pronunciación, fórmulas y listas de referencias.

El pipeline de respuesta combina una búsqueda sobre las notas (implementada en el runtime Loom) con la generación del modelo base para citar las frases relevantes. No se documentan detalles sobre el mecanismo exacto de recuperación (índice, embeddings, ranking) ni sobre el proceso de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO). La model card no proporciona información sobre innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Búsqueda y cita de hechos concretos presentes en sus notas de biología.
- Respuesta con atribución de fuente: cada respuesta incluye la frase citada y su procedencia.
- Reconocimiento explícito de ausencia de información: responde "That isn't in my notes on biology" cuando la respuesta no está en las notas.
- Ejecución en CPU y sin conexión, con latencia de aproximadamente 5 segundos por pregunta en un portátil de 2019.
- Exposición de una API local en `http://127.0.0.1:11435` compatible con `/api/chat` (estilo Ollama) y `/v1/chat/completions` (estilo OpenAI), bajo el identificador `loom-connoisseur-of-biology`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, matemáticas, escritura ni opiniones, según declara el autor.
- Capacidad multilingüe limitada al inglés.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Consulta rápida de conceptos de biología en un portátil sin conexión: el modelo responde a preguntas de vocabulario técnico (por ejemplo, "¿qué es la ósmosis?") citando la frase exacta de la Wikipedia, útil para estudiantes en entornos sin red.
- Asistente de estudio con trazabilidad: al devolver la fuente de cada respuesta, permite al usuario verificar la afirmación en el artículo original, lo que reduce el riesgo de aceptar una alucinación.
- Integración en una aplicación de escritorio mediante la API local estilo OpenAI: un desarrollador puede conectar su interfaz a `http://127.0.0.1:11435/v1/chat/completions` sin depender de servicios en la nube.
- Prototipado de sistemas RAG de bajo coste: sirve como referencia para evaluar el equilibrio entre tamaño del modelo y calidad de las notas, ya que el autor compara su rendimiento con el de Gemma 4 con y sin las mismas notas.
- Filtro de preguntas fuera de dominio: su comportamiento de rechazo explícito ("no está en mis notas") puede usarse como componente de un sistema mayor que derive a otro modelo cuando la consulta queda fuera del corpus.
- Demostración educativa de recuperación aumentada: el paquete de notas (`biology.loompack`) y la aplicación Connoisseur Maker permiten construir adaptadores similares sobre apuntes propios, manuales o temas de afición en minutos.

## Benchmarks y rendimiento

Los resultados publicados por el autor (medidos el 2026-11-27) se basan en preguntas de tipo libro de texto (redacción de OpenStax Biology 2e), con respuestas verificadas manualmente como presentes en las notas. La puntuación se calcula por coincidencia de palabras clave sobre el texto mostrado, nunca sobre la línea de fuente.

| Prueba | Resultado |
|---|---|
| Hechos respondidos correctamente | 5 / 10 |
| Explicaciones (60 % de los puntos clave) | 0 / 2 |
| Rechazo correcto cuando la respuesta no está ("no está en mis notas") | 2 / 2 (6 preguntas más descartadas) |

Comparativa con Gemma 4 (e4b, unos 4B de parámetros efectivos, aproximadamente 30 veces más grande):

| Modelo | Hechos correctos | Rechazos correctos |
|---|---|---|
| Loom Connoisseur (notas anteriores, más pequeñas) | 5 / 10 | No disponible |
| Gemma 4 desde memoria | 9 / 10 | No disponible |
| Gemma 4 con las mismas notas | 7 / 10 | No disponible |
| Connoisseurs (seis campos) | 58 / 84 | 16 / 20 |
| Gemma 4 solo (seis campos) | 42 / 84 | 0 / 20 |
| Gemma 4 con las mismas notas (seis campos) | 69 / 84 | 20 / 20 |

El propio autor concluye que un modelo pequeño con buenas notas supera a uno grande respondiendo de memoria, pero que un modelo grande leyendo las mismas notas las aprovecha mejor.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo está pensado para ejecutarse en CPU.
- GPU recomendadas: no aplica; el autor indica ejecución en CPU.
- Cabe en cualquier portátil convencional: el autor reporta unos 5 segundos por pregunta en un portátil de 2019.
- Opciones de despliegue: runtime Loom (`pip install` del wheel `loom_runtime-1.0.0-py3-none-any.whl`), comando `loom run biology` o `loom run ./biology.loompack`, y la aplicación Loom Connoisseur Maker.
- No compatible con Ollama, llama.cpp ni LM Studio estándar, según advierte la model card, porque requiere la búsqueda sobre las notas.
- Latencia y throughput: aproximadamente 5 segundos por pregunta en CPU; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Loom Connoisseur of Biology | 130M (base sin cambios) + notas de 3,2 MB | No disponible | Recuperación con citas sobre corpus cerrado | CC BY-SA 4.0 | Hugging Face, runtime Loom |
| Gemma 4 (e4b) | ~4B efectivos | No disponible | Generación desde memoria | No disponible en la información | No disponible en la información |
| Gemma 4 con las mismas notas | ~4B efectivos | No disponible | RAG sobre el mismo corpus | No disponible en la información | No disponible en la información |

La comparación directa disponible es la que publica el propio autor en la model card, con las cifras de la sección de benchmarks. No se dispone de datos de otros modelos comparables de la misma categoría (adaptadores de recuperación sobre corpus cerrado) en la información proporcionada.

## Limitaciones y advertencias

- Solo responde bien a preguntas de consulta cuya respuesta esté escrita literalmente en una frase de sus notas; es más débil con formulaciones coloquiales que con redacción de libro de texto.
- No resume, no compara documentos, no hace matemáticas, no escribe texto propio ni da opiniones; las explicaciones son frases citadas, no elaboradas por el modelo.
- Su conocimiento se limita a 440 artículos de la Wikipedia inglesa sobre biología, consultados en noviembre de 2026; queda desactualizado respecto a descubrimientos posteriores.
- Riesgo de alucinación reducido por diseño, pero no nulo: la puntuación se mide sobre el texto mostrado, y el autor reporta 5/10 en hechos y 0/2 en explicaciones en su prueba más difícil.
- Licencia CC BY-SA 4.0: permite uso comercial, pero exige atribución a los contribuyentes de Wikipedia y compartir las obras derivadas bajo la misma licencia.
- El modelo base Loom Crucible 4.5 y la aplicación Connoisseur Maker tienen licencia MIT, distinta de la del adaptador.
- Requiere el runtime Loom o la aplicación Maker; no es desplegable en herramientas estándar de inferencia local.
- Idioma limitado al inglés; no hay soporte documentado para castellano.
- Sesgos conocidos: no documentados explícitamente en la información proporcionada; al heredar texto de Wikipedia, cabe esperar los sesgos de cobertura y redacción de esa fuente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/textilelabs/Loom-Connoisseur-of-Biology
- Modelo base Loom Crucible 4.5: https://huggingface.co/textilelabs/Loom-Crucible-4.5
- Aplicación Loom Connoisseur Maker: https://huggingface.co/textilelabs/Loom-Connoisseur-Maker
- Descarga del zip del Maker: https://huggingface.co/textilelabs/Loom-Connoisseur-Maker/resolve/main/loom-connoisseur-maker.zip?download=true
- Fichero de notas `biology.loompack` (3,2 MB): https://huggingface.co/textilelabs/Loom-Connoisseur-of-Biology/resolve/main/biology.loompack?download=true
- Runtime Loom (wheel): https://huggingface.co/textilelabs/Loom-Runtime/resolve/main/loom_runtime-1.0.0-py3-none-any.whl
- Vídeo de presentación: https://huggingface.co/textilelabs/Loom-Connoisseur-of-Biology/resolve/main/loom-connoisseurs-film.mp4
