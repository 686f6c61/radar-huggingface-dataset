# textilelabs/Loom-Connoisseur-of-Physics

## Resumen

Loom Connoisseur of Physics es un sistema de recuperación aumentada (RAG) empaquetado como si fuera un modelo, desarrollado por Textile Labs. No entrena nada nuevo: reutiliza el modelo base Loom Crucible 4.5 (130M parámetros, entrenado desde cero por Textile Labs) sin modificarlo y le añade un fichero de notas llamado `physics.loompack`, compuesto por 17.363 notas cortas extraídas de 433 artículos de la Wikipedia en inglés sobre física (1,49 millones de palabras, 3,1 MB). El resultado es un "connoisseur": un asistente que busca las notas más relevantes para cada pregunta y cita las frases que responden, indicando su fuente.

Su relevancia radica en la propuesta de ejecución local y offline: corre en CPU, sin GPU, en aproximadamente 5 segundos por pregunta en un portátil de 2019, y expone una API local compatible con los formatos de Ollama (`/api/chat`) y OpenAI (`/v1/chat/completions`) en `http://127.0.0.1:11435`. Es un experimento deliberadamente honesto sobre los límites de los modelos pequeños: el propio autor publica resultados en los que acierta 3 de 8 preguntas de hechos, muy por debajo de modelos mucho mayores.

La arquitectura subyacente es un transformer de 130M parámetros, pero el valor diferencial no está en los pesos sino en el pipeline de recuperación sobre las notas. El sistema requiere el runtime propietario Loom (o la aplicación Loom Connoisseur Maker) para funcionar: Ollama, llama.cpp y LM Studio estándar no pueden ejecutar un connoisseur porque no implementan la búsqueda sobre las notas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Loom Crucible 4.5), con pipeline de recuperación sobre notas externas |
| Parametros totales | 130M (modelo base, sin cambios) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | cc-by-sa-4.0 (notas derivadas de Wikipedia); modelo base Loom Crucible 4.5 bajo MIT |
| Formato de pesos | no disponible (el artefacto distribuible es `physics.loompack`, 3,1 MB; el runtime se distribuye como wheel de Python) |

## Arquitectura y entrenamiento

El modelo base Loom Crucible 4.5 es un transformer de 130M parámetros entrenado desde cero por Textile Labs. En este connoisseur los pesos no se han modificado ni afinado: la relación con el modelo base es de tipo `adapter` en el sentido de que se le acopla un paquete de conocimiento externo. No hay, por tanto, entrenamiento adicional, RLHF ni DPO asociados a esta ficha.

La innovación técnica está en el pipeline de inferencia: ante una consulta, el sistema recupera las notas más relevantes del `physics.loompack` y el modelo extrae y cita las frases que responden, mostrando la fuente. Si la respuesta no está en las notas, el sistema responde explícitamente "That isn't in my notes on physics." Las notas provienen de 433 artículos de la Wikipedia inglesa (consultados en noviembre de 2026), reorganizadas por secciones y con eliminación de guías de pronunciación, fórmulas y listas de referencias. El runtime Loom es necesario para ejecutar la búsqueda; no es compatible con motores de inferencia estándar.

## Capacidades

- Respuesta a preguntas de consulta directa (look-up) cuya respuesta está escrita en una frase de las notas.
- Citación de fuentes: cada respuesta incluye la frase y el artículo de Wikipedia del que procede.
- Abstención explícita: indica cuando la respuesta no está en sus notas.
- Ejecución local y offline en CPU, sin GPU.
- Exposición de API local compatible con Ollama (`/api/chat`) y OpenAI (`/v1/chat/completions`) bajo el identificador `loom-connoisseur-of-physics`.
- Cobertura temática limitada a física: mecánica clásica, astrofísica, física atómica y molecular, termodinámica, biofísica, climatología, entre otras áreas presentes en los 433 artículos.
- No soporta tool calling, function calling, razonamiento multi-paso, agentes, visión, audio ni modo de razonamiento extendido (etiquetas think).
- No resume, no compara documentos, no hace matemáticas, no redacta texto propio ni emite opiniones.

