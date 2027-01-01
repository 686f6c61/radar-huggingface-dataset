# Omarrran/ks-keyboard

## Resumen

`ks-keyboard` es un motor de escritura offline para el idioma cachemir (kashmiri) en escritura perso-árabe, desarrollado por el usuario Omarran y publicado bajo licencia Apache 2.0. No es un modelo generativo de lenguaje al uso: es un sistema especializado que resuelve completado de palabras, predicción de la siguiente palabra, corrección ortográfica dependiente del contexto previo, inserción de signos vocálicos (diacríticos) y detección de errores, con aprendizaje personalizado en el dispositivo.

El componente pesa 9,2 MB en un único fichero `model.bin` y funciona sin GPU, sin conexión a internet y sin dependencias externas, con implementaciones equivalentes en Python 3.8+ y JavaScript (navegador y Node). El repositorio de Hugging Face no incluye pesos de un transformer ni una arquitectura de red neuronal descrita con detalle.

Su relevancia actual es acotada pero muy específica: cubre una necesidad real de soporte de teclado y corrección para cachemir, un idioma con escasez de herramientas NLP, y lo hace con un despliegue trivial en web, Android, iOS o React Native. El modelo tiene 0 descargas y 0 likes en el momento de la consulta y no declara pipeline en la ficha de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (motor estadístico/simbólico sobre un fichero `model.bin` de 9,2 MB) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se declara MoE) |
| Longitud de contexto | no disponible (el contexto se aporta explícitamente en llamadas como `before=`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | cachemir (`ks`), escritura perso-árabe |
| Licencia | Apache 2.0 |
| Formato de pesos | fichero binario propio `ks_keyboard/model.bin` (no safetensors ni GGUF) |

Datos adicionales: tamaño del repositorio 0,0 GB; carga del motor en torno a 0,1 s; tiempo de carga no disponible en más detalle; dependencias Python 3.8+ y JavaScript (`js/ks-keyboard.mjs`, `js/personal.mjs`).

## Arquitectura y entrenamiento

La ficha del modelo no describe ninguna arquitectura de red neuronal, ni número de capas, ni dimensión de embeddings, ni presupuesto de entrenamiento. Lo que documenta es un conjunto de funcionalidades de procesamiento de texto sobre un fichero binario único de 9,2 MB que se carga en memoria y expone una API determinista y sin dependencias externas. Las implementaciones Python y JavaScript producen los mismos resultados.

Las técnicas citadas son de estadística léxica y de contexto, no de aprendizaje profundo: autocompletado del token en curso, predicción de siguiente palabra tras espacio, corrección ortográfica condicionada por el texto precedente, generación de variantes de escritura (signos vocálicos) y agrupación de grafías. No se mencionan RLHF, DPO, decodificación especulativa ni atención lineal. El entrenamiento y los datos de origen no están documentados en la información disponible. El modelo declara resultados medidos sobre 23.720 palabras en 1.620 frases que no comparten ningún tramo de 5 palabras con el texto de entrenamiento, pero la enumeración de métricas queda truncada en la model card disponible.

## Capacidades

- Completado de la palabra en curso: `suggest("کشم")`.
- Predicción de la siguiente palabra cuando la entrada termina en espacio: `suggest("بہٕ چھس ")`.
- Corrección ortográfica que tiene en cuenta el texto anterior a la palabra: `correct("سرینگڑ", before="")`.
- Inserción de signos vocálicos ausentes manteniendo los ya escritos: `add_signs("یہ چھ کشیر")`.
- Listado de formas de escritura de una palabra: `spellings("چھ", before="")`.
- Detección de errores con posiciones y tipos: `check(...)` devuelve `{start, end, word, kind, suggestions}` sobre texto normalizado.
- Consulta de pertenencia al diccionario: `is_known("کشمیر")`.
- Aprendizaje personalizado en el dispositivo: `learn`, `add_word`, `forget`, `clear_personal`, con exportación e importación en JSON (`export_personal`, `import_personal`).
- Aprendizaje de frases repetidas: una frase escrita aproximadamente tres veces de la misma forma se ofrece completa en el último hueco.
- Estrategia de olvido: un hábito antiguo cuenta la mitad tras 10.000 palabras nuevas; la lista personal conserva como máximo 15.000 palabras.
- Conmutadores de funcionalidad en carga y en tiempo de ejecución: `personal`, `phrases`, `complete`, `next_word`, `bar_corrections`, `group_spellings`, `vowel_signs`, `check_spelling`, `check_signs` (equivalentes en JavaScript con nombres `camelCase`).
- Ejecución offline en navegador, Node, Android, iOS, React Native y servidor, según `docs/integration.md`.
- Limitación explícita de idioma: solo aprende palabras cachemir; nunca números ni texto latino.

## Casos de uso

- Teclado Android o iOS con completado y predicción: integrar el motor en el cliente del IME para ofrecer sugerencias de palabra al escribir cachemir, con latencia de carga de 0,1 s y sin tráfico de red, requisito habitual en teclados que manejan datos sensibles.
- Corrección ortográfica en editores web: llamar a `check` tras `normalize` sobre el texto del área de edición y mostrar las sugerencias con sus posiciones, usando el texto previo para desambiguar grafías.
- Restauración de signos vocálicos en corpus o formularios: aplicar `add_signs` a texto escrito sin diacríticos antes de almacenarlo, por ejemplo en bases de datos de mensajes o en pantallas de confirmación.
- Autocompletado de frases de uso frecuente en aplicaciones de chat: activar `phrases` para ofrecer en el último hueco frases que el usuario repite de forma consistente, útil en saludos y respuestas administrativas.
- Diccionario personal en dispositivos compartidos: desactivar `personal` y usar solo el léxico de base en quioscos o terminales públicos, evitando almacenar hábitos de escritura de terceros.
- Asistencia a la transcripción en motores de reconocimiento de voz: revisar la salida con `check` y `correct` para marcar palabras desconocidas y proponer grafías candidatas antes de mostrar el texto al usuario.
- Aplicación educativa de aprendizaje de escritura cachemir: usar `spellings` y `add_signs` para mostrar al estudiante las variantes válidas de una palabra y señalar diacríticos que no encajan en la oración.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks completos en la informacion disponible. La model card menciona una evaluación sobre 23.720 palabras en 1.620 frases sin tramos de 5 palabras compartidos con el entrenamiento, y aclara que "same word" acepta otra grafía de la misma palabra, pero el texto de resultados está truncado y no incluye cifras.

## Requisitos de hardware

- VRAM: no aplica; el modelo no usa GPU. El fichero `model.bin` ocupa 9,2 MB.
- Memoria: no se especifica el consumo en RAM más allá del tamaño del fichero; el motor se carga una vez al arrancar la aplicación y se reutiliza.
- GPU recomendadas: ninguna. Funciona en CPU.
- Cabe en cualquier equipo o dispositivo, incluidos móviles y navegadores, dado el tamaño de 9,2 MB.
- Despliegue: motor propio embebido en Python (`ks_keyboard.Engine`) o JavaScript (`Engine.load`); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia: carga aproximada de 0,1 s según la documentación; latencia por llamada y throughput no disponibles.

## Comparativa con modelos similares

No se han encontrado modelos comparables en la informacion proporcionada. La categoría es la de motores de teclado y corrección ortográfica para cachemir, y no se ofrecen alternativas en la ficha ni en la búsqueda asociada.

## Limitaciones y advertencias

- El aprendizaje personal persiste hábitos de escritura: la lista exportada revela lo que alguien teclea, por lo que debe guardarse en el almacenamiento privado de la aplicación.
- El motor no sabe de qué tipo de campo procede el texto; no debe llamarse a `learn` en contraseñas ni en campos privados.
- Solo se aprenden palabras cachemir; se descartan números y texto latino.
- Las posiciones devueltas por `check` se refieren al texto normalizado: hay que llamar a `normalize` antes y aplicar los reemplazos sobre ese resultado.
- `suggest` devuelve 3 palabras por defecto y hasta 5 en el resto de métodos; el parámetro `k` cambia ese número.
- Una sugerencia puede contener espacios cuando se activa la detección de frases repetidas, algo a tener en cuenta en interfaces que asumen una palabra por hueco.
- La model card advierte de no combinar el aprendizaje por palabra (`learn` por palabra terminada) con el aprendizaje por mensaje completo (`learn` al enviar).
- No se documentan sesgos, tasas de alucinación ni evaluación por idioma más allá del conjunto citado; no hay datos para valorar comportamiento fuera de cachemir.
- Licencia Apache 2.0: permite uso comercial con atribución y conservación del aviso de licencia; no se declaran restricciones adicionales.
- El proyecto tiene 0 descargas registradas y no se declara pipeline en Hugging Face, lo que indica ausencia de validación externa por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Omarrran/ks-keyboard
- Documentación de integración citada en la model card: `docs/integration.md` (dentro del repositorio)
- Demo local: `http://127.0.0.1:8765/demo/` tras `python -m http.server 8765 --bind 127.0.0.1` en el directorio `ks-keyboard`
- Paper, blog o repositorio adicionales: no disponibles en la informacion proporcionada
