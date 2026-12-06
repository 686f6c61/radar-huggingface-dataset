# textilelabs/Loom-Connoisseur-of-Chemistry

## Resumen

Loom Connoisseur of Chemistry es un adaptador de recuperación (retrieval adapter) publicado por Textile Labs sobre su modelo base Loom Crucible 4.5, un transformer de 130 millones de parámetros entrenado desde cero por el propio laboratorio. No se trata de un modelo afinado con gradientes: el modelo base permanece inalterado y el adaptador consiste en un fichero de notas (`chemistry.loompack`, 2,0 MB) que contiene 10.832 fragmentos cortos extraídos de 330 artículos de la Wikipedia en inglés sobre química, con un total de 930.635 palabras.

El sistema resuelve un problema muy concreto: responder consultas de química con trazabilidad de fuentes y con la capacidad explícita de decir "esto no está en mis notas" cuando la respuesta no aparece en el corpus. En lugar de generar texto libre, el runtime de Loom busca las notas más relevantes para la pregunta y cita las frases que la responden, junto con su origen. Está diseñado para ejecutarse en CPU, sin conexión y en hardware modesto (un portátil de 2019, en torno a 5 segundos por pregunta).

Su relevancia actual es doble: por un lado, demuestra que un modelo de 130M parámetros con un corpus curado puede igualar a modelos mucho mayores en tareas de consulta factual (10/16 frente a 10/16 de Gemma 4 e4b en el examen de química del autor); por otro, introduce un formato de despliegue (los "connoisseurs" del runtime Loom) que no es compatible con Ollama, llama.cpp ni LM Studio, ya que requiere la búsqueda sobre las notas que implementa dicho runtime.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Loom Crucible 4.5); el adaptador es un índice de recuperación sobre notas, no una capa neuronal |
| Parametros totales | 130M (modelo base, sin cambios) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el runtime Loom gestiona la ejecución; no se documentan formatos) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | CC BY-SA 4.0 (notas derivadas de Wikipedia); el modelo base Loom Crucible 4.5 es MIT |
| Formato de pesos | Modelo base en formato propio del runtime Loom; adaptador en `.loompack` (2,0 MB) |
| Tamano del repositorio | 0,5 GB |
| Corpus de notas | 10.832 notas, 330 artículos, 930.635 palabras |
| Runtime requerido | Loom Runtime 1.0.0 (rueda Python) o Loom Connoisseur Maker |
| Ejecución | CPU, offline, ~5 s por pregunta en portátil de 2019 |

## Arquitectura y entrenamiento

El modelo base Loom Crucible 4.5 es un transformer de 130M parámetros entrenado desde cero por Textile Labs. Sobre él no se aplica ningún proceso de fine-tuning: el adaptador "Connoisseur of Chemistry" es exclusivamente un paquete de notas (`chemistry.loompack`) que el runtime indexa y consulta. La arquitectura efectiva del sistema es, por tanto, un pipeline de recuperación aumentada (RAG) con un generador pequeño y un recuperador léxico/semántico implementado en el runtime, que localiza las notas más relevantes y extrae las frases que responden a la consulta.

No se documentan en la información disponible el número de tokens de entrenamiento del modelo base, la composición de su dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se detalla el mecanismo exacto de búsqueda sobre las notas (si es BM25, embeddings o híbrido). La innovación destacable es el propio formato `.loompack` y la filosofía de diseño: el conocimiento se externaliza en un fichero editable y versionable, de modo que actualizar el modelo equivale a cambiar las notas, no a reentrenar. Las notas se reorganizaron por secciones, eliminando guías de pronunciación, fórmulas y listas de referencias.

## Capacidades

