# szmanz/prodip

## Resumen
Prodip (প্রদীপ) es un ajuste fino (LoRA mergeado) del modelo base `google/gemma-4-E2B-it-qat-q4_0-unquantized`, desarrollado por el usuario de Hugging Face `szmanz`. Está pensado como asistente de estudio para los libros de texto de clase 9-10 de Bangladesh (NCTB), en bengalí (bn) e inglés (en), y opera en modo de generación aumentada por recuperación (RAG): recibe hasta cuatro pasajes numerados y responde citándolos como [1] a [4].

El objetivo es ejecutarse de forma offline en teléfonos Android con memoria limitada (el autor recomienda 6 GB de RAM y 8 GB de almacenamiento libre para la app completa). El modelo tiene 4.628.569.635 parámetros según los metadatos del Hub, un repositorio de 6,1 GB y se distribuye como GGUF cuantizado (Q5_K_M con la tabla de embeddings por capa en Q4_K) de 3.038.692.480 bytes. Se publica bajo licencia Apache 2.0.

La relevancia actual radica en su enfoque de cuantización selectiva para modelos Gemma 4 E2B (que tienen una tabla de embeddings por capa muy grande) y en su evaluación centrada en RAG fiel para un dominio educativo concreto, con resultados de grading ciego y comprobaciones de comportamiento que muestran 100 % de paradas limpias y 99,8 % de citas correctas en su conjunto de test.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tune LoRA de Gemma 4 E2B; familia Gemma 4) |
| Parametros totales | 4.628.569.635 (según metadatos del Hub) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (recomendación de ejecución con `-c 8192`) |
| Tipos de cuantizacion | Q5_K_M (251 tensores), Q6_K (25, incluyendo el token embedding completo), Q4_K (1, tabla per-layer de embeddings), F32 (264 tensores); el repositorio contiene una única variante GGUF |
| Idiomas soportados | Bengalí (bn) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (producido con llama.cpp b13435 desde un merge en float32) |

## Arquitectura y entrenamiento
Prodip es un ajuste fino supervisado sobre `google/gemma-4-E2B-it-qat-q4_0-unquantized`, la variante instructiva de Gemma 4 E2B entrenada para cuantización Q4_0. El método fue un LoRA de rango 16 con tasa de aprendizaje 2e-4 sobre 14.236 preguntas, procesadas 8 por paso; cada pregunta aparece una sola vez con una de sus dos formulaciones posibles. Los datos proceden del texto OCR de los libros de clase 9-10 (ediciones en bengalí e inglés) y los pares pregunta-respuesta fueron generados por una versión local de Gemma 4 31B, con un pase de filtrado que conservó únicamente las respuestas fundamentadas en pasajes. Los capítulos se separaron en conjuntos de entrenamiento, validación y test para evitar fugas.

El entrenamiento se detuvo en el paso 1.700 de 1.780 porque la pérdida de validación no bajó más de 0.003 durante cinco comprobaciones consecutivas. La pérdida de validación pasó de 1.383 antes del entrenamiento a 0.559 en el paso 1.700 (su mínimo), con una pérdida de entrenamiento similar, lo que sugiere ausencia de memorización. La selección entre el paso 1.500 y el 1.700 se motivó por el mejor comportamiento del 1.700 en seis promotores de red-team donde diferían. El adaptador se fusionó en float32, se convirtió a GGUF F32 y se cuantizó con llama.cpp.

La innovación destacable está en la cuantización: en Gemma 4 E2B la tabla de embeddings por capa es muy grande. El autor la almacena en Q4_K en lugar de Q6_K, lo que reduce el archivo en 606 MB respecto al Q5_K_M estándar (1.926.758.400 bytes en Q6_K frente a 1.321.205.760 bytes en Q4_K). Según la comparativa publicada frente al merge de precisión completa en 12 ventanas de 1.024 tokens de test, esta variante conserva el mismo top token un 92,4 % de las veces con una deriva (KL media) de 0,029, prácticamente idéntica al Q5_K_M estándar (92,8 % / 0,029) y mucho mejor que Q4_K_M (84,9 % / 0,143) o Q4_0 (80,8 % / 0,231).