## Casos de uso

- Consulta rápida de conceptos de física en un portátil sin conexión: el sistema responde en unos 5 segundos por pregunta en CPU, útil para estudiantes o docentes que trabajan en entornos sin red.
- Asistente de repaso con trazabilidad: al citar la frase y el artículo de origen, permite verificar la respuesta contra la Wikipedia, lo que reduce el riesgo de aceptar una alucinación.
- Integración en herramientas locales mediante API compatible con OpenAI: un script o una interfaz existente puede apuntar a `http://127.0.0.1:11435` y consumir el connoisseur sin cambiar de cliente.
- Demostración educativa de RAG frente a memoria paramétrica: el propio autor compara el rendimiento del connoisseur con el de Gemma 4, lo que lo convierte en un caso de estudio para explicar por qué un modelo pequeño con buenas notas puede superar a uno grande respondiendo de memoria en tareas de consulta.
- Base para construir connoisseurs de otros dominios: la Loom Connoisseur Maker permite generar paquetes de notas propios (apuntes de curso, manuales, temas de afición) y ejecutarlos con el mismo runtime.
- Filtro de abstención en flujos documentales: como el sistema declara cuándo no encuentra la respuesta, puede usarse como primera capa en un pipeline que derive las preguntas no cubiertas a un modelo mayor o a un humano.
- Prototipado de asistentes de dominio acotado: para un conjunto cerrado de documentación técnica, el patrón de notas más citación evita que el modelo invente fuera del corpus.

## Benchmarks y rendimiento

Resultados publicados por el autor (medidos el 2026-11-27) sobre preguntas con el enunciado habitual de libros de texto (redacción de OpenStax University Physics), con cada respuesta verificada manualmente como presente en las notas de Wikipedia. La puntuación se calcula sobre el texto mostrado al usuario, por coincidencia de palabras clave contra respuestas redactadas antes de la prueba.

| Prueba | Resultado |
|---|---|
| Hechos respondidos correctamente | 3 / 8 |
| Explicaciones (60% de los puntos clave) | 0 / 1 |
| Abstención correcta cuando la respuesta no está | 1 / 2 (6 casos descartados porque sus respuestas aparecieron en las notas ampliadas) |

Comparativa con Gemma 4 (e4b, unos 4B parámetros efectivos, aproximadamente 30 veces mayor), sobre las mismas preguntas y con la versión anterior y más pequeña de las notas:

| Modelo | Hechos correctos | Abstenciones correctas |
|---|---|---|
| Loom Connoisseur of Physics | 3 / 8 | 1 / 2 |
| Gemma 4 (e4b) desde memoria | 8 / 8 | no aplica |
| Gemma 4 (e4b) con las mismas notas | 5 / 8 | no aplica |