- Responder preguntas de consulta factual cuya respuesta está escrita en una frase de sus notas, citando la fuente.
- Declarar explícitamente "That isn't in my notes on chemistry" cuando la respuesta no está en el corpus (5/6 aciertos en el examen del autor).
- Proporcionar explicaciones mediante citas de frases de las notas (3/4 en el examen, con al menos el 60% de los puntos clave).
- Servir una API compatible con Ollama (`/api/chat`) y con OpenAI (`/v1/chat/completions`) bajo el identificador `loom-connoisseur-of-chemistry`, en `http://127.0.0.1:11435`.
- Ejecución completamente offline en CPU, sin GPU ni conexión a internet tras la descarga inicial.
- Cobertura temática limitada a los 330 artículos de química incluidos (elementos, enlaces, cinética, termodinámica, disciplinas como astroquímica o bioquímica, historia de la química, etc.).
- No soporta tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Consulta rápida de conceptos de química en el aula: un estudiante pregunta por la definición de energía de activación o por las propiedades de un grupo de la tabla periódica y el sistema devuelve la frase relevante con su artículo de origen, lo que permite verificar la fuente al instante.
- Asistente de repaso con trazabilidad: al citar siempre el artículo de Wikipedia del que procede cada respuesta, el estudiante puede ampliar el contexto en la fuente original, algo útil en entornos educativos donde se exige atribución.
- Documentación técnica interna con control de alcance: el mismo formato `.loompack` puede empaquetar notas de laboratorio o procedimientos, y el modelo dirá "no está en mis notas" ante preguntas fuera de alcance, reduciendo el riesgo de respuestas inventadas en entornos regulados.
- Despliegue en equipos sin GPU: gracias a sus 130M parámetros y a la ejecución en CPU (~5 s por pregunta en un portátil de 2019), puede instalarse en ordenadores de laboratorio antiguos o en entornos air-gapped donde no se permite enviar datos a la nube.
- Integración en aplicaciones locales vía API compatible con OpenAI: al exponer `/v1/chat/completions` en localhost, se puede conectar a clientes y frameworks existentes sin adaptar el código, útil para prototipos de asistentes de química en escritorio.
- Filtro de preguntas fuera de dominio: en un chatbot de atención sobre temas químicos, el mecanismo de abstención permite derivar a un humano las consultas que no cubre el corpus, en lugar de forzar una respuesta.
- Creación de corpus especializados con el Connoisseur Maker: a partir de apuntes propios, manuales o artículos, se puede generar un connoisseur análogo en minutos en el propio ordenador, replicando el flujo de este modelo para otras disciplinas.

## Benchmarks y rendimiento

Resultados publicados por el autor el 2026-11-27 sobre un examen congelado de química (16 hechos, 4 explicaciones y 6 preguntas cuya respuesta no está en las notas). La puntuación se calcula sobre el texto mostrado al usuario, mediante coincidencia de palabras clave contra respuestas redactadas antes de las pruebas.

| Prueba | Loom Connoisseur of Chemistry | Gemma 4 (e4b, ~4B efectivos), de memoria | Gemma 4 con las mismas notas |
|---|---|---|---|
| Hechos correctos | 10 / 16 | 10 / 16 | 14 / 16 |
| Explicaciones (≥60% puntos clave) | 3 / 4 | No disponible | No disponible |
| Abstención correcta ("no está en mis notas") | 5 / 6 | No disponible | No disponible |
| Total en seis campos (hechos) | 58 / 84 | 42 / 84 | 69 / 84 |
| Total en seis campos (abstenciones) | 16 / 20 | 0 / 20 | 20 / 20 |

El autor señala que la comparación con Gemma 4 se midió con la versión anterior, más pequeña, de las notas. La conclusión que extrae es que un modelo pequeño con buenas notas supera a uno grande respondiendo de memoria, pero que un modelo grande leyendo las mismas notas las aprovecha mejor.

## Requisitos de hardware

