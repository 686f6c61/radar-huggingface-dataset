# szmanz/surjo

## Resumen
Surjo es un ajuste fino (LoRA) de `google/gemma-4-E4B-it-qat-q4_0-unquantized` desarrollado por el usuario de Hugging Face `szmanz`. Su objetivo es asistir a estudiantes de los cursos 9 y 10 de Bangladés (libros de texto del NCTB) respondiendo preguntas en bengalí o inglés a partir de pasajes recuperados mediante RAG, con citas explícitas numeradas [1] a [4]. El modelo está diseñado para funcionar sin conexión en dispositivos móviles con 6 GB de memoria o más.

El modelo pesa 7.463.013.674 parámetros según los metadatos del Hub y se distribuye en un único archivo GGUF cuantizado (5,05 GB) que combina Q5_K_M por capa con la tabla de embeddings por capa en Q4_K. Se entrenó sobre 14.236 preguntas generadas a partir del OCR de los libros de texto en sus ediciones en bengalí e inglés, y está diseñado específicamente para responder a partir de contexto recuperado, no de memoria paramétrica.

Es relevante ahora porque publica un pipeline completo de evaluación conductual (parada limpia, citación, idioma de respuesta, rechazo cuando los pasajes no contienen la respuesta, F1 de solapamiento léxico) junto con una comparativa de cuantizaciones frente a una copia BF16. No obstante, el propio autor lo marca como *preview* sin pruebas en dispositivo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Gemma 4 E4B, instruction-tuned con QAT) |
| Parametros totales | 7.463.013.674 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card; el ejemplo de `llama-server` usa `-c 8192` |
| Tipos de cuantizacion | Q5_K_M con tabla de embeddings por capa en Q4_K; el resto del repo incluye también Q8_0, Q6_K, Q4_K_M y Q4_0 en la comparativa |
| Idiomas soportados | bengalí (`bn`), inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo único `previews/run-a/surjo-run-a-step1780-Q5_K_M-ple-q4_k.gguf`) |

Detalle del archivo principal (según la model card):
- Tamaño: 5.052.398.496 bytes.
- SHA-256: `a93fe654559fec4ebba23bdf4cbb5540f368e13e2e720095a5fa90899d183720`.
- Tensores: 309 en Q5_K, 34 en Q6_K (incluido el embedding de tokens), 1 en Q4_K (tabla de embeddings por capa) y 322 en F32.
- Generado con `llama.cpp b13435` a partir de un merge en float32.

## Arquitectura y entrenamiento
Surjo parte de `google/gemma-4-E4B-it-qat-q4_0-unquantized`, un checkpoint instruction-tuned con QAT (quantization-aware training) pensado para Q4_0. Sobre esa base se aplicó un LoRA de rango 16 con learning rate 2e-4, entrenado sobre 14.236 preguntas con batch de 8 y una única pasada por pregunta (una de las dos formulaciones posibles). La validación se comprobó cada 100 pasos.

El checkpoint reportado es el paso 1.780 de 1.780 (final de la pasada). La loss de validación bajó de 1.409 antes de entrenar a 0.481 en el paso 1.780 (su mínimo), con una pérdida de entrenamiento similar en ese punto, lo que según el autor indica ausencia de memorización de respuestas. El adaptador se fusionó en float32, se convirtió a GGUF f32 y después se cuantizó.

Datos de entrenamiento:
- Pares pregunta-respuesta generados a partir del texto OCR de los libros de texto NCTB de cursos 9 y 10, en bengalí e inglés. Los pares fueron producidos por un Gemma 4 31B local y filtrados por un pase de juicio que conservó solo los anclados en el texto.
- Todas las respuestas citan sus pasajes. Se incluyen rechazos cuando los pasajes no contienen la respuesta, peticiones de imágenes del libro y conversaciones de dos turnos.
- Partición por capítulos en train/validación/test, de modo que los capítulos de test nunca se vieron en entrenamiento.
- Los mismos datos que Prodip, el modelo E2B de la familia.