## Capacidades
- Generación de texto conversacional en bengalí e inglés, respondiendo en el idioma de la pregunta.
- Respuestas fundamentadas (grounded) en hasta cuatro pasajes de libro de texto numerados [1] a [4], con citas explícitas de los pasajes utilizados.
- Rechazos controlados: cuando los pasajes no contienen la respuesta, emite una frase fija indicando que no puede responder (diseñado específicamente para reducir alucinación en ese contexto).
- Manejo de peticiones de imágenes del libro ("requests for the book's pictures") y de conversaciones de dos turnos, según la model card.
- No se describe soporte de tool calling ni function calling.
- No se describe modo thinking ni capacidades de visión, audio o agentes multi-paso.
- Capacidad no fiable fuera del esquema RAG: el modelo está entrenado para responder a partir de pasajes, no de memoria.

## Casos de uso
- Asistente de estudio offline para estudiantes de clase 9-10 en Bangladesh: la app recupera pasajes del libro NCTB y Prodip responde citándolos [1]-[4], con ejecución local mediante llama.cpp en teléfono, permitiendo el uso sin conexión con 6 GB de RAM recomendados.
- Integración en un pipeline RAG educativo: un buscador local localiza fragmentos y el modelo los sintetiza con citas, útil para plataformas de repaso que necesitan trazabilidad de la fuente en un contexto de 8.192 tokens.
- Evaluación automática de comprensión lectora: el modelo puede redactar respuestas y justificarlas con fragmentos concretos del texto, facilitando la creación de bancos de preguntas corregibles.
- Traducción/glosario bilingüe bengalí-inglés a partir del material de clase: dado que responde en el idioma de la pregunta y fue entrenado con ambas ediciones de los libros, sirve para consultas cruzadas de conceptos.
- Despliegue como servidor ligero (`llama-server -m ... -c 8192`) en dispositivos de borde o entornos sin conectividad (aulas, zonas rurales), con un modelo de ~3 GB de tamaño.
- Uso educativo en aplicaciones de refuerzo con refusal controlado: cuando los pasajes no contienen la respuesta, el modelo devuelve una negativa fija, lo que reduce el riesgo de contenido incorrecto para menores.

## Benchmarks y rendimiento
El autor publica dos evaluations propias (no benchmarks estándar como MMLU o HumanEval):

Grading ciego: 88 preguntas de capítulos de test, con los cuatro pasajes recuperados por la app (en 79 de ellas el pasaje con la respuesta estaba entre los cuatro). Cuatro evaluadores de IA puntuaron cada respuesta sin conocer el modelo (2 = correcta y completa, 1 = parcial, 0 = incorrecta o sin respuesta).

| Modelo | Puntuación | Correctas | Incorrectas | Respuestas con afirmación falsa | Respuestas desbordadas | Longitud media |
|---|---|---|---|---|---|---|
| Gemma 4 E2B QAT Q4_0 (base), seed 3407 | 77 % | 62 | 14 | 12 | 9 | 79 tokens |
| Gemma 4 E2B QAT Q4_0 (base), seed 1 | 78 % | 61 | 12 | 12 | 12 | 83 tokens |
| Prodip (este archivo), seed 3407 | 78 % | 62 | 13 | 13 | 0 | 52 tokens |
| Prodip (este archivo), seed 1 | 78 % | 60 | 10 | 14 | 1 | 51 tokens |

Comprobación de comportamiento: 320 registros de capítulos de test, media de dos seeds:

| Comprobación | Objetivo | Gemma 4 E2B QAT Q4_0 | Prodip (este archivo) |
|---|---|---|---|
| Parada limpia | al menos 98 % | 93,8 % | 100 % |
| Cita un pasaje | al menos 90 % | 91,3 % | 99,8 % |

Nota: la tabla publicada en la model card está truncada, por lo que no hay más comprobaciones disponibles.

Cuantización frente al merge de precisión completa (12 ventanas de 1.024 tokens de test, top token coincidente y deriva KL media):