- VRAM: no requiere GPU; el sistema está diseñado para ejecutarse en CPU.
- GPU recomendadas: ninguna necesaria. No se documenta soporte de aceleración por GPU en la información disponible.
- CPU: funciona en un portátil de 2019 con un rendimiento aproximado de 5 segundos por pregunta.
- Memoria y disco: el repositorio ocupa 0,5 GB; las notas pesan 2,0 MB.
- Cabe en cualquier ordenador de consumo actual, incluidos equipos sin GPU dedicada.
- Opciones de despliegue: Loom Runtime 1.0.0 (`pip install` de la rueda desde Hugging Face y `loom run chemistry`), o la aplicación Loom Connoisseur Maker con interfaz gráfica. No es compatible con Ollama, llama.cpp ni LM Studio, porque estos no implementan la búsqueda sobre las notas.
- Latencia: ~5 s por pregunta en el hardware de referencia; no se publican datos de throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Loom Connoisseur of Chemistry | 130M (base) + notas de 2,0 MB | No disponible | RAG con abstención y citas, CPU offline | CC BY-SA 4.0 (notas); MIT (base) | Hugging Face + runtime Loom |
| Loom Crucible 4.5 | 130M | No disponible | Modelo base sin adaptador | MIT | Hugging Face |
| Gemma 4 (e4b) | ~4B efectivos | No disponible | Modelo generalista de memoria | Términos de Google | Distribución de Google |
| Modelos de 130M tipo GPT-2 small / Pythia-160M | 124M–160M | 1K–2K típicamente | Generación de texto generalista | MIT / Apache 2.0 | Hugging Face, llama.cpp, Ollama |

La comparación relevante es con el propio modelo base sin notas: el adaptador añade citación y abstención sin cambiar los pesos. Frente a modelos generalistas del mismo tamaño, la diferencia está en el corpus curado y en el mecanismo de recuperación, no en la capacidad generativa. Frente a Gemma 4, el autor reporta paridad en hechos (10/16) pese a ser unas 30 veces menor, aunque Gemma 4 con las mismas notas obtiene 14/16.

## Limitaciones y advertencias

- Solo responde bien a preguntas de consulta cuya respuesta esté escrita literalmente en una frase de sus notas; el rendimiento cae con formulaciones coloquiales frente a las de manual.
- Las explicaciones son frases citadas de las notas, no texto propio del modelo; no resume, no compara documentos, no hace matemáticas, no redacta y no opina.
- Su conocimiento se limita a 330 artículos de la Wikipedia en inglés recuperados en noviembre de 2026; cualquier tema fuera de ese corpus queda sin cubrir.
- Riesgo de alucinación reducido por diseño (cita y se abstiene), pero el examen reporta 6/16 hechos fallados y 1/6 abstenciones incorrectas, por lo que no es infalible.
- Solo admite inglés; no hay soporte multilingüe documentado.
- La licencia CC BY-SA 4.0 de las notas obliga a atribuir a los contribuyentes de Wikipedia y a compartir bajo la misma licencia las obras derivadas; conviene revisar las implicaciones antes de uso comercial.
- No es ejecutable en Ollama, llama.cpp ni LM Studio: requiere el runtime Loom o el Connoisseur Maker, lo que limita la portabilidad y crea dependencia de una herramienta propietaria del autor.
- No dispone de tool calling, agentes, visión ni modo de razonamiento; no es adecuado como backend generalista de agentes.
- El repositorio tiene 84 descargas y 0 likes en el momento de la consulta, por lo que la validación externa es escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/textilelabs/Loom-Connoisseur-of-Chemistry
- Modelo base Loom Crucible 4.5: https://huggingface.co/textilelabs/Loom-Crucible-4.5
- Loom Connoisseur Maker: https://huggingface.co/textilelabs/Loom-Connoisseur-Maker
- Descarga del Connoisseur Maker (zip): https://huggingface.co/textilelabs/Loom-Connoisseur-Maker/resolve/main/loom-connoisseur-maker.zip?download=true
- Runtime Loom (rueda Python): https://huggingface.co/textilelabs/Loom-Runtime/resolve/main/loom_runtime-1.0.0-py3-none-any.whl
- Fichero de notas chemistry.loompack: https://huggingface.co/textilelabs/Loom-Connoisseur-of-Chemistry/resolve/main/chemistry.loompack?download=true
- Vídeo de presentación: https://huggingface.co/textilelabs/Loom-Connoisseur-of-Chemistry/resolve/main/loom-connoisseurs-film.mp4
