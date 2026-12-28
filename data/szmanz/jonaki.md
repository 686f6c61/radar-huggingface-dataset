# szmanz/jonaki

## Resumen

Jonaki (জোনাকি) es un ajuste fino (LoRA) del modelo `google/gemma-3-1b-it-qat-q4_0-unquantized` desarrollado por el usuario szmanz, orientado a la ayuda al estudio sobre los libros de texto del bachillerato de Bangladés (NCTB, clases 9 y 10) en bengalí e inglés. El modelo no responde desde memoria paramétrica: está entrenado para generar respuestas extractivas a partir de hasta cuatro pasajes de texto proporcionados por la aplicación, citarlos como [1] a [4] y responder en el idioma de la pregunta.

Con 999.885.952 parámetros (aproximadamente 1.000 millones) y un único archivo GGUF cuantizado en Q4_K_M de 806 MB, el modelo está diseñado para ejecutarse offline en teléfonos con 2-3 GB de memoria. Su relevancia radica en el enfoque de RAG restringido y de bajo coste computacional: el propio autor publica métricas de comportamiento (tasa de citación del 97,2 %, 96,7 % de rechazos correctos ante pasajes sin respuesta, 100 % de respuestas en el idioma de la pregunta) que lo sitúan como un caso interesante de ajuste fino especializado sobre un modelo base muy pequeño.

Esta versión es una vista previa (preview) del primer ciclo de entrenamiento, no un lanzamiento de aplicación. El autor indica que las versiones de aplicación se publicarán bajo `models/<ID>/` con un manifiesto firmado y que los archivos no se reemplazan: cada nueva versión recibe un nombre nuevo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base: Gemma 3 1B, instruido y entrenado para Q4_0) |
| Parametros totales | 999.885.952 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la documentación menciona `llama-server -c 8192` como ejemplo de despliegue) |
| Tipos de cuantizacion | GGUF Q4_K_M (distribuido); el autor compara además Q8_0 y Q4_0 |
| Idiomas soportados | bengalí (bn) e inglés (en) |
| Licencia | Gemma |
| Formato de pesos | GGUF (`previews/run-a/jonaki-run-a-step1500-Q4_K_M.gguf`, 806.064.768 bytes) |