| Build | Tamaño | Top token coincidente | Deriva |
|---|---|---|---|
| Q8_0 | 4.974.950.528 bytes | 98,4 % | 0,002 |
| Q6_K | 3.857.371.264 bytes | 94,4 % | 0,016 |
| Q5_K_M | 3.644.245.120 bytes | 92,8 % | 0,029 |
| Q5_K_M con tabla per-layer Q4_K (este archivo) | 3.038.692.480 bytes | 92,4 % | 0,029 |
| Q4_K_M | 3.443.655.808 bytes | 84,9 % | 0,143 |
| Q4_0 | 3.377.051.776 bytes | 80,8 % | 0,231 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- Hardware objetivo: teléfonos Android 9 o posterior. La model card recomienda 6 GB de RAM, 8 GB de almacenamiento libre y 3,5 GB de descarga una sola vez (incluyendo el modelo de búsqueda y los libros de texto). Medido en emulador el 29 de diciembre de 2026, aún no probado en un teléfono físico.
- Tamaño del archivo GGUF: 3.038.692.480 bytes (~3,04 GB). El repositorio pesa 6,1 GB.
- Ejecución recomendada: `llama-server -m prodip-run-a-step1700-Q5_K_M-ple-q4_k.gguf -c 8192`.
- Muestreo recomendado: temperatura 0,4, top-k 64, top-p 0,95, penalización de repetición 1,05 sobre los últimos 128 tokens, máximo 400 tokens nuevos.
- Opciones de despliegue: llama.cpp (b13435 mencionado), llama-server; no se mencionan vLLM, Ollama ni TGI en la model card.
- GPU recomendadas y latencia/throughput: no disponibles en la información proporcionada (no se publican mediciones en GPU).
- Aunque no hay duda de que un modelo de ~3 GB cabe en GPUs de consumo (por ejemplo, RTX 3090/4090), no se han publicado cifras concretas de VRAM ni de rendimiento en la documentación disponible.

## Comparativa con modelos similares
No se dispone de comparativas con modelos externos en la model card. Las únicas referencias disponibles son las variantes del propio modelo base:

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Rendimiento declarado |
|---|---|---|---|---|---|
| Prodip (szmanz/prodip) | 4,63 B (metadatos Hub) | 8.192 tokens | Apache 2.0 | Hugging Face (GGUF único) | 78 % en grading ciego; cita 99,8 %; parada limpia 100 % |
| Gemma 4 E2B QAT Q4_0 (base, google/gemma-4-E2B-it-qat-q4_0-unquantized) | no disponible en la información proporcionada | no disponible en la información proporcionada | no disponible en la información proporcionada | Hugging Face | 77-78 % en grading ciego; cita ~91,3 %; parada limpia 93,8 % |
| Otros modelos equivalentes (mismo tamaño o tarea RAG educativa) | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Es una vista previa, no una versión de app: el autor indica que las versiones de app se publicarán en `models/<ID>/` con un manifiesto firmado; los archivos actuales no se reemplazan (una nueva versión recibe nuevo nombre).
- Entrenado para responder a partir de pasajes: sin pasajes no es fiable y puede responder de memoria incorrectamente.
- En el grading ciego hace tantas afirmaciones falsas como el modelo base (12-14 de 88 respuestas), a pesar de citar mejor y parar antes.
- Solo cubre los libros de texto NTCB de clase 9-10; fuera de ese dominio la calidad no está garantizada.
- Idiomas limitados a bengalí e inglés; no se documenta soporte de castellano u otros idiomas.
- Sin soporte documentado de tool calling, visión o agentes; no apto para integraciones que requieran funciones.
- Riesgo de sesgos del material educativo de origen y del modelo generador (Gemma 4 31B) utilizado para crear los pares pregunta-respuesta.
- Licencia Apache 2.0: uso comercial permitido, pero el modelo depende del modelo base de Google y se debe verificar el cumplimiento de las condiciones de Gemma 4.
- Las mediciones de hardware se realizaron en emulador; el rendimiento en teléfonos reales puede variar. No hay cifras de latencia ni throughput.
- La tabla de comprobación de comportamiento de la model card está truncada en la información disponible; faltan varias comprobaciones.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/szmanz/prodip
- Modelo base: google/gemma-4-E2B-it-qat-q4_0-unquantized (referenciado en la model card; no se proporciona URL directa en la información disponible)
- No se han proporcionado otros enlaces (paper, blog, repositorio o demo) en la información disponible.