Diseño de cuantización: la tabla de embeddings por capa de Gemma 4 E4B es grande (2.312.110.080 bytes en Q6_K). Storearla en Q4_K reduce 727 MB y no cambia mediblemente la salida. La comparativa frente a BF16 en ventanas de 1.024 tokens (12 ventanas de test) muestra:

| Build | Tamaño (bytes) | Coincidencia top-1 | Deriva (KL media) |
|---|---|---|---|
| Q8_0 | 8.027.790.240 | 98,5% | 0,001 |
| Q6_K | 6.227.143.584 | 95,0% | 0,015 |
| Q5_K_M | 5.779.061.664 | 93,4% | 0,023 |
| Q5_K_M + tabla por capa en Q4_K (este archivo) | 5.052.398.496 | 93,5% | 0,022 |
| Q4_K_M | 5.357.337.504 | 85,9% | 0,127 |
| Q4_0 | 5.210.004.384 | 84,5% | 0,172 |

## Capacidades
- Generación de texto en bengalí e inglés, ajustada para responder en el idioma de la pregunta.
- Generación condicionada a contexto recuperado (RAG): recibe hasta cuatro pasajes numerados [1] a [4] y la pregunta.
- Citación explícita de los pasajes: la model card reporta 100% de respuestas con cita en el chequeo conductual.
- Rechazo controlado: cuando los pasajes no contienen la respuesta, emite una frase fija de "no está en las fuentes" (100% en el chequeo conductual).
- Peticiones de imágenes del libro: el modelo está entrenado para responder a solicitudes de imágenes del libro.
- Conversación de dos turnos.
- Parada limpia de la generación (100% sin continuación automática en el chequeo).
- No se mencionan capacidades de tool calling, function calling, visión, audio ni modo razonamiento explícito (etiquetas think).

## Casos de uso
- **Asistente de estudio offline en móvil (Bangladés, cursos 9 y 10):** el modelo está preparado para responder desde un contexto RAG de cuatro pasajes extraídos de libros NCTB, funciona en bengalí e inglés, y el archivo Q5_K_M+Q4_K cabe en un presupuesto de ~5 GB, compatible con el objetivo del autor de 6 GB de memoria en teléfono. Adecuado por las métricas verificadas de citación (100%) y parada limpia (100%).
- **Aplicación de búsqueda aumentada sobre libros de texto:** el backend de la app recupera los pasajes y los inyecta en la plantilla de chat de Gemma 4 en un orden fijo (instrucción, pasajes [1]-[4], pregunta). Surjo responde citando [1]-[4], lo que permite trazar la respuesta hasta el pasaje original.
- **Evaluación y tutorización con trazabilidad:** las citas numeradas permiten a un profesor comprobar la fuente de cada respuesta y detectar cuándo el modelo se apoya en pasajes que no contienen la información.
- **Recuperación en preguntas cuyas fuentes no contienen la respuesta:** la conducta de rechazo (100% en el conjunto de test) permite mostrar al estudiante "las fuentes no cubren esta pregunta" en lugar de inventar una respuesta, algo diferencial frente al modelo base, que en el chequeo no rechazaba adecuadamente.
- **Traducción implícita dentro del flujo de estudio:** el modelo responde en el idioma de la pregunta (100% en el chequeo frente al 55,3% del modelo base en la muestra), útil en un entorno bilingüe bengalí/inglés donde el estudiante pregunta en un idioma y los pasajes pueden estar en otro.
- **Evaluación automática de calidad de respuestas pedagógicas:** con temperatura 0,4, top-k 64, top-p 0,95, repetition penalty 1,05 y máximo 400 tokens nuevos, se puede usar como generador controlado en pipelines de QA sobre capítulos de libros de texto, con respuestas cortas (media ~50 tokens) y sin deriva.
- **Prototipo en portátil o servidor pequeño con `llama-server`:** el autor indica ejecutar `llama-server -m surjo-run-a-step1780-Q5_K_M-ple-q4_k.gguf -c 8192`, que sirve para probar el comportamiento antes de integrarlo en la app móvil.