Detalle de la mezcla de cuantización del archivo GGUF: 39 tensores en Q4_K, 117 en Q5_0, 13 en Q6_K, 14 en Q8_0 (incluido el embedding de tokens) y 157 en F32.

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-3-1b-it-qat-q4_0-unquantized`, la variante instruction-tuned de Gemma 3 1B entrenada con QAT para Q4_0. Sobre ese base se aplicó una LoRA de rango 16 con tasa de aprendizaje 2e-4 durante una pasada de 14.236 preguntas, con 8 preguntas por paso. Cada pregunta aparece una única vez y en una de sus dos formulaciones. El checkpoint publicado corresponde al paso 1.500 de 1.780; la pérdida de validación pasó de 2,566 antes del entrenamiento a 0,894 en ese paso.

Los datos de entrenamiento son pares pregunta-respuesta extraídos por OCR de los libros de texto NCTB de clases 9 y 10, tanto en su edición en bengalí como en inglés. Un Gemma 4 31B local generó las respuestas y una pasada de juicio conservó las que estaban fundamentadas en los pasajes. Todas las respuestas citan sus pasajes. El conjunto incluye además rechazos (cuando los pasajes no contienen la respuesta), peticiones de imágenes del libro y conversaciones de dos turnos. Los capítulos se dividieron en conjunto de entrenamiento, validación y test, de modo que los capítulos de test no se vieron durante el entrenamiento. El adaptador se fusionó en float32, se convirtió a GGUF f32 y después se cuantizó a Q4_K_M con llama.cpp b13435.

## Capacidades

- Generación de texto con asistencia RAG: responde únicamente a partir de hasta cuatro pasajes numerados [1] a [4] incluidos en el turno de usuario del chat template de Gemma 3.
- Citación de fuentes: la métrica "cita un pasaje" alcanza el 97,2 % y el 100 % de las citas apuntan a un pasaje mostrado, según la comprobación de comportamiento sobre 320 registros de test (ejecutada sobre una cuantización Q4_0 del mismo checkpoint).
- Rechazo guiado: cuando los pasajes no contienen la respuesta, emite una frase fija de rechazo (96,7 % de rechazo correcto en la comprobación de comportamiento); la tasa de rechazo de preguntas que sí se pueden responder es del 2,5 %.
- Adaptación idiomática: responde en el idioma de la pregunta (100 % en la comprobación de comportamiento en bn/en).
- Conversación multi-turno limitada: se entrenó con conversaciones de dos turnos.
- Peticiones de imágenes: detecta cuando el alumno pide una figura del libro y la señala (78,3 % de acierto en apuntar a la figura, frente al 55,0 % del modelo base).
- Respuestas concisas: longitud media de 48-49 tokens en la evaluación ciega (frente a 116 tokens del base) y prácticamente sin derivas de texto (0-1 respuestas "run-on" frente a 27).
- No es fiable sin pasajes: el autor indica explícitamente que el modelo está entrenado para responder a partir de ellos y no de memoria.
- No se documentan capacidades de tool calling, agentes, visión ni modo de razonamiento extendido.

## Casos de uso

- Aplicación de estudio offline en dispositivos móviles: con 806 MB en Q4_K_M, el archivo cabe en teléfonos con 2-3 GB de RAM y permite consultas sin conexión sobre libros NCTB de clases 9 y 10. El propio autor está desarrollando una app que combina el modelo con una búsqueda local de pasajes.
- Tutoría con recuperación de fuentes (RAG): el modelo genera respuestas fundamentadas con citas [1]-[4] que la aplicación puede mostrar al alumno como referencias verificables del texto.
- Preparación de respuestas en bengalí e inglés: al responder en el idioma de la pregunta con el 100 % de adherencia medida, sirve para alumnos con materiales en cualquiera de las dos ediciones.
- Filtro de peticiones no fundamentadas: el 96,7 % de rechazo cuando los pasajes no contienen la respuesta permite cerrar consultas sobre contenidos fuera del temario sin respuestas inventadas.
- Localización de figuras y diagramas del libro: la detección de peticiones de imágenes (78,3 %) permite redirigir al alumno a la página o figura correspondiente.
- Generación de resúmenes de capítulo con citas: el modelo emite respuestas de entre 48 y 57 tokens, útiles como respuestas de flashcard o mini-resúmenes que enlazan al pasaje del libro.
- Telemetría y evaluación de RAG educativo: las métricas de comportamiento del autor (cita, idioma, rechazo, F1 de solapamiento léxico) sirven como plantilla para evaluar iteraciones de ajuste fino sobre modelos de 1B.

## Benchmarks y rendimiento

El autor no publica benchmarks genéricos (MMLU, HumanEval, GSM8K). Publica dos evaluaciones específicas sobre capítulos de test.

Evaluación ciega con 88 preguntas de estudiantes, cuatro pasajes por pregunta, cuatro evaluadores IA con puntuación 0-2:

| Modelo | Puntuación | Aciertos | Fallos | Respuestas con afirmación falsa | Respuestas desbordadas | Longitud media |
|---|---|---|---|---|---|---|
| Gemma 3 1B QAT, Q4_0 (base) | 52 % | 32 | 29 | 44 | 27 | 116 tokens |
| Jonaki, Q8_0 | 51 % | 33 | 32 | 38 | 1 | 57 tokens |
| Jonaki, Q4_K_M, seed 3407 | 50 % | 31 | 31 | 38 | 0 | 48 tokens |
| Jonaki, Q4_K_M, seed 1 | 48 % | 29 | 32 | 36 | 1 | 49 tokens |

Comprobación de comportamiento sobre 320 registros de test (media de dos semillas; ejecutada sobre una cuantización Q4_0 del mismo checkpoint, no sobre el archivo Q4_K_M publicado):

| Comprobación | Objetivo | Gemma 3 1B QAT Q4_0 | Jonaki Q4_0 |
|---|---|---|---|
| Termina limpiamente | ≥98 % | 90,5 % | 99,8 % |
| Cita un pasaje | ≥90 % | 26,3 % | 97,2 % |
| Las citas apuntan a un pasaje mostrado | ≥98 % | 98,1 % | 100 % |
| Responde en el idioma de la pregunta | ≥98 % | 85,2 % | 100 % |
| Rechaza preguntas respondibles | ≤5 % | 0 % | 2,5 % |
| Rechaza cuando los pasajes no contienen la respuesta | mayor es mejor | 0 % | 96,7 % |
| Solapamiento de palabras con la respuesta de referencia (F1) | mayor es mejor | 0,354 | 0,435 |
| Cita el pasaje que contiene la respuesta | mayor es mejor | 70,5 % | 81,8 % |
| Las peticiones de imagen apuntan a la figura del libro | ≥90 % | 55,0 % | 78,3 % |
| Longitud de respuesta frente a la referencia | 0,7 a 1,3 | 1,35 | 0,74 |

Comparación de cuantizaciones frente a la fusión en precisión completa sobre 40 pasajes de test:

| Build | Tamano | Mismo token top-1 | Perplejidad |
|---|---|---|---|
| Q8_0 | 1.069 MB | 98,7 % | +0,6 % |
| Q4_K_M (archivo publicado) | 806 MB | 91,2 % | +4,5 % |
| Q4_0, todos los pesos | 1.004 MB | 81,7 % | +16,8 % |

## Requisitos de hardware

- VRAM/RAM para inferencia: aproximadamente 1 GB para el archivo Q4_K_M de 806 MB, más las asignaciones del contexto (la documentación indica `-c 8192` como ejemplo).
- Diseñado para teléfonos con 2-3 GB de memoria; el archivo es del mismo tamaño y tipo que el archivo Gemma 3 1B con el que se probó la app en teléfonos de 2 GB.
- GPU: no se especifican GPU recomendadas. Un modelo de 1B en Q4_K_M entra en cualquier GPU consumer (RTX 3060, RTX 4090, Apple Silicon, o incluso CPU/ARM móvil); el autor no publica datos de latencia ni throughput.
- Despliegue: llama.cpp (`llama-server -m jonaki-run-a-step1500-Q4_K_M.gguf -c 8192`), con cuantización generada por llama.cpp b13435. No se documentan requisitos para vLLM, TGI u Ollama; el formato GGUF permite usarlos si admiten el modelo base.
- Ajustes de muestreo recomendados por el autor: temperatura 0,4, top-k 64, top-p 0,95, penalización de repetición 1,05 sobre los últimos 128 tokens y máximo de 400 tokens nuevos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Rendimiento en la tarea |
|---|---|---|---|---|---|
| Jonaki (Q4_K_M) | 999.885.952 | no disponible (ejemplo con -c 8192) | Gemma | bn, en | Puntuación 48-50 %; cita 97,2 %; rechazo 96,7 % |
| Gemma 3 1B IT QAT Q4_0 (base) | ~1.000 millones | no disponible | Gemma | multilingüe (según Google) | Puntuación 52 %; cita 26,3 %; rechazo 0 % |
| Jonaki Q8_0 | mismo checkpoint | no disponible | Gemma | bn, en | Puntuación 51 %; 1.069 MB |

No se aportan comparaciones con otros modelos de la misma categoría (p. ej. ajustes finos de 1B para RAG educativo en bengalí); no disponible.

## Limitaciones y advertencias

- Corrección: el modelo es de 1B y falla con aproximadamente la misma frecuencia que el base; los estudiantes deben comprobar las respuestas contra el libro.
- Afirmaciones falsas: alrededor de 4 de cada 10 respuestas incluyen algún dato falso, la mayoría con el pasaje correcto delante (nombra bien a la persona o el término y añade un detalle que el pasaje no dice).
- Pasajes ausentes: el rechazo se aprendió mayoritariamente de peticiones fuera de temario; de las 9 preguntas evaluadas cuyos pasajes no contenían la respuesta, el texto de la model card se corta sin especificar el resultado.
- Dependencia de los pasajes: sin pasajes proporcionados el modelo no es fiable; está entrenado para responder a partir de ellos, no de memoria.
- Vista previa: no es un lanzamiento de aplicación; las versiones de aplicación irán bajo `models/<ID>/` con manifiesto firmado.
- Longitud de contexto: no disponible y no se especifica en la documentación (la aplicación usa 8.192 en el ejemplo).
- Licencia Gemma: sujeta a los términos de uso de Gemma de Google; conviene revisar las restricciones de uso comercial y el cumplimiento de la política de uso prohibido antes de desplegar en producción.
- Idiomas limitados a bengalí e inglés.
- Cobertura del temario: entrenado solo sobre los libros NCTB de clases 9 y 10, en sus ediciones bn y en.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/szmanz/jonaki
- Modelo base: https://huggingface.co/google/gemma-3-1b-it-qat-q4_0-unquantized
- Archivo GGUF: `previews/run-a/jonaki-run-a-step1500-Q4_K_M.gguf` (806.064.768 bytes, SHA-256 `5989e34802d4698c9136198d60db0d7340847cd3f3d31510b977e59f93d8d984`)
- Licencia Gemma: no se incluye URL en la información disponible.
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
