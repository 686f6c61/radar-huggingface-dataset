# szmanz/prodip

## Resumen
Prodip es un ajuste fino (finetune) del modelo instructivo Gemma 4 E2B QAT de Google, publicado por el usuario szmanz en Hugging Face. Se trata de un asistente de estudio orientado a los libros de texto NCTB de los cursos 9 y 10 de Bangladesh, capaz de responder en bengalí y en inglés. El modelo está diseñado para funcionar en modo offline en teléfonos con 4 GB de memoria, respondiendo a preguntas a partir de fragmentos de texto recuperados de los libros (RAG) y citando las fuentes como [1] a [4].

La propuesta es relevante porque aborda un nicho muy concreto (educación secundaria en Bangladesh) con requisitos de despliegue en dispositivos móviles y con la disciplina de "solo responder con citas": cuando los fragmentos no contienen la respuesta, el modelo emite una frase fija de rechazo en lugar de inventar. El checkpoint publicado corresponde al paso 1.700 de 1.780 de un entrenamiento LoRA sobre 14.236 preguntas, cuantizado en GGUF (Q5_K_M con la tabla de embeddings por capa en Q4_K) para reducir el tamaño del repo a unos 3,0 GB.

Es una versión de vista previa, no una aplicación final: la model card indica que los lanzamientos de la app se publicarán bajo `models/<ID>/` con un manifiesto firmado. Los resultados de la comprobación ciega muestran una puntuación (78%) equivalente a la del modelo base, con respuestas mucho más cortas (51-52 tokens de media frente a 79-83) y sin encadenamientos ni "run-on answers".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base: Gemma 4 E2B, ajuste fino de instrucción) |
| Parametros totales | 4.628.569.635 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 8.192 tokens (valor sugerido en la invocación de ejemplo con `llama-server`) |
| Tipos de cuantizacion | GGUF Q5_K_M con tabla de embeddings por capa en Q4_K; la familia base incluye QAT Q4_0 |
| Idiomas soportados | bengalí (bn), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (251 tensores en Q5_K, 25 en Q6_K, 1 en Q4_K, 264 en F32) |

## Arquitectura y entrenamiento
El modelo parte de `google/gemma-4-E2B-it-qat-q4_0-unquantized`, la variante instruida de Gemma 4 E2B entrenada con QAT para cuantización Q4_0. Sobre esa base se aplicó un LoRA de rango 16 con tasa de aprendizaje 2e-4 durante 1.780 pasos, con 8 preguntas por paso (14.236 preguntas en total, cada una con dos formulaciones posibles de las que se usó una). Los datos provienen del texto OCR de los libros de texto de los cursos 9 y 10 en sus ediciones bengalí e inglesa: pares de pregunta y respuesta generados por un Gemma 4 31B local y filtrados con una pasada de evaluación que conservó solo las respuestas fundamentadas. Se añadieron rechazos (cuando los fragmentos no contienen la respuesta), peticiones de imágenes del libro y conversaciones de dos turnos.

Los capítulos se dividieron en conjuntos de entrenamiento, validación y test de forma que los capítulos de test nunca aparecieron en el entrenamiento. La pérdida de validación bajó de 1,383 a 0,559 en el paso 1.700, su mínimo, sin que la pérdida de entrenamiento divergiera, lo que sugiere ausencia de memorización. El adaptador se fusionó en float32, se convirtió a GGUF F32 y se cuantizó. El archivo Q5_K_M escogido sustituye la tabla de embeddings por capa por un Q4_K para ahorrar 606 MB (1.926.758.400 a 1.321.205.760 bytes), reduciendo el cómputo a un tamaño menor que Q4_K_M manteniendo un 92,4 % de coincidencia en el token más probable y una divergencia KL media de 0,029 frente a la versión F32.