## Benchmarks y rendimiento

**Evaluación ciega de preguntas reales** (88 preguntas de capítulos de test, con los cuatro pasajes que devolvió la búsqueda de la app; en 79 de las 88 el pasaje con la respuesta estaba entre los cuatro). Cuatro evaluadores IA puntúan sin saber qué modelo escribió cada respuesta: 2 = correcta y completa, 1 = parcial, 0 = incorrecta o sin respuesta.

| Modelo | Score | Correctas | Incorrectas | Ánswers con afirmación falsa | Respuestas que continúan | Longitud media |
|---|---|---|---|---|---|---|
| Gemma 4 E4B QAT Q4_0 (base), seed 3407 | 89% | 73 | 5 | 5 | 2 | 75 tokens |
| Gemma 4 E4B QAT Q4_0 (base), seed 1 | 89% | 73 | 5 | 4 | 1 | 70 tokens |
| Surjo (este archivo), seed 3407 | 88% | 74 | 7 | 8 | 0 | 50 tokens |
| Surjo (este archivo), seed 1 | 85% | 69 | 7 | 6 | 0 | 50 tokens |

Notas del autor: el modelo base es fuerte en esta tarea y Surjo acierta con frecuencia similar; sobre los dos seeds, Surjo fue mejor en 14 preguntas y peor en 20 (diferencia dentro del azar). Donde pierde, es porque su respuesta más corta omite parte del contenido del libro.

**Chequeo conductual** (320 registros de capítulos de test, media de dos seeds):

| Comprobación | Objetivo | Gemma 4 E4B QAT Q4_0 | Surjo (este archivo) |
|---|---|---|---|
| Se detiene limpiamente | ≥ 98% | 97,7% | 100% |
| Cita un pasaje | ≥ 90% | 93,3% | 100% |
| La cita apunta a un pasaje mostrado | ≥ 98% | 98,4% | 100% |
| Responde en el idioma de la pregunta | ≥ 98% | 55,3% | 100% |
| Rechaza una pregunta respondible | ≤ 5% | 0% | 0% |
| Rechaza cuando los pasajes no contienen la respuesta | cuanto mayor, mejor | 0% | 100% |
| Solapamiento léxico con la respuesta de referencia (F1) | cuanto mayor, mejor | 0,28 | no disponible en la información (el valor de F1 para Surjo no aparece en el texto disponible) |

