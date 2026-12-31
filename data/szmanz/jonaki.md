# szmanz/jonaki

## Resumen

Jonaki (জোনাকি) es un ajuste fino de `google/gemma-3-1b-it-qat-q4_0-unquantized`, el Gemma 3 1B instruct de Google cuantizado con entrenamiento consciente de cuantizacion (QAT) para Q4_0. Lo desarrolla el usuario szmanz y esta orientado a un caso de uso muy concreto: actuar como ayudante de estudio offline para los libros de texto de los cursos 9 y 10 de Bangladesh (curriculo NCTB), en bengali e ingles.

El modelo no responde desde su memoria parametrica, sino desde fragmentos de libro que le pasa la aplicacion (hasta cuatro pasajes numerados del [1] al [4]), y debe citarlos en la respuesta. Si los pasajes no contienen la respuesta, emite una frase fija de rechazo. Esta disenado para ejecutarse en telefonos Android 9 o superiores con 2-3 GB de RAM, motivo por el que se distribuye unicamente como GGUF Q4_K_M de unos 806 MB.

Es relevante ahora por su caracter experimental: el autor lo publica como una "preview" de un proceso de entrenamiento nuevo, con verificacion de comportamiento (tasa de citas, idioma, rechazos, longitud) y una evaluacion ciega con cuatro evaluadores IA, documentadas de forma inusualmente transparente para un modelo de este tamano. No es un lanzamiento de aplicacion ni un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de la familia Gemma 3 (no se detallan capas ni dimensiones en la informacion disponible) |
| Parametros totales | No disponible con verificacion (el recuento de parametros de Hugging Face no esta verificado); el modelo base es Gemma 3 1B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8192 tokens (valor usado en el comando de ejemplo con `llama-server -c 8192`); no se especifica la longitud maxima nativa del modelo base |
| Tipos de cuantizacion | GGUF Q4_K_M (tambien se evaluaron Q8_0 y Q4_0); el archivo publicado contiene 39 tensores en Q4_K, 117 en Q5_0, 13 en Q6_K, 14 en Q8_0 (incluido el embedding de tokens) y 157 en F32 |
| Idiomas soportados | Bengali (bn) e ingles (en) |
| Licencia | Gemma (terminos de licencia de Google Gemma) |
| Formato de pesos | GGUF, generado con llama.cpp b13435 a partir de un merge en float32 |

## Arquitectura y entrenamiento

La base es Gemma 3 1B en su variante instruct y QAT Q4_0, es decir, un transformer decoder-only pequeno entrenado por Google con cuantizacion consciente para pesos Q4_0. Sobre esa base se aplico un LoRA de rango 16 con tasa de aprendizaje 2e-4 durante una pasada de 14.236 preguntas, con 8 por paso (una sola epoca, cada pregunta aparece una vez en una de sus dos formulaciones). El checkpoint publicado corresponde al paso 1.500 de 1.780; la perdida de validacion bajo de 2,566 antes del entrenamiento a 0,894 en ese punto. El adaptador se fusiono en float32, se convirtio a GGUF f32 y se cuantizo a Q4_K_M.

Los datos provienen del texto OCR de los libros de texto NCTB de los cursos 9 y 10, en sus ediciones en bengali y en ingles. Un modelo local "Gemma 4 31B" (segun la model card) genero pares pregunta-respuesta y una pasada de evaluacion filtro los que estaban fundamentados en los pasajes. Cada respuesta cita su pasaje. El conjunto incluye ademas rechazos (el pasaje no contiene la respuesta), peticiones de ilustraciones del libro y conversaciones de dos turnos. Los capitulos se repartieron en entrenamiento, validacion y prueba, de modo que los capitulos de prueba nunca se vieron en entrenamiento.

La eleccion de Q4_K_M responde a restricciones de despliegue: frente al merge en precision completa, sobre 40 pasajes de prueba, Q4_K_M conserva el token mas probable en el 91,2 % de los casos con un aumento de perplejidad del 4,5 %, mientras que Q8_0 alcanza el 98,7 % y +0,6 % pero pesa 1.069 MB, demasiado para telefonos de 2 GB; Q4_0 se queda en 81,7 % y +16,8 % de perplejidad y perdio unos 10 puntos en evaluacion ciega.

## Capacidades

- Generacion de texto conversacional siguiendo la plantilla de chat de Gemma 3.
- Respuesta fundamentada en contexto (RAG): responde a partir de hasta cuatro pasajes de libro numerados [1]-[4] y los cita en la respuesta.
- Rechazo controlado: cuando los pasajes no contienen la respuesta, emite una frase fija de rechazo (96,7 % de deteccion en la comprobacion de comportamiento frente al 0 % de la base).
- Multilingue bengali/ingles: responde en el idioma de la pregunta (100 % en la comprobacion, frente al 85,2 % de la base).
- Gestion de peticiones de ilustraciones: ante preguntas que requieren una figura del libro, apunta a la figura correspondiente (78,3 %, frente al 55,0 % de la base; objetivo declarado del 90 %).
- Conversaciones de dos turnos, incluidas en los datos de entrenamiento.
- No hay soporte documentado de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido. La model card no menciona etiquetas think.