## Capacidades
- Generación de texto con respuesta fundamentada en fragmentos: solo responde a partir de hasta cuatro pasajes numerados [1] a [4].
- Citas explícitas de los pasajes utilizados en cada respuesta.
- Rechazo controlado: cuando los pasajes no contienen la respuesta, emite una frase fija en lugar de improvisar.
- Respuesta en el idioma de la pregunta (bengalí o inglés, según el caso).
- Conversaciones de dos turnos (el entrenamiento incluye diálogos de este tipo).
- Peticiones de imágenes del libro (el modelo reconoce y gestiona este tipo de solicitud).
- No está entrenado para responder desde su memoria paramétrica: sin pasajes el comportamiento es poco fiable.
- No se documentan capacidades de tool calling, visión ni audio en la información disponible.
- Parámetros de muestreo recomendados: temperatura 0,4, top-k 64, top-p 0,95, penalización de repetición 1,05 en los últimos 128 tokens, máximo 400 tokens nuevos.

## Casos de uso
- Tutor de estudio offline en móvil: la app indexa los libros NCTB y, en cada consulta, recupera hasta cuatro pasajes que se pasan al modelo junto con la pregunta. El modelo devuelve la respuesta corta y cita las fuentes. Encaja porque el archivo GGUF ocupa unos 3,0 GB y está pensado para dispositivos con 4 GB de memoria.
- Soporte de búsqueda dentro del aula sin conexión: en escuelas con conectividad intermitente, un servidor local con `llama-server` puede atender peticiones de varios alumnos sobre el contenido del temario, usando los fragmentos recuperados como soporte y citándolos.
- Evaluación automática con trazabilidad de fuentes: para docentes que quieren verificar de dónde sale cada respuesta, las citas [1]-[4] permiten auditar el pasaje exacto que respalda la afirmación.
- Contenido bilingüe bengalí-inglés: el modelo responde en el idioma de la pregunta y fue entrenado con ambas ediciones de los libros, lo que permite atender a estudiantes con distintos niveles de dominio del inglés.
- Filtro de abstención ante preguntas fuera de temario: si el recuperador no encuentra pasajes relevantes, el modelo devuelve el rechazo fijo, lo que reduce el riesgo de respuestas inventadas en una aplicación educativa.
- Generación de cuestionarios y resúmenes basados en capítulos: dado un conjunto de pasajes, puede producir preguntas y respuestas verificables y coherentes con el temario, siempre que se le entreguen los extractos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card sí incluye una evaluación ciega sobre 88 preguntas de estudiantes de capítulos de test, con cuatro evaluadores automáticos y puntuación de 0 a 2:

| Modelo | Puntuación | Correctas | Incorrectas | Respuestas con afirmación falsa | Run-on | Longitud media |
|---|---|---|---|---|---|---|
| Gemma 4 E2B QAT Q4_0 (base), seed 3407 | 77% | 62 | 14 | 12 | 9 | 79 tokens |
| Gemma 4 E2B QAT Q4_0 (base), seed 1 | 78% | 61 | 12 | 12 | 12 | 83 tokens |
| Prodip (este archivo), seed 3407 | 78% | 62 | 13 | 13 | 0 | 52 tokens |
| Prodip (este archivo), seed 1 | 78% | 60 | 10 | 14 | 1 | 51 tokens |

También se midió comportamiento sobre 320 registros de capítulos de test, con media de dos semillas:

| Comprobación | Objetivo | Gemma 4 E2B QAT Q4_0 | Prodip |
|---|---|---|---|
| Termina limpiamente | ≥ 98 % | 93,8 % | 100 % |
| Cita un pasaje | ≥ 90 % | 91,3 % | 99,8 % |
| La cita apunta a un pasaje mostrado | ≥ 98 % | 98,3 % | 100 % |
| Responde en el idioma de la pregunta | ≥ 98 % | 61,3 % | 100 % |
| Rechaza una pregunta respondible | ≤ 5 % | 0 % | 0,3 % |
| Rechaza cuando faltan pasajes | no disponible | no disponible | no disponible |

Y la tabla comparativa de cuantizaciones frente a la fusión F32:

| Build | Tamaño | Coincidencia en último token | Deriva (KL media) |
|---|---|---|---|
| Q8_0 | 4.974.950.528 bytes | 98,4 % | 0,002 |
| Q6_K | 3.857.371.264 bytes | 94,4 % | 0,016 |
| Q5_K_M | 3.644.245.120 bytes | 92,8 % | 0,029 |
| Q5_K_M + tabla por capa Q4_K (este archivo) | 3.038.692.480 bytes | 92,4 % | 0,029 |
| Q4_K_M | 3.443.655.808 bytes | 84,9 % | 0,143 |
| Q4_0 | 3.377.051.776 bytes | 80,8 % | 0,231 |

## Requisitos de hardware
- VRAM estimada: no disponible de forma explícita; el archivo GGUF ocupa 3.038.692.480 bytes y la model card indica que está pensado para teléfonos con 4 GB de memoria. El consumo en tiempo de respuesta "no se conoce" según el autor.
- GPU recomendadas: no disponible; el despliegue de referencia es `llama-server -m prodip-run-a-step1700-Q5_K_M-ple-q4_k.gguf -c 8192`, lo que sugiere ejecución en CPU o en dispositivos con poca memoria.
- Cabe en GPUs de consumo: sí, previsiblemente en tarjetas de 8 GB o más con el GGUF de ~3 GB, aunque el autor no publica mediciones por GPU.
- Opciones de despliegue: llama.cpp (versión b13435 o posterior); el formato GGUF y los metadatos de endpoints compatibles apuntan a entornos tipo servidor local. No se documentan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponible. No se ha medido en teléfono ni en GPU.
- Contexto de ejecución sugerido: ventana de 8.192 tokens con `-c 8192`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Prodip (szmanz/prodip) | 4.628.569.635 | 8.192 tokens (sugerido) | 78 % en evaluación ciega; 100 % terminación limpia; 99,8 % citas | Apache 2.0 | GGUF 3,0 GB en Hugging Face |
| Gemma 4 E2B QAT Q4_0 (base) | no disponible | no disponible | 77-78 % en evaluación ciega; 93,8 % terminación; 91,3 % citas | no disponible en la información | Hugging Face (google/gemma-4-E2B-it-qat-q4_0-unquantized) |
| Qwen 2.5 3B Instruct u otros asistentes pequeños | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks estándar ni de parámetros de otros modelos comparables en la información proporcionada, por lo que la comparativa se limita a la relación con el modelo base.

## Limitaciones y advertencias
- Es una vista previa, no un lanzamiento de aplicación. Los lanzamientos oficiales se publicarán en `models/<ID>/` con un manifiesto firmado, y los archivos actuales no se reemplazarán: una nueva versión tendrá un nombre nuevo.
- Sin pasajes de contexto no es fiable: el modelo está entrenado para responder a partir de fragmentos, no de memoria.
- Hace aproximadamente tantas afirmaciones falsas como el modelo base (13-14 de 88 frente a 12 del base en la evaluación ciega).
- Solo idiomas bengalí e inglés; cualquier otra lengua queda fuera del ámbito de entrenamiento.
- No hay medición real de memoria ni latencia en teléfono; el requisito de 4 GB de memoria es una indicación del autor, no un dato verificado.
- No se documentan capacidades de tool calling, ni de visión o audio.
- Sesgos conocidos: no se detallan en la información disponible; al depender de libros de texto y de un juez automático para filtrar datos, los sesgos del temario NCTB y del evaluador pueden persistir.
- Riesgo de alucinación: en las preguntas donde los cuatro pasajes recuperados no incluyen la respuesta (9 de 88 en la evaluación), el modelo puede emitir afirmaciones falsas o rechazos erróneos (tasa de rechazo de pregunta respondible 0,3 %).
- Restricciones de licencia: Apache 2.0 permite uso comercial; no obstante, la model card recomienda usar los lanzamientos firmados, no los archivos de vista previa, para producción.

## Enlaces
- Hugging Face: https://huggingface.co/szmanz/prodip
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it-qat-q4_0-unquantized
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la información proporcionada.