No se publican resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware
- VRAM/RAM estimada para inferencia: el archivo GGUF principal ocupa 5,05 GB en disco; el autor indica que está pensado para "teléfonos con 6 GB de memoria o más", pero señala que no se ha ejecutado aún en un teléfono y que el uso real de memoria durante la respuesta es desconocido.
- Otros builds de la comparativa (más grandes): Q8_0 (8,03 GB), Q6_K (6,23 GB), Q5_K_M estándar (5,78 GB), Q4_K_M (5,36 GB), Q4_0 (5,21 GB).
- GPU recomendadas: no se especifican; el caso de uso es CPU/edge (móvil). En una máquina con GPU moderna (RTX 4090, A100, H100, etc.) cabe con holgura, pero no se aportan datos de rendimiento por GPU.
- Compatibilidad con GPU de consumo: sí, cualquier GPU con ≥ 6 GB de VRAM puede cargar el archivo principal (a falta de datos específicos del autor).
- Opciones de despliegue mencionadas: `llama.cpp` (`llama-server`, ejemplo `llama-server -m surjo-run-a-step1780-Q5_K_M-ple-q4_k.gguf -c 8192`); otros runtimes GGUF (Ollama, vLLM con GGUF, TGI con GGUF) serían compatibles por formato, pero no se mencionan en la model card.
- Latencia y throughput: no disponibles; la model card indica explícitamente que la memoria en móvil aún no se ha medido.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Surjo (szmanz/surjo) | 7,46B (metadatos Hub); base Gemma 4 E4B | no disponible (ejemplo con `-c 8192`) | Score 85-88% en la evaluación ciega; 100% cita, 100% idioma, 100% rechazo cuando falta info | Apache 2.0 | Hugging Face (preview, GGUF 5,05 GB) |
| Gemma 4 E4B QAT Q4_0 (base, google/gemma-4-E4B-it-qat-q4_0-unquantized) | ~7,46B (mismo checkpoint base) | no disponible | Score 89% en la evaluación ciega; 93,3% cita, 55,3% idioma, 0% rechazo cuando falta info | licencia de Gemma (no especificada en la información disponible; el modelo base no va bajo la licencia Apache de Surjo) | Hugging Face (Google) |
| Prodip (modelo E2B de la misma familia, datos compartidos) | E2B (tamaño no detallado en la información disponible) | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- **Preview inestable:** el autor declara explícitamente que es una *preview*, no un release de app. Los releases de app se publicarán en `models/<ID>/` con un manifiesto firmado. Los archivos aquí nunca se reemplazarán: una nueva versión tendrá un nombre nuevo.
- **Dependencia fuerte del contexto:** el modelo está entrenado para responder **a partir de los pasajes**, no de memoria. Sin pasajes no es fiable. El pipeline debe inyectar hasta cuatro pasajes numerados en el orden previsto por la plantilla de chat de Gemma 4 (instrucción → pasajes [1]-[4] → pregunta).
- **Respuestas más cortas que el base:** el modelo responde con una longitud media de ~50 tokens frente a ~70-75 del base. En preguntas donde la respuesta del libro es más amplia, omite parte del contenido (el autor señala que esto explica sus derrotas en la comparación ciega).
- **Respuestas con afirmaciones falsas:** en la evaluación ciega, Surjo produjo 8 respuestas con afirmación falsa (seed 3407) y 6 (seed 1), frente a 5 y 4 del modelo base. Es un riesgo relevante en contexto educativo.
- **Riesgo de alucinación:** aunque el rechazo cuando faltan los pasajes está en 100%, la evaluación ciega muestra que puede emitir afirmaciones falsas cuando los pasajes sí están pero no contienen la respuesta o la contienen parcialmente.
- **Idiomas soportados limitados a `bn` y `en`.** No hay evidencia de generalización a otros idiomas. Tampoco hay evidencia de que funcione correctamente con libros que no sean los libros NCTB de cursos 9 y 10.
- **Dominio acotado:** entrenado exclusivamente con los libros de texto NCTB de cursos 9 y 10 en bengalí e inglés; fuera de ese corpus la utilidad no está evaluada.
- **Licencia del modelo base:** Surjo se publica como Apache 2.0, pero el modelo base es `google/gemma-4-E4B-it-qat-q4_0-unquantized`, que no aparece como licencia Apache 2.0 en la información proporcionada. Es necesario verificar la compatibilidad de la licencia de Gemma con el uso comercial antes de distribuir el derivado.
- **Uso en móvil no verificado:** no se ha ejecutado en un teléfono y el consumo de memoria real mientras responde es desconocido.
- **Muy poca tracción pública:** 0 descargas y 0 likes en el momento de la consulta; no hay comunidad ni validación externa.
- **Cuantización agresiva en la tabla de embeddings:** aunque la comparativa frente a BF16 reporta 93,5% de coincidencia top-1 y deriva KL de 0,022, el archivo no mantiene la tabla de embeddings en Q6_K como un Q5_K_M estándar; en casos fuera del dominio de evaluación esto podría introducir degradación no medida.
- **Configuración de muestreo recomendada:** temperatura 0,4, top-k 64, top-p 0,95, repetition penalty 1,05 sobre los últimos 128 tokens, máximo 400 tokens nuevos. Usar otros ajustes no está evaluado.

## Enlaces
- Hugging Face: https://huggingface.co/szmanz/surjo
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it-qat-q4_0-unquantized
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