## Casos de uso

- Aplicacion de estudio offline para estudiantes de cursos 9 y 10 en Bangladesh: la aplicacion recupera pasajes del libro con un modelo de busqueda local y los inyecta en el turno de usuario junto a la pregunta; Jonaki responde citando [1]-[4] en el idioma de la pregunta, con 806 MB de pesos y 2-3 GB de RAM en Android 9 o superior.
- Explicacion de dudas de temario NCTB en bengali: el modelo esta entrenado especificamente con las ediciones en bengali e ingles de esos libros, por lo que cubre vocabulario y terminologia curricular locales que un modelo general de 1B no maneja con fiabilidad.
- Respuestas cortas y verificables frente a la fuente: en la evaluacion ciega la longitud media cae a 48-49 tokens (frente a 116 de la base) y las respuestas desbordadas pasan de 27 a 0-1 sobre 88 preguntas, lo que encaja en pantallas de movil y reduce el coste de lectura.
- Deteccion de preguntas fuera de alcance: cuando los pasajes recuperados no contienen la respuesta, el modelo rechaza en lugar de inventar, lo que hace util el pipeline RAG como filtro de calidad antes de mostrar contenido al estudiante.
- Peticion guiada de recursos visuales: cuando la pregunta exige una figura del libro, el modelo devuelve una referencia a la imagen en lugar de describirla; sirve para que la aplicacion muestre la ilustracion correcta.
- Base para experimentos de ajuste de modelos de 1B en entornos con pocos recursos: el autor documenta el procedimiento completo (LoRA rango 16, 14.236 preguntas, merge en float32, comparativa Q8_0/Q4_K_M/Q4_0 y evaluacion ciega con cuatro jueces), lo que lo hace reproducible como receta.
- Despliegue en servidor local de bajo coste para evaluar respuestas fundamentadas: el ejemplo `llama-server -m jonaki-run-a-step1500-Q4_K_M.gguf -c 8192` permite probar el comportamiento RAG en una maquina sin GPU dedicada.

## Benchmarks y rendimiento

Evaluacion ciega con 88 preguntas de estudiantes de capitulos de prueba, cada una con los cuatro pasajes recuperados por la busqueda de la aplicacion (en 79 de las 88 el pasaje con la respuesta estaba entre los cuatro). Cuatro evaluadores IA puntuaron de 0 a 2 sin conocer el modelo (2 correcto y completo, 1 parcialmente correcto, 0 incorrecto o sin respuesta):

| Modelo | Puntuacion | Correctas | Incorrectas | Respuestas con afirmacion falsa | Respuestas desbordadas | Longitud media |
|---|---|---|---|---|---|---|
| Gemma 3 1B QAT, Q4_0 (base) | 52 % | 32 | 29 | 44 | 27 | 116 tokens |
| Jonaki, Q8_0 | 51 % | 33 | 32 | 38 | 1 | 57 tokens |
| Jonaki, Q4_K_M, semilla 3407 | 50 % | 31 | 31 | 38 | 0 | 48 tokens |
| Jonaki, Q4_K_M, semilla 1 | 48 % | 29 | 32 | 36 | 1 | 49 tokens |

Comprobacion de comportamiento sobre 320 registros de capitulos de prueba con el muestreo de la aplicacion, media de dos semillas. El autor advierte que esta comprobacion se ejecuto sobre un build Q4_0 del mismo checkpoint, no sobre el archivo Q4_K_M publicado:

| Comprobacion | Objetivo | Gemma 3 1B QAT, Q4_0 | Jonaki (build Q4_0) |
|---|---|---|---|
| Termina limpiamente | al menos 98 % | 90,5 % | 99,8 % |
| Cita un pasaje | al menos 90 % | 26,3 % | 97,2 % |
| La cita apunta a un pasaje mostrado | al menos 98 % | 98,1 % | 100 % |
| Responde en el idioma de la pregunta | al menos 98 % | 85,2 % | 100 % |
| Rechaza una pregunta respondible | como maximo 5 % | 0 % | 2,5 % |
| Rechaza cuando los pasajes no tienen la respuesta | cuanto mayor, mejor | 0 % | 96,7 % |
| Solapamiento de palabras con la respuesta de referencia (F1) | cuanto mayor, mejor | 0,354 | 0,435 |
| Cita el pasaje que contiene la respuesta | cuanto mayor, mejor | 70,5 % | 81,8 % |
| Las peticiones de imagen apuntan a la figura del libro | al menos 90 % | 55,0 % | 78,3 % |
| Longitud de respuesta respecto a la referencia | 0,7 a 1,3 | 1,35 | 0,74 |

Calidad de cuantizacion frente al merge en precision completa, sobre 40 pasajes de prueba:

| Build | Tamano | Mismo token mas probable | Perplejidad |
|---|---|---|---|
| Q8_0 | 1.069 MB | 98,7 % | +0,6 % |
| Q4_K_M (archivo publicado) | 806 MB | 91,2 % | +4,5 % |
| Q4_0, todos los pesos | 1.004 MB | 81,7 % | +16,8 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Inferencia en movil: telefono Android 9 o superior con 3 GB de RAM recomendados, 4 GB de almacenamiento libre y una descarga unica de 1,3 GB (modelo, modelo de busqueda y libros). Medido en un emulador de Android el 29 de diciembre de 2026, no todavia en un telefono real.
- El archivo Q4_K_M ocupa 806.064.768 bytes, el mismo tamano y tipo que el archivo de Gemma 3 1B con el que se probo la aplicacion en telefonos de 2 GB.
- VRAM estimada para inferencia en GPU: no disponible en la informacion proporcionada. Por el tamano del archivo (0,8 GB) y el contexto de 8192 tokens, cabe en cualquier GPU consumer con 2 GB o mas, pero no hay mediciones publicadas.
- GPU recomendadas: no disponibles.
- Despliegue: `llama.cpp` (el archivo se genero con la build b13435 y la model card propone `llama-server -m jonaki-run-a-step1500-Q4_K_M.gguf -c 8192`). No hay datos de compatibilidad con vLLM, TGI u Ollama.
- Parametros de muestreo recomendados: temperatura 0,4, top-k 64, top-p 0,95, penalizacion de repeticion 1,05 sobre los ultimos 128 tokens y maximo 400 tokens nuevos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jonaki (Q4_K_M) | Base Gemma 3 1B | 8192 (uso recomendado) | 48-50 % en la evaluacion ciega; 97,2 % de citas; 96,7 % de rechazos correctos | Gemma | GGUF publico en Hugging Face; preview |
| Gemma 3 1B IT QAT Q4_0 (base) | 1B | No disponible en la informacion | 52 % en la evaluacion ciega; 26,3 % de citas; 0 % de rechazos correctos | Gemma | Publico en Hugging Face |
| Jonaki Q8_0 | Base Gemma 3 1B | No disponible | 51 % en la evaluacion ciega; 1.069 MB | Gemma | Build interno citado en la model card, no listado en la tabla de archivos |
| Gemma 3 1B con otros ajustes RAG | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparacion solo es posible contra su modelo base y contra otras cuantizaciones del mismo checkpoint; no se dispone de datos de modelos de otros autores en esta tarea.

## Limitaciones y advertencias

- Correccion: es un modelo de 1B y falla aproximadamente con la misma frecuencia que su base (50 % frente a 52 % en la evaluacion ciega). Los estudiantes deben contrastar las respuestas con el libro.
- Afirmaciones falsas: la model card incluye un apartado de limites dedicado a afirmaciones falsas que aparece truncado en la informacion disponible; la evaluacion ciega registra 44 respuestas con alguna afirmacion falsa en la base y 38 en Jonaki sobre 88 preguntas.
- Dependencia del contexto recuperado: sin pasajes es poco fiable, porque esta entrenado para responder a partir de ellos y no de memoria. La calidad final depende del modelo de busqueda y de que el pasaje relevante este entre los cuatro recuperados (faltaba en 9 de 88 en la prueba).
- Ambito cerrado: solo cubre los libros de texto NCTB de cursos 9 y 10 en bengali e ingles. No es un asistente general ni esta validado para otros niveles, asignaturas o idiomas.
- Peticiones de imagen: la tasa de acierto en apuntar a la figura correcta es del 78,3 %, por debajo del objetivo del 90 %.
- Rechazo excesivo: rechaza un 2,5 % de preguntas que si tenian respuesta en los pasajes (objetivo: como maximo 5 %).
- Desbordamiento y formato: en Q4_0 la tasa de respuestas desbordadas es praticamente nula, pero las comprobaciones de comportamiento se hicieron sobre Q4_0 y no sobre el Q4_K_M publicado, que segun el autor esta mas cerca del modelo entrenado.
- Estado del proyecto: es una preview de un proceso de entrenamiento, no un lanzamiento de aplicacion. Los archivos publicados no se reemplazan: cada version nueva recibira un nombre nuevo y las publicaciones de aplicacion se haran en `models/<ID>/` con un manifiesto firmado.
- Licencia: se distribuye bajo licencia Gemma, con los terminos y restricciones de uso comercial que establece la licencia de Google para la familia Gemma; conviene revisarlos antes de uso en produccion.
- Ausencia de datos de produccion: las mediciones de memoria se hicieron en emulador de Android, no en un telefono real; no hay datos de latencia, throughput ni funcionamiento en GPU publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/szmanz/jonaki
- Modelo base: https://huggingface.co/google/gemma-3-1b-it-qat-q4_0-unquantized
- Archivo citado: `previews/run-a/jonaki-run-a-step1500-Q4_K_M.gguf` (SHA-256 `5989e34802d4698c9136198d60db0d7340847cd3f3d31510b977e59f93d8d984`), referenciado dentro del repositorio del modelo
- No se han encontrado papers, blogs, repositorios de codigo ni demos adicionales en la informacion disponible.