Agregado sobre los seis campos evaluados por el autor: los connoisseurs obtuvieron 58/84 hechos y detectaron 16/20 respuestas ausentes; Gemma 4 solo, 42/84 y 0/20; Gemma 4 con las mismas notas, 69/84 y 20/20. No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo base de 130M parámetros y las notas de 3,1 MB están pensados para ejecución en CPU.
- GPU recomendadas: no aplica; el autor no documenta soporte GPU para este connoisseur.
- Cabe en cualquier ordenador de consumo: el autor cita un portátil de 2019 como referencia, con aproximadamente 5 segundos por pregunta.
- Almacenamiento: el repositorio ocupa 0,5 GB; el paquete de notas `physics.loompack` son 3,1 MB y el modelo base se descarga una sola vez.
- Opciones de despliegue: runtime Loom (`pip install` del wheel `loom_runtime-1.0.0-py3-none-any.whl` y `loom run physics`) o la aplicación Loom Connoisseur Maker. No es compatible con Ollama, llama.cpp ni LM Studio estándar, porque requiere la búsqueda sobre las notas.
- API local: servidor en `http://127.0.0.1:11435` con endpoints estilo Ollama y OpenAI mientras el runtime está en ejecución.
- Latencia y throughput: aproximadamente 5 segundos por pregunta en CPU según el autor; no se documenta throughput para peticiones concurrentes.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Loom Connoisseur of Physics | 130M (base sin cambios) | no disponible | RAG sobre 433 artículos de Wikipedia, con citación y abstención | cc-by-sa-4.0 (notas); base MIT | Hugging Face, runtime Loom |
| Loom Crucible 4.5 | 130M | no disponible | Modelo base generativo, sin notas | MIT | Hugging Face |
| Gemma 4 (e4b) | ~4B efectivos | no disponible | Modelo generativo de memoria, sin recuperación | no disponible en la información | Uso general |
| Gemma 4 (e4b) con las mismas notas | ~4B efectivos | no disponible | RAG con el mismo corpus, sin runtime específico | no disponible en la información | Uso general |

La comparación relevante es de comportamiento, no de escala: el connoisseur acierta 3/8 hechos frente a 8/8 de Gemma 4 desde memoria y 5/8 de Gemma 4 con las mismas notas, pero detecta correctamente 16/20 respuestas ausentes frente a 0/20 de Gemma 4 sin notas. Un modelo mayor leyendo las mismas notas sigue rindiendo mejor en precisión, según los datos del autor.

## Limitaciones y advertencias

- Rendimiento bajo en la prueba publicada: 3/8 hechos correctos y 0/1 explicaciones; no es adecuado para usos que exijan precisión alta.
- Rinde peor con lenguaje coloquial que con el enunciado de libros de texto; las explicaciones son frases citadas, no redacción propia.
- No resume, no compara documentos, no hace matemáticas, no redacta ni opina.
- Su conocimiento se limita a los 433 artículos de Wikipedia sobre física consultados en noviembre de 2026; cualquier tema fuera de ese corpus queda sin cubrir.
- Sesgos heredados del corpus de Wikipedia en inglés, con cobertura desigual entre subdisciplinas y sesgo de selección editorial.
- Riesgo de alucinación atenuado por la citación, pero no eliminado: la puntuación se hace sobre coincidencia de palabras clave, no sobre corrección semántica.
- Solo inglés; no hay soporte multilingüe.
- Restricción de licencia: las notas derivan de Wikipedia bajo CC BY-SA 4.0, lo que obliga a atribuir a los contribuyentes de Wikipedia y a compartir igual; el modelo base es MIT, pero el paquete de notas arrastra la obligación de share-alike.
- Dependencia de un runtime propietario (Loom) o de la aplicación Maker; no funciona en motores de inferencia estándar, lo que limita la portabilidad y la integración en producción.
- El repositorio tiene 83 descargas y 0 likes en el momento de la consulta; es un proyecto de nicho sin validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/textilelabs/Loom-Connoisseur-of-Physics
- Modelo base Loom Crucible 4.5: https://huggingface.co/textilelabs/Loom-Crucible-4.5
- Loom Connoisseur Maker: https://huggingface.co/textilelabs/Loom-Connoisseur-Maker
- Descarga del Maker (zip): https://huggingface.co/textilelabs/Loom-Connoisseur-Maker/resolve/main/loom-connoisseur-maker.zip?download=true
- Paquete de notas `physics.loompack`: https://huggingface.co/textilelabs/Loom-Connoisseur-of-Physics/resolve/main/physics.loompack?download=true
- Runtime Loom (wheel): https://huggingface.co/textilelabs/Loom-Runtime/resolve/main/loom_runtime-1.0.0-py3-none-any.whl
- Vídeo de presentación: https://huggingface.co/textilelabs/Loom-Connoisseur-of-Physics/resolve/main/loom-connoisseurs-film.mp4
